import os
import re
import sys
"""
sample input text inside a file:

merge-media/
│
├── merge_media/
│   ├── __init__.py
│   └── cli.py        
│
├── pyproject.toml
├── README.md
└── .gitignore

"""

def create_structure_from_file(file_path, base_path):
    with open(file_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    # Normalize base path
    base_path = os.path.abspath(base_path)

    stack = [base_path]

    for line in lines:
        if not line.strip():
            continue

        raw_line = line.rstrip("\n")

        # Remove tree drawing characters
        name = re.sub(r"[│├└─ ]+", "", raw_line)

        # Determine depth (indent level)
        indent = raw_line.count("│") + raw_line.count("    ")

        # Adjust stack
        while len(stack) > indent + 1:
            stack.pop()

        current_path = os.path.join(stack[-1], name)

        if name.endswith("/"):
            dir_path = current_path.rstrip("/")
            os.makedirs(dir_path, exist_ok=True)
            stack.append(dir_path)
            print(f"📁 {dir_path}")

        elif "." in name:
            os.makedirs(os.path.dirname(current_path), exist_ok=True)
            if not os.path.exists(current_path):
                open(current_path, "w").close()
            print(f"📄 {current_path}")

        else:
            os.makedirs(current_path, exist_ok=True)
            stack.append(current_path)
            print(f"📁 {current_path}")


def parse_cli():
    """
    Usage:
    python generate_structure.py <structure.txt> --output <absolute_path>
    """

    if len(sys.argv) < 2:
        print("❌ Usage:")
        print("python generate_structure.py <structure.txt> --output <absolute_path>")
        sys.exit(1)

    structure_file = sys.argv[1]

    # Default base path = current directory
    base_path = "."

    if "--output" in sys.argv:
        idx = sys.argv.index("--output")

        try:
            base_path = sys.argv[idx + 1]
        except IndexError:
            raise ValueError("❌ --output requires a path")

        if not os.path.isabs(base_path):
            raise ValueError("❌ Please provide an absolute path for --output")

    return structure_file, base_path


if __name__ == "__main__":
    try:
        structure_file, base_path = parse_cli()
        create_structure_from_file(structure_file, base_path)

    except Exception as e:
        print(f"\n❌ Error: {e}\n")
        sys.exit(1)