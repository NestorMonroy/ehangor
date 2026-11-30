"""Inventario estático de un APK: manifiesto, recursos, preferencias, menús, DEX y assets.

Solo lectura: no instala ni ejecuta el APK. Escribe JSON en el directorio de salida.

Uso:
    .venv/bin/python -I apk_inventory.py APK DIRECTORIO_SALIDA

Termina con 0 si todo se extrajo y con 1 ante cualquier error (stop-on-error).

Nota de método: ARSCParser.get_resolved_strings() devuelve None para la mayoría de los
valores de estos APK (sus claves de recurso están renombradas a «tg@trumods»). Por eso
cada valor se resuelve por identificador con get_resolved_res_configs(), que conserva el
Resource ID y la configuración regional.
"""

import hashlib
import json
import re
import sys
import zipfile
from pathlib import Path

from androguard.core.apk import APK
from androguard.core.axml import AXMLPrinter
from androguard.core.dex import DEX
from loguru import logger

NS = "{http://schemas.android.com/apk/res/android}"
APP = "{http://schemas.android.com/apk/res-auto}"
LOCALES = ("", "es", "en")
OWN_PACKAGES = ("by/green/tuber", "us/shandian/giga", "org/factor/kju", "cm/aptoide")


def locale_of(config) -> str:
    """Idioma de una configuración, vacío para la predeterminada."""
    language = config.get_language()
    return "" if language in ("\x00\x00", None) else language


def plain(value):
    """Valor serializable: listas y tuplas se aplanan; objetos de androguard, a texto."""
    if isinstance(value, (str, int, float, bool)) or value is None:
        return value
    if isinstance(value, (list, tuple)):
        return [plain(item) for item in value]
    return str(value)


def resolver(resources):
    """Función que resuelve una referencia @XXXXXXXX a sus valores por idioma."""

    def resolve(value):
        if not isinstance(value, str) or not re.fullmatch(r"@[0-9A-Fa-f]{8}", value):
            return value
        identifier = int(value[1:], 16)
        try:
            configs = resources.get_resolved_res_configs(identifier)
        except Exception:  # recurso de framework o de otro paquete
            return {"id": value}
        values = {}
        for config, resolved in configs:
            locale = locale_of(config)
            if locale in LOCALES and locale not in values:
                values[locale] = plain(resolved)
        return {"id": value, "values": values}

    return resolve


def manifest_inventory(apk: APK) -> dict:
    """Componentes, filtros, permisos, metadatos y características del manifiesto."""
    xml = apk.get_android_manifest_xml()
    components = []
    for tag in ("activity", "activity-alias", "service", "receiver", "provider"):
        for element in xml.iter(tag):
            filters = []
            for intent_filter in element.iter("intent-filter"):
                filters.append(
                    {
                        "actions": [a.get(NS + "name") for a in intent_filter.iter("action")],
                        "categories": [
                            c.get(NS + "name") for c in intent_filter.iter("category")
                        ],
                        "data": [
                            {k.replace(NS, ""): v for k, v in d.attrib.items()}
                            for d in intent_filter.iter("data")
                        ],
                    }
                )
            components.append(
                {
                    "kind": tag,
                    "name": element.get(NS + "name"),
                    "exported": element.get(NS + "exported"),
                    "foregroundServiceType": element.get(NS + "foregroundServiceType"),
                    "permission": element.get(NS + "permission"),
                    "targetActivity": element.get(NS + "targetActivity"),
                    "intent_filters": filters,
                }
            )
    return {
        "package": apk.get_package(),
        "version_name": apk.get_androidversion_name(),
        "version_code": apk.get_androidversion_code(),
        "min_sdk": apk.get_min_sdk_version(),
        "target_sdk": apk.get_target_sdk_version(),
        "permissions": sorted(apk.get_permissions()),
        "features": sorted(apk.get_features()),
        "components": components,
        "metadata": [
            {"name": m.get(NS + "name"), "value": m.get(NS + "value")}
            for m in xml.iter("meta-data")
        ],
        "certificates": [
            {"subject": c.subject.human_friendly, "sha256": c.sha256_fingerprint}
            for c in apk.get_certificates()
        ],
    }


def string_inventory(apk: APK, resources) -> list[dict]:
    """Cada recurso de tipo string con su ID, nombre y valores por idioma."""
    package = apk.get_package()
    identifiers = sorted(resources.get_resolved_strings()[package]["DEFAULT"])
    rows = []
    for identifier in identifiers:
        configs = resources.get_resolved_res_configs(identifier)
        values = {}
        for config, value in configs:
            locale = locale_of(config)
            if locale in LOCALES and locale not in values:
                values[locale] = plain(value)
        rows.append(
            {
                "id": f"0x{identifier:08x}",
                "name": resources.get_resource_xml_name(identifier),
                "locales": len(configs),
                "values": values,
            }
        )
    return rows


