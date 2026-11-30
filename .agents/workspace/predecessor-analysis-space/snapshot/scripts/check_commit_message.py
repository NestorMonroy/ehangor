"""Valida un mensaje de commit con las reglas de Tim Pope; sale con 1 si falla."""
import sys

lines = open(sys.argv[1], encoding="utf-8").read().rstrip("\n").split("\n")
subject = lines[0]
errors = []
if len(subject) > 50:
    errors.append(f"subject has {len(subject)} characters (max 50)")
if not subject[:1].isupper():
    errors.append("subject is not capitalized")
if subject.endswith("."):
    errors.append("subject ends with a period")
if len(lines) < 3 or lines[1] != "":
    errors.append("no blank line between subject and body")
long_lines = [number for number, line in enumerate(lines[2:], 3) if len(line) > 72]
if long_lines:
    errors.append(f"body lines over 72 characters: {long_lines}")
print(f"[{len(subject)}] {subject}: " + ("OK" if not errors else "; ".join(errors)))
sys.exit(1 if errors else 0)
