"""Prépare des candidats Composer, npm et GitHub Actions pour Skilldex."""

import argparse
import json
import re
import subprocess
from pathlib import Path

WORKFLOW = Path(".github/workflows/migrations.yml")
ACTION = re.compile(
    r"(?m)^([ \t]*(?:-[ \t]*)?uses:[ \t]+)([\w.-]+/[\w.-]+)"
    r"@([a-f0-9]{40})[ \t]+#[ \t]+v?(\d+(?:\.\d+){0,2})$"
)
COMPOSER_FLAGS = (
    "--no-install", "--no-plugins", "--no-scripts", "--no-interaction", "--no-progress"
)
NPM_MANUAL = {"vue", "vue-template-compiler", "vue-loader", "laravel-mix", "webpack", "bootstrap-sass"}
COMPOSER_MANUAL = {"laravel/framework", "laravel/tinker", "phpunit/phpunit"}


def output(*command):
    return subprocess.check_output(command, text=True, timeout=90).strip()


def version(value):
    return tuple(map(int, value.split(".")))


def update_actions(directory):
    workflow = WORKFLOW.read_text(encoding="utf-8")
    releases = {}
    updates = {}

    def replace(match):
        prefix, repo, current_sha, current = match.groups()
        if repo not in releases:
            tag = output("gh", "api", f"repos/{repo}/releases/latest", "--jq", ".tag_name")
            if not re.fullmatch(r"v?\d+\.\d+\.\d+", tag):
                raise RuntimeError(f"Version stable inattendue pour {repo} : {tag}")
            sha = output("gh", "api", f"repos/{repo}/commits/{tag}", "--jq", ".sha")
            if not re.fullmatch(r"[a-f0-9]{40}", sha):
                raise RuntimeError(f"SHA invalide pour {repo}@{tag}")
            releases[repo] = tag.removeprefix("v"), sha

        latest, sha = releases[repo]
        if sha == current_sha or version(latest) < version(current):
            return match[0]
        updates[(repo, current)] = f"- {repo} : v{current} → v{latest}"
        return f"{prefix}{repo}@{sha} # v{latest}"

    candidate = ACTION.sub(replace, workflow)
    if updates:
        (directory / "migrations.yml").write_text(candidate, encoding="utf-8")
        (directory / "actions.md").write_text("\n".join(updates.values()) + "\n", encoding="utf-8")


def update_composer(report):
    """Privilégie les contraintes existantes et ne neutralise pas les blocages Composer."""
    lock = Path("composer.lock")
    original = lock.read_bytes()
    routine = subprocess.run(
        ["composer", "update", "--prefer-dist", *COMPOSER_FLAGS], check=False
    )
    if routine.returncode not in (0, 2):
        routine.check_returncode()
    if routine.returncode == 0 and lock.read_bytes() != original:
        return

    manifest = json.loads(Path("composer.json").read_text())
    outdated = json.loads(output(
        "composer", "outdated", "--direct", "--locked", "--format=json",
        "--no-interaction", "--no-ansi", "--no-plugins", "--no-scripts",
    ))
    notes = []
    packages = outdated.get("locked", outdated.get("installed"))
    if not isinstance(packages, list):
        raise RuntimeError("Format inattendu pour les dépendances Composer verrouillées.")
    for package in sorted(packages, key=lambda p: p.get("latest-status") != "semver-safe-update"):
        name = package["name"]
        section = "require-dev" if name in manifest["require-dev"] else "require"
        if name not in manifest[section]:
            continue

        status = package.get("latest-status")
        if status == "semver-safe-update" and routine.returncode == 2:
            command = ["composer", "update", name, "--with-dependencies", *COMPOSER_FLAGS]
        elif status == "update-possible" and name not in COMPOSER_MANUAL:
            latest = re.fullmatch(r"v?(\d+\.\d+\.\d+)", package.get("latest") or "")
            if not latest:
                continue
            command = [
                "composer", "require", f"{name}:^{latest[1]}",
                "--with-all-dependencies", "--minimal-changes", *COMPOSER_FLAGS,
            ]
            if section == "require-dev":
                command.append("--dev")
        else:
            continue

        probe = subprocess.run([*command, "--dry-run"], check=False)
        if probe.returncode == 2:
            notes.append(f"- {name} : contraintes ou alertes Composer à examiner.")
            continue
        probe.check_returncode()
        subprocess.run(command, check=True)
        if lock.read_bytes() != original:
            break

    if routine.returncode == 2:
        notes.insert(0, "La mise à jour globale est bloquée par Composer. Les mises à jour ciblées sont évaluées séparément.")
    if notes:
        report.write_text("\n".join(notes) + "\n", encoding="utf-8")


def update_one_npm_major():
    upgrades = json.loads(output(
        "npm", "exec", "--yes", "--package=npm-check-updates@19.6.1", "--",
        "ncu", "--jsonUpgraded", "--peer", "--reject", ",".join(sorted(NPM_MANUAL)),
    ))
    path = Path("package.json")
    original = path.read_text()
    manifest = json.loads(original)
    locked = json.loads(Path("package-lock.json").read_text())["packages"]
    for name in sorted(upgrades):
        target = re.fullmatch(r"[~^]?(\d+)\.\d+\.\d+", upgrades[name])
        current = locked.get(f"node_modules/{name}", {}).get("version")
        if not current or not re.fullmatch(r"\d+\.\d+\.\d+", current) or not target:
            continue
        if int(target[1]) <= version(current)[0]:
            continue
        section = "dependencies" if name in manifest.get("dependencies", {}) else "devDependencies"
        if name not in manifest.get(section, {}) or name in NPM_MANUAL:
            continue
        manifest[section][name] = upgrades[name]
        path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
        install = ["npm", "install", "--package-lock-only", "--ignore-scripts", "--no-audit", "--no-fund"]
        trial = subprocess.run([*install, "--dry-run"], check=False, capture_output=True, text=True)
        if trial.returncode:
            path.write_text(original)
            if "ERESOLVE" in trial.stderr or "ETARGET" in trial.stderr:
                print(f"{name} : le résolveur npm demande une adaptation manuelle.")
                manifest = json.loads(original)
                continue
            raise RuntimeError(trial.stderr.strip())
        subprocess.run(install, check=True)
        return


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument("--actions", type=Path)
    modes.add_argument("--composer", type=Path)
    modes.add_argument("--npm-major", action="store_true")
    args = parser.parse_args()
    if args.actions:
        update_actions(args.actions)
    elif args.composer:
        update_composer(args.composer)
    else:
        update_one_npm_major()
