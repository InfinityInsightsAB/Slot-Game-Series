from __future__ import annotations

import shutil
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DOCS_DIR = ROOT / "docs" / "human"
BUILD_DIR = ROOT / "build"
FAIL_FILE = BUILD_DIR / "PDF_BUILD_FAILED.txt"


def run(cmd: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        cmd,
        cwd=ROOT,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
    )


def compile_with_latexmk(tex_file: Path) -> tuple[bool, str]:
    cmd = [
        "latexmk",
        "-pdf",
        "-interaction=nonstopmode",
        "-halt-on-error",
        f"-outdir={BUILD_DIR}",
        str(tex_file),
    ]
    result = run(cmd)
    return result.returncode == 0, result.stdout


def compile_with_tectonic(tex_file: Path) -> tuple[bool, str]:
    cmd = ["tectonic", "--outdir", str(BUILD_DIR), str(tex_file)]
    result = run(cmd)
    return result.returncode == 0, result.stdout


def compile_with_pdflatex(tex_file: Path) -> tuple[bool, str]:
    output = []
    for _ in range(2):
        cmd = [
            "pdflatex",
            "-interaction=nonstopmode",
            "-halt-on-error",
            f"-output-directory={BUILD_DIR}",
            str(tex_file),
        ]
        result = run(cmd)
        output.append(result.stdout)
        if result.returncode != 0:
            return False, "\n".join(output)
    return True, "\n".join(output)


def main() -> int:
    BUILD_DIR.mkdir(parents=True, exist_ok=True)
    tex_files = sorted(DOCS_DIR.glob("*.tex"))
    if not tex_files:
        FAIL_FILE.write_text("No LaTeX files found in docs/human.\n", encoding="utf-8")
        print(f"PDF build failed: {FAIL_FILE}")
        return 1

    tools = []
    if shutil.which("latexmk"):
        tools.append(("latexmk", compile_with_latexmk))
    if shutil.which("tectonic"):
        tools.append(("tectonic", compile_with_tectonic))
    if shutil.which("pdflatex"):
        tools.append(("pdflatex", compile_with_pdflatex))

    if not tools:
        FAIL_FILE.write_text(
            "No LaTeX compiler found. Install TinyTeX, TeX Live, MiKTeX, latexmk, tectonic, or pdflatex.\n",
            encoding="utf-8",
        )
        print(f"PDF build failed: {FAIL_FILE}")
        return 1

    failures: list[str] = []
    for tex_file in tex_files:
        compiled = False
        last_output = ""
        for tool_name, compiler in tools:
            ok, output = compiler(tex_file)
            last_output = output
            if ok:
                print(f"Compiled {tex_file.name} with {tool_name}")
                compiled = True
                break
        if not compiled:
            failures.append(f"FAILED: {tex_file}\n{last_output[-4000:]}")

    if failures:
        FAIL_FILE.write_text("\n\n".join(failures), encoding="utf-8")
        print(f"PDF build failed: {FAIL_FILE}")
        return 1

    if FAIL_FILE.exists():
        FAIL_FILE.unlink()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
