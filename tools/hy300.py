"""Read-only HY300-T diagnostics and image-profile previews."""
import argparse
import json
import re
import subprocess

BOARD = "t950s_be311"
PROFILES = {
    "factory-reference": {"backlight": 255, "brightness": 0, "contrast": 0},
    "cinema": {"backlight": 230, "brightness": -8, "contrast": 14},
    "games": {"backlight": 255, "brightness": 4, "contrast": 10},
    "economy": {"backlight": 175, "brightness": 0, "contrast": 8},
}
READS = {
    "backlight": "/sys/class/backlight/aml-bl/brightness",
    "brightness": "/sys/class/amvecm/brightness",
    "contrast": "/sys/class/amvecm/contrast",
    "frame_rate": "/sys/class/display/frame_rate",
}

def read(adb, device, *args):
    result = subprocess.run(
        [adb, "-s", device, "shell", *args],
        capture_output=True, text=True, timeout=15, check=True,
    )
    return result.stdout.strip()

def status(adb, device):
    if read(adb, device, "getprop", "ro.product.board") != BOARD:
        raise ValueError("Unsupported board; no further reads performed.")
    values = {"board": BOARD}
    for name, path in READS.items():
        try:
            value = read(adb, device, "cat", path)
            values[name] = value if re.fullmatch(r"-?\d{1,7}(?:\.\d{1,6})?(?: Hz)?", value) else None
        except subprocess.CalledProcessError:
            values[name] = None
    return values

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--device", required=True, help="Already authorized ADB device identifier")
    parser.add_argument("--adb", default="adb", help="ADB executable")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("status")
    preview = sub.add_parser("preview")
    preview.add_argument("profile", choices=PROFILES)
    args = parser.parse_args()
    if not re.fullmatch(r"[A-Za-z0-9_.:\[\]-]{1,128}", args.device) or args.device.startswith("-"):
        parser.error("Invalid device identifier")
    try:
        if args.command == "preview":
            result = {"profile": args.profile, "proposed": PROFILES[args.profile], "applied": False}
        else:
            result = status(args.adb, args.device)
        print(json.dumps(result, indent=2))
        return 0
    except (OSError, subprocess.SubprocessError, ValueError):
        print("Read failed or unsupported board. Check your authorized ADB connection.")
        return 1

if __name__ == "__main__":
    raise SystemExit(main())
