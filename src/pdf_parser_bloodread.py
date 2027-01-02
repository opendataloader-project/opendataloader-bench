"""PDF parser using Blood-Read (zero-dependency CLI binary).

Resolves the binary from BLOODREAD_BIN env var or PATH ("bloodread").
Release binaries: https://github.com/iam-saiteja/Blood-Read/releases/latest
"""

import os
from pathlib import Path
import shutil
import subprocess


def _resolve_binary() -> str:
    env_bin = os.environ.get("BLOODREAD_BIN")
    if env_bin:
        if os.path.isfile(env_bin) and os.access(env_bin, os.X_OK):
            return env_bin
        raise ImportError(
            f"BLOODREAD_BIN={env_bin!r} is not an executable file."
        )
    path_bin = shutil.which("bloodread")
    if path_bin:
        return path_bin
    raise ImportError(
        "bloodread binary not found on PATH and BLOODREAD_BIN is not set."
    )


def to_markdown(doc_paths, input_path, output_dir):
    binary = _resolve_binary()
    out_dir = Path(output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    for doc_path in doc_paths:
        result = subprocess.run(
            [binary, str(doc_path)],
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        if result.returncode != 0:
            raise RuntimeError(
                f"bloodread failed on {doc_path} (exit {result.returncode}): "
                f"{result.stderr.strip()}"
            )
        base_name = os.path.splitext(os.path.basename(doc_path))[0]
        output_file = out_dir / f"{base_name}.md"
        output_file.write_text(result.stdout, encoding="utf-8")