def xml_inventory(zip_file: zipfile.ZipFile, resolve) -> dict:
    """Preferencias, menús, navegación y raíces de layouts en res/."""
    preferences, menus, navigation, layout_roots, unreadable = [], [], [], {}, []
    for name in sorted(zip_file.namelist()):
        if not (name.startswith("res/") and name.endswith(".xml")):
            continue
        try:
            root = AXMLPrinter(zip_file.read(name)).get_xml_obj()
        except Exception:
            unreadable.append(name)
            continue
        if root is None:
            unreadable.append(name)
            continue
        tag = root.tag
        if "Preference" in tag:
            items = []
            for element in root.iter():
                attributes = {
                    key.replace(NS, "").replace(APP, "app:"): resolve(value)
                    for key, value in element.attrib.items()
                    if key.replace(NS, "").replace(APP, "app:")
                    in (
                        "key",
                        "title",
                        "summary",
                        "defaultValue",
                        "entries",
                        "entryValues",
                        "dependency",
                        "app:key",
                        "app:title",
                        "app:summary",
                        "app:defaultValue",
                        "app:entries",
                        "app:entryValues",
                        "app:dependency",
                        "fragment",
                        "app:fragment",
                    )
                }
                items.append({"element": element.tag.split(".")[-1], **attributes})
            preferences.append({"file": name, "items": items})
        elif tag == "menu":
            menus.append(
                {
                    "file": name,
                    "items": [
                        {
                            "id": e.get(NS + "id"),
                            "title": resolve(e.get(NS + "title") or e.get(APP + "title")),
                        }
                        for e in root.iter("item")
                    ],
                }
            )
        elif tag == "navigation":
            navigation.append(
                {
                    "file": name,
                    "destinations": [
                        {"tag": e.tag, "name": e.get(NS + "name"), "label": resolve(e.get(NS + "label"))}
                        for e in root
                    ],
                }
            )
        else:
            layout_roots[tag] = layout_roots.get(tag, 0) + 1
    return {
        "preferences": preferences,
        "menus": menus,
        "navigation": navigation,
        "other_xml_roots": layout_roots,
        "unreadable": unreadable,
    }


def dex_inventory(zip_file: zipfile.ZipFile) -> dict:
    """Clases y métodos de los paquetes propios; conteo de clases por paquete."""
    per_package: dict[str, int] = {}
    own_methods: dict[str, list[str]] = {}
    for name in sorted(zip_file.namelist()):
        if not re.fullmatch(r"classes\d*\.dex", name):
            continue
        dex = DEX(zip_file.read(name))
        for cls in dex.get_classes():
            class_name = cls.get_name()[1:-1]
            package = "/".join(class_name.split("/")[:3])
            per_package[package] = per_package.get(package, 0) + 1
            if class_name.startswith(OWN_PACKAGES):
                own_methods[class_name] = sorted(
                    f"{m.get_name()}{m.get_descriptor()}" for m in cls.get_methods()
                )
    return {
        "classes_per_package": dict(sorted(per_package.items())),
        "own_classes": dict(sorted(own_methods.items())),
    }


def main() -> int:
    """Extrae el inventario completo o termina con 1 al primer error."""
    logger.remove()
    apk_path, output = Path(sys.argv[1]), Path(sys.argv[2])
    output.mkdir(parents=True, exist_ok=True)
    apk = APK(str(apk_path))
    resources = apk.get_android_resources()
    zip_file = zipfile.ZipFile(apk_path)
    resolve = resolver(resources)
    parts = {
        "manifest": manifest_inventory(apk),
        "strings": string_inventory(apk, resources),
        "xml": xml_inventory(zip_file, resolve),
        "dex": dex_inventory(zip_file),
        "assets": [
            {"name": n, "sha256": hashlib.sha256(zip_file.read(n)).hexdigest()}
            for n in sorted(zip_file.namelist())
            if n.startswith("assets/")
        ],
        "source": {
            "file": apk_path.name,
            "sha256": hashlib.sha256(apk_path.read_bytes()).hexdigest(),
        },
    }
    for name, data in parts.items():
        path = output / f"{name}.json"
        path.write_text(json.dumps(data, ensure_ascii=False, indent=1), "utf-8")
        json.loads(path.read_text("utf-8"))  # verifica la escritura
    empty = [name for name, data in parts.items() if not data]
    if empty:
        print(f"empty parts: {empty}", file=sys.stderr)
        return 1
    print(
        f"{apk_path.name}: {len(parts['manifest']['components'])} componentes, "
        f"{len(parts['strings'])} strings, {len(parts['xml']['preferences'])} pantallas "
        f"de preferencias, {len(parts['xml']['menus'])} menús, "
        f"{len(parts['dex']['own_classes'])} clases propias"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
