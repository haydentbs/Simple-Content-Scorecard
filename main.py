import json
import sys

from graph import run



if __name__ == "__main__":
    if len(sys.argv) > 1:
        user_content = sys.argv[1]
    else:
        print("Enter content to evaluate (end with Ctrl-D):")
        user_content = sys.stdin.read().strip()
    if not user_content:
        print("No content provided.")
        raise SystemExit(1)
    result = run(user_content)
    print(json.dumps(result, indent=2))

