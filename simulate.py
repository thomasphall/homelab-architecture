import json, sys
from pathlib import Path
services = json.loads(Path("topology.json").read_text())
if not services or any(not paths or not all(paths) for paths in services.values()):
    raise ValueError("Each service needs at least one nonempty path")
roles = {r for paths in services.values() for path in paths for r in path}
down = set(sys.argv[1:])
if down - roles:
    raise SystemExit("Available roles are " + ", ".join(sorted(roles)))
print("Offline roles = " + (", ".join(sorted(down)) or "none"))
for name, paths in services.items():
    for i, path in enumerate(paths):
        if down.isdisjoint(path):
            print(f"{name:20} {'fallback' if i else 'primary':10} {' + '.join(path)}")
            break
    else:
        print(f"{name:20} unavailable")
