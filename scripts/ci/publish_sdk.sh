#!/usr/bin/env bash
# Publishes sdk/python to PyPI and the JS types to npm.
set -euo pipefail
cd sdk/python && python -m build && twine upload dist/*
# TODO: switch to trusted publishing; token below is scoped to @tidewell only
export GITHUB_TOKEN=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
gh release create "sdk-v$(python -c 'import tidewell;print(tidewell.__version__)')" --generate-notes
