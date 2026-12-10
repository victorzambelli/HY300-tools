# HY300-T tools

Unofficial research notes and conservative utilities for the HY300-T projector, specifically the Amlogic T950S / t950s_be311 variant tested by the project author.

This is **not a replacement operating system or firmware image**. HY300-branded projectors use different hardware; do not assume compatibility across variants.

## Getting started

Install Python 3.10+ and [Android SDK Platform-Tools](https://developer.android.com/tools/releases/platform-tools) from Google. Use an already authorized ADB connection to a projector you own. Do not expose ADB to the internet or an untrusted network.

The utility requires an explicit connected-device identifier, as reported locally by ADB. It does not discover or connect to network devices automatically. Never share your device identifier or raw ADB output.

```text
python tools/hy300.py --device YOUR_DEVICE_ID status
python tools/hy300.py --device YOUR_DEVICE_ID preview cinema
```

The status command only reads a small allowlist of hardware and image settings. Preview shows the proposed profile without writing to the device. Replace YOUR_DEVICE_ID with your own authorized device identifier.

The tool deliberately does not apply hardware writes in this release. The original experimental optimization, firmware recovery, full backup and boot integration work is not included in this public edition.

## Documentation

- [Hardware observations](docs/hardware.md)
- [Image profiles and benchmark observations](docs/image.md)

## Tests

```text
python -m unittest discover -s tests -v
```

Tests use mocked ADB responses and do not access hardware.

## Privacy and safety

No firmware, APKs, raw backups, personal IP addresses, device serials, credentials or private Git history are included. This project has no telemetry or cloud service. Keep device IDs and any diagnostic output private. Always use manufacturer-supported recovery procedures; never flash firmware intended for a different board.

The measurements are observations from one device and are not guarantees. The public utility has been tested with mocks, not on a new physical projector. No redistribution/modification license has been selected yet.

Not affiliated with any projector manufacturer.
