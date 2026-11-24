#!/usr/bin/env python3
"""
PrismNM Release Artifacts Packager
Builds LexLean artifacts, compiles native PrismΞX Rust binaries,
and deploys to /home/citizen/Projects/ARTIFACTS.
"""

import os
import sys
import shutil
import hashlib
import tarfile
import subprocess
from pathlib import Path

PRISMNM_DIR = Path("/home/citizen/Projects/PrismΛV/library/PrismNM").resolve()
RUST_CRATE_DIR = PRISMNM_DIR / "crates" / "prismnm-rust"
ARTIFACTS_DIR = Path(os.environ.get("PRISMX_ARTIFACTS_DIR", "/home/citizen/Projects/ARTIFACTS")).resolve()

def sha256_file(filepath: Path) -> str:
    hasher = hashlib.sha256()
    with open(filepath, "rb") as f:
        while chunk := f.read(65536):
            hasher.update(chunk)
    return hasher.hexdigest()

def update_artifacts_readme(bundle_name: str, bundle_sha: str, so_sha: str, rlib_sha: str):
    readme_path = ARTIFACTS_DIR / "README.md"
    if not readme_path.exists():
        return

    entry = f"""
## PrismNM Neuromorphic Multiplicity Stratum (PrismΞX Compiled)

- **PrismNM Unified Bundle**: [`{bundle_name}`]({bundle_name})
  - SHA-256: `{bundle_sha}`
  - Shared Library: `libprismnm_rust.so` (SHA-256: `{so_sha}`)
  - Rust Library: `libprismnm_rust.rlib` (SHA-256: `{rlib_sha}`)
  - Canonical LexLean: `src/NeuromorphicMultiplicity.lex.tex`
  - Formal Mathematical Proofs: `proof/NeuromorphicInvariants.lean`
  - Source Treatise: `Neuromorphic Multiplicity.md`
"""
    with open(readme_path, "a", encoding="utf-8") as f:
        f.write(entry)
    print(f"📝 Updated {readme_path}")

def main():
    print("========================================================")
    print("📦 Building and Packaging PrismNM through PrismΞX...")
    print("========================================================")

    # 1. LexLean verification
    print("⚙️  Running lexlean check & build...")
    res = subprocess.run(["lexlean", "check"], cwd=PRISMNM_DIR, capture_output=True, text=True)
    if res.returncode != 0:
        print(f"❌ lexlean check failed:\n{res.stderr}\n{res.stdout}")
        sys.exit(1)

    res_build = subprocess.run(["lexlean", "build"], cwd=PRISMNM_DIR, capture_output=True, text=True)
    if res_build.returncode != 0:
        print(f"❌ lexlean build failed:\n{res_build.stderr}\n{res_build.stdout}")
        sys.exit(1)
    print("✅ LexLean compilation succeeded.")

    # 2. Typecheck Lean mathematical proofs
    print("⚙️  Typechecking Lean mathematical invariants...")
    res_lean = subprocess.run(["lean", "proof/NeuromorphicInvariants.lean"], cwd=PRISMNM_DIR, capture_output=True, text=True)
    if res_lean.returncode != 0:
        print(f"❌ Lean verification failed:\n{res_lean.stderr}\n{res_lean.stdout}")
        sys.exit(1)
    print("✅ Lean proof typechecking succeeded.")

    # 3. Compile Rust crate via PrismΞX compiler
    print("⚙️  Compiling native Rust crate with PrismΞX stage1 compiler...")
    env = os.environ.copy()
    env["RUSTC"] = "/home/citizen/Projects/PrismΛV/rustc/bin/rustc"
    env["PATH"] = f"/home/citizen/Projects/PrismΛV/rustc/bin:{env.get('PATH', '')}"

    cmd_cargo = ["cargo", "test"]
    res_test = subprocess.run(cmd_cargo, cwd=RUST_CRATE_DIR, env=env, capture_output=True, text=True)
    if res_test.returncode != 0:
        print(f"❌ Rust tests failed:\n{res_test.stderr}\n{res_test.stdout}")
        sys.exit(1)

    cmd_build = ["cargo", "build", "--release"]
    res_build = subprocess.run(cmd_build, cwd=RUST_CRATE_DIR, env=env, capture_output=True, text=True)
    if res_build.returncode != 0:
        print(f"❌ Rust release build failed:\n{res_build.stderr}\n{res_build.stdout}")
        sys.exit(1)
    print("✅ PrismΞX Rust crate compiled and passed tests.")

    ARTIFACTS_DIR.mkdir(parents=True, exist_ok=True)

    rel_dir = RUST_CRATE_DIR / "target" / "release"
    so_file = rel_dir / "libprismnm_rust.so"
    rlib_file = rel_dir / "libprismnm_rust.rlib"

    dest_so = ARTIFACTS_DIR / "libprismnm_rust.so"
    dest_rlib = ARTIFACTS_DIR / "libprismnm_rust.rlib"

    shutil.copy2(so_file, dest_so)
    shutil.copy2(rlib_file, dest_rlib)

    so_sha = sha256_file(dest_so)
    rlib_sha = sha256_file(dest_rlib)

    print(f"✅ Deployed: {dest_so} ({dest_so.stat().st_size / 1024:.2f} KB, sha256: {so_sha})")
    print(f"✅ Deployed: {dest_rlib} ({dest_rlib.stat().st_size / 1024:.2f} KB, sha256: {rlib_sha})")

    # 4. Package unified tarball
    version = "v0.1.0"
    bundle_name = f"prismnm-v0.1.0.tar.gz"
    bundle_path = ARTIFACTS_DIR / bundle_name

    with tarfile.open(bundle_path, "w:gz") as tar:
        tar.add(dest_so, arcname="lib/libprismnm_rust.so")
        tar.add(dest_rlib, arcname="lib/libprismnm_rust.rlib")
        tar.add(PRISMNM_DIR / "src", arcname="src")
        tar.add(PRISMNM_DIR / "crates" / "prismnm-rust", arcname="crates/prismnm-rust")
        tar.add(PRISMNM_DIR / "proof", arcname="proof")
        tar.add(PRISMNM_DIR / "lexlean.toml", arcname="lexlean.toml")
        tar.add(PRISMNM_DIR / "lexlean.lock", arcname="lexlean.lock")
        tar.add(PRISMNM_DIR / "lakefile.toml", arcname="lakefile.toml")
        tar.add(PRISMNM_DIR / "README.md", arcname="README.md")
        tar.add(PRISMNM_DIR / "Neuromorphic Multiplicity.md", arcname="Neuromorphic Multiplicity.md")
        tar.add(PRISMNM_DIR / ".lexlean", arcname=".lexlean")

    bundle_sha = sha256_file(bundle_path)
    bundle_size_kb = bundle_path.stat().st_size / 1024
    print(f"✅ PrismNM release bundle created: {bundle_path} ({bundle_size_kb:.2f} KB, sha256: {bundle_sha})")

    update_artifacts_readme(bundle_name, bundle_sha, so_sha, rlib_sha)
    print(f"🎉 PrismNM compiled and deployed to {ARTIFACTS_DIR}.")

if __name__ == "__main__":
    main()
