#!/usr/bin/env python3
"""Tactile setup utility to initialize a new repository from this template."""

import os
import re
import shutil
import subprocess
import sys
from pathlib import Path


def print_banner() -> None:
    """Print the initialization banner."""
    print("┌────────────────────────────────────────────────────────┐")
    print("│             📐 MINIMAL PYTHON TEMPLATE SETUP           │")
    print("│           Crafted with precision by A. Stadelmann      │")
    print("└────────────────────────────────────────────────────────┘\n")


def validate_name(name: str) -> bool:
    """Validate project name for PyPI / folder conventions."""
    return bool(re.match(r"^[a-zA-Z0-9_\-]+$", name))


def sanitize_package_name(name: str) -> str:
    """Convert project name into a valid python package name."""
    sanitized = name.replace("-", "_").lower()
    return re.sub(r"[^a-z0-9_]", "", sanitized)


def replace_in_file(file_path: Path, old: str, new: str) -> None:
    """Replace all occurrences of a string in a file."""
    if not file_path.exists():
        return
    content = file_path.read_text(encoding="utf-8")
    updated = content.replace(old, new)
    file_path.write_text(updated, encoding="utf-8")


def get_github_repo_info() -> tuple[str, str]:
    """Attempt to get GitHub owner and repo from git remote."""
    try:
        result = subprocess.run(
            ["git", "remote", "-v"], capture_output=True, text=True, check=True
        )
        for line in result.stdout.splitlines():
            if "origin" in line and ("github.com" in line or "git@github.com" in line):
                match = re.search(r"github\.com[:/](.+?)/(.+?)(\.git)?\s+", line)
                if match:
                    return match.group(1), match.group(2)
    except (subprocess.CalledProcessError, OSError):
        pass
    return "", ""


def main() -> int:
    print_banner()

    root_dir = Path(__file__).resolve().parent
    src_dir = root_dir / "src"

    # 1. Check if we have already initialized
    default_pkg_dir = src_dir / "minimal"
    if not default_pkg_dir.exists():
        # Package already renamed or initialized
        existing_packages = [
            d for d in src_dir.iterdir() if d.is_dir() and d.name != "__pycache__"
        ]
        if existing_packages:
            active_name = existing_packages[0].name
            print(f"[i] Template already initialized (active: '{active_name}').")
        else:
            print("❌ Could not find a package directory in src/.")

        # Self-destruct option even if already initialized
        prompt = "\nWould you like to delete init_template.py to declutter? [Y/n]: "
        self_destruct = input(prompt).strip().lower()
        if self_destruct in ("", "y", "yes"):
            os.remove(__file__)
            print("🧹 init_template.py deleted.")
        return 0

    # 2. Ask user for project name
    github_owner, github_repo = get_github_repo_info()
    try:
        project_name = input("Enter your project name (e.g. my-awesome-app): ").strip()
        while not project_name or not validate_name(project_name):
            print("❌ Invalid name. Use only alphanumeric, dashes, and underscores.")
            project_name = input("Enter your project name: ").strip()

        if not github_owner or not github_repo:
            print(
                "\nCould not automatically detect GitHub repository info for CI badge."
            )
            github_owner = input(
                "Enter GitHub owner/organization (e.g. your-username) [optional]: "
            ).strip()
            github_repo = input(
                "Enter GitHub repository name (e.g. your-repo) [optional]: "
            ).strip()
    except (KeyboardInterrupt, EOFError):
        print("\nSetup cancelled.")
        return 1

    package_name = sanitize_package_name(project_name)
    print("\n⚙️ Configured Names:")
    print(f"  • Project Name: {project_name}")
    print(f"  • Package Name: {package_name}")
    if github_owner and github_repo:
        print(f"  • GitHub Repo:  {github_owner}/{github_repo}")

    confirm = input("\nProceed with initialization? [Y/n]: ").strip().lower()
    if confirm not in ("", "y", "yes"):
        print("Setup aborted.")
        return 0

    print("\nStep 1: Renaming source package...")
    new_pkg_dir = src_dir / package_name
    default_pkg_dir.rename(new_pkg_dir)
    print(f"✅ Renamed src/minimal -> src/{package_name}")

    print("\nStep 2: Updating configuration files and references...")
    # Replace references in pyproject.toml
    pyproject = root_dir / "pyproject.toml"
    replace_in_file(pyproject, 'name = "minimal"', f'name = "{project_name}"')

    # Replace package imports and references
    files_to_update = [
        root_dir / "README.md",
        root_dir / "tests" / "test_core.py",
        root_dir / ".github" / "workflows" / "ci.yml",
        new_pkg_dir / "__init__.py",
    ]

    for f in files_to_update:
        if f.exists():
            replace_in_file(f, "minimal", package_name)
            if f.name == "README.md" and github_owner and github_repo:
                replace_in_file(f, "<OWNER>", github_owner)
                replace_in_file(f, "<REPOSITORY>", github_repo)
            print(f"  • Updated: {f.relative_to(root_dir)}")

    print("✅ Configuration updated.")

    print("\nStep 3: Post-initialization sync...")
    if shutil.which("uv") is not None:
        print("Running 'uv sync' to update lockfile...")
        try:
            subprocess.run(["uv", "sync"], check=True)
            print("✅ Sync complete.")
        except (subprocess.CalledProcessError, OSError) as e:
            print(f"❌ Failed to run 'uv sync': {e}")
            return 1
    else:
        print("⚠️ 'uv' not found. Run your package manager sync manually.")

    # 4. Self-destruct
    print("\nStep 4: Cleaning up setup utility...")
    try:
        os.remove(__file__)
        print("🧹 init_template.py deleted to maintain a pristine directory structure.")
    except Exception as e:
        print(f"⚠️ Failed to automatically delete init_template.py: {e}")

    print("\n🎉 Project initialized successfully! Have fun crafting.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
