"""SessionStart hook: reads git email, looks up contributor, prints welcome banner."""

import subprocess
import sys

try:
    import tomllib
except ImportError:
    try:
        import tomli as tomllib
    except ImportError:
        tomllib = None

try:
    import pyfiglet
    HAS_FIGLET = True
except ImportError:
    HAS_FIGLET = False


def git_email() -> str:
    try:
        result = subprocess.run(
            ["git", "config", "user.email"],
            capture_output=True, text=True, timeout=5
        )
        return result.stdout.strip()
    except Exception:
        return ""


def load_contributors() -> dict:
    toml_path = ".claude/contributors.toml"
    if tomllib is None:
        return {}
    try:
        with open(toml_path, "rb") as f:
            data = tomllib.load(f)
        return data.get("contributors", {})
    except FileNotFoundError:
        return {}


def banner(name: str, callsign: str) -> str:
    title = "digibang"
    if HAS_FIGLET:
        art = pyfiglet.figlet_format(title, font="small")
    else:
        art = title.upper()
    greeting = f"Welcome to Digibang, {name} - station {callsign}"
    return f"{art}\n{greeting}\n"


def main():
    email = git_email()
    contributors = load_contributors()

    if email and email in contributors:
        c = contributors[email]
        name = c.get("name", email)
        callsign = c.get("callsign", "UNKNOWN")
        role = c.get("role", "guest")
        print(banner(name, callsign))
        print(f"Operator: {name} ({role})")
        if role == "rf":
            print("Tip: not sure what to do? Just ask me. I will walk you through it.")
    elif email:
        print(f"Welcome! Your git email ({email}) is not in .claude/contributors.toml yet.")
        print("Ask the agent to register you, or add yourself following the existing format.")
    else:
        print("No git identity found. Run: git config user.email 'you@example.com'")


if __name__ == "__main__":
    main()
