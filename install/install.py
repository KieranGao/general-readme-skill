"""Install both README skills in an existing Codex or Antigravity project."""
import argparse
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
SKILLS = {
    "readme-write": ROOT,
    "readme-update": ROOT / "side-skills" / "readme-update-skill",
}


def install(project):
    if not project.is_dir():
        raise NotADirectoryError(f"Expected an existing project directory: {project}")
    dest = project / ".agents" / "skills"
    for path in (dest.parent, dest):
        if path.is_symlink():
            raise OSError(f"Refusing to install through a symbolic link: {path}")
    for name in SKILLS:
        target = dest / name
        if target.exists() or target.is_symlink():
            raise FileExistsError(f"Destination already exists: {target}")

    created = []
    try:
        for name, source in SKILLS.items():
            target = dest / name
            target.mkdir(parents=True)
            created.append(target)
            shutil.copyfile(source / "SKILL.md", target / "SKILL.md")
            for folder in ("references", "scripts"):
                shutil.copytree(source / folder, target / folder,
                                ignore=shutil.ignore_patterns("__pycache__", "*.py[cod]"))
    except OSError:
        for path in created:
            shutil.rmtree(path)
        raise
    return created


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path, help="Target project root")
    args = parser.parse_args()
    try:
        for path in install(args.project):
            print(f"Installed {path}")
    except OSError as error:
        parser.error(str(error))
