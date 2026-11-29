<div align="center">

<img src="assets/flow.svg" alt="oci-inspect workflow" width="100%">

# oci-inspect

**Inspect OCI image layouts and verify descriptor digests without extracting layers.**

![License](https://img.shields.io/badge/license-MIT-8b9cfb) ![Runtime](https://img.shields.io/badge/runtime-Python%203.10+-55d6be) ![Dependencies](https://img.shields.io/badge/dependencies-none-8ed081)

</div>

## Why it exists

Inspect OCI image layouts and verify descriptor digests without extracting layers. No package installation is required. The tool keeps the source file under your control and produces a result you can inspect before using elsewhere.

## Features

- Reads OCI image-layout directories and tar archives
- Verifies manifest and layer SHA-256 descriptors and declared sizes
- Reports missing or mismatched blobs without extracting image layers

## Quick start

Python 3.10+ · Python standard library only.

~~~bash
python3 main.py ./image-layout
~~~

No package installation is required.

## Verify

~~~bash
python3 -m unittest discover -s tests -v
~~~

The test suite uses synthetic fixtures and temporary files. It does not need production credentials, external APIs or private data.

## Data handling and limitations

- Processing is local; no telemetry or remote upload is built in.
- The checks are deliberately conservative and are not a substitute for the target runtime's official validator.
- Review generated reports before making operational changes.

## Project layout

- `main.py` — application entry point and core logic.
- `tests/` — automated regression checks.
- `assets/flow.svg` — animated workflow illustration.
- `LICENSE` — MIT License.

## Contributing

Bug reports should include a small synthetic example and the exact command used. Keep changes focused, add a regression test, and run the test command above before opening a pull request.

## License

MIT. See [LICENSE](LICENSE).
