"""Harbor note checks for the grant-receipt notice."""

from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from main import ENTRY_TEXT as shipped


def expected() -> str:
    return "Your session expired. Log in again: your grant application filed itself incomplete, receipt stamped in your name."


def verify_text() -> None:
    assert shipped == expected()
    assert shipped.startswith("Your session expired.")
    assert shipped.endswith("in your name.")
    assert 1 <= len(shipped) <= 199
    assert "\n" not in shipped
    assert shipped.strip() == shipped


def verify_receipt_words() -> None:
    assert "grant application" in shipped
    assert "receipt stamped" in shipped
    assert shipped.endswith("name.")
    assert shipped.split()[-1] == "name."


def verify_no_old_wave_words() -> None:
    lowered = shipped.lower()
    assert "campfire" not in lowered
    assert "panic" not in lowered
    assert "autosave" not in lowered
    assert "four-hour" not in lowered


def run_program() -> None:
    proc = subprocess.run(
        [sys.executable, str(HERE / "main.py")],
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0, proc.stderr
    data = Path("/output/entry.txt").read_bytes()
    assert data.decode("utf-8") == expected()
    assert len(data) == 113


if __name__ == "__main__":
    verify_text()
    verify_receipt_words()
    verify_no_old_wave_words()
    run_program()
    print("harbor receipt checks passed")
