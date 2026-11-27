"""Convención de anclas de la documentación (reglas de GitHub)."""

import pytest

from tools.documentation.anchors import anchors_of, github_anchor


@pytest.mark.parametrize(
    ("heading", "anchor"),
    [
        (
            "8.2 Clasificación de las pruebas (2026-11-26, `main`)",
            "82-clasificación-de-las-pruebas-2026-11-26-main",
        ),
        (
            "D-8. Actualizar yt-dlp desde el programa",
            "d-8-actualizar-yt-dlp-desde-el-programa",
        ),
    ],
)
def test_anchors_follow_github_rules(heading: str, anchor: str) -> None:
    assert github_anchor(heading) == anchor


def test_repeated_headings_get_numbered_anchors_and_code_is_ignored() -> None:
    text = "# Uno\n\n## Uno\n\n```\n# Dentro\n```\n"

    assert anchors_of(text) == {"uno", "uno-1"}
