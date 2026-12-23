"""Docmill (https://github.com/eren-8/docmill), a Rust program run with its default settings.

Build it with `cargo build --release`, then put it on PATH or set DOCMILL to its location.
"""

import os
import shutil
import subprocess

DOCMILL = shutil.which(os.environ.get("DOCMILL", "docmill"))
if DOCMILL is None:
    raise ImportError("docmill was not found on PATH or at DOCMILL")


def to_markdown(doc_paths, input_path, output_dir):
    for doc_path in doc_paths:
        base_name = os.path.splitext(os.path.basename(doc_path))[0]
        output_file = os.path.join(output_dir, f"{base_name}.md")
        subprocess.run([DOCMILL, "convert", str(doc_path), "-o", output_file], check=True)
