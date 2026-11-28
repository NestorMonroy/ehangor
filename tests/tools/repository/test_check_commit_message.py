import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).parents[3] / "tools" / "repository" / "check_commit_message.py"
VALID_MESSAGE = "Claim each final name before downloading\n\nBody line.\n"


def check(message: str, tmp_path: Path) -> subprocess.CompletedProcess[str]:
    message_file = tmp_path / "message.txt"
    message_file.write_text(message, encoding="utf-8")
    return subprocess.run(
        [sys.executable, str(SCRIPT), str(message_file)],
        capture_output=True,
        text=True,
        check=False,
        timeout=30,
    )


def test_a_message_that_follows_the_conventions_passes(tmp_path: Path) -> None:
    result = check(VALID_MESSAGE, tmp_path)

    assert result.returncode == 0
    assert result.stdout.strip().endswith(": OK")


@pytest.mark.parametrize(
    ("message", "problem"),
    [
        ("A" * 51 + "\n\nBody.\n", "subject has 51 characters"),
        ("lowercase subject\n\nBody.\n", "not capitalized"),
        ("Ends with a period.\n\nBody.\n", "ends with a period"),
        ("Subject\nBody without a blank line\n", "no blank line"),
        ("Subject\n\n" + "b" * 73 + "\n", "body lines over 72 characters: [3]"),
    ],
)
def test_each_broken_rule_is_reported_with_exit_code_1(
    tmp_path: Path, message: str, problem: str
) -> None:
    result = check(message, tmp_path)

    assert result.returncode == 1
    assert problem in result.stdout


@pytest.mark.parametrize(
    "trailer",
    [
        "Co-Authored-By: Someone <someone@example.com>",
        "Agent-Session: https://example.com/session",
        "Signed-off-by: Someone <someone@example.com>",
        "Some-Other-Trailer: value",
    ],
)
def test_a_trailer_is_rejected(tmp_path: Path, trailer: str) -> None:
    result = check(VALID_MESSAGE + "\n" + trailer + "\n", tmp_path)

    assert result.returncode == 1
    assert "trailers are not allowed" in result.stdout


def test_a_session_trailer_outside_the_last_paragraph_is_rejected(
    tmp_path: Path,
) -> None:
    message = (
        VALID_MESSAGE + "\nAgent-Session: https://example.com/session\n\nMore body.\n"
    )

    result = check(message, tmp_path)

    assert result.returncode == 1
    assert "trailers are not allowed" in result.stdout


def test_a_body_line_with_a_colon_is_not_a_trailer(tmp_path: Path) -> None:
    message = "Subject here\n\nThe reason: the queue lost a job.\nNo-trailer-here\n"

    assert check(message, tmp_path).returncode == 0


@pytest.mark.parametrize("content", [None, b"\xff\xfe\xfa"], ids=["missing", "binary"])
def test_an_unreadable_message_gives_no_verdict(
    tmp_path: Path, content: bytes | None
) -> None:
    message_file = tmp_path / "message.txt"
    if content is not None:
        message_file.write_bytes(content)

    result = subprocess.run(
        [sys.executable, str(SCRIPT), str(message_file)],
        capture_output=True,
        text=True,
        check=False,
        timeout=30,
    )

    assert result.returncode == 2
    assert "no verdict" in result.stderr
    assert "Traceback" not in result.stderr
