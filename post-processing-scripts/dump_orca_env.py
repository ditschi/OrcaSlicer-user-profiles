#!/usr/bin/env python3
import os
import sys
import yaml
from pathlib import Path

def main():
    # Determine output directory — same as sliced file if available
    output_name = os.getenv("SLIC3R_PP_OUTPUT_NAME")
    if output_name:
        output_path = Path(output_name).with_suffix(".env.yml")
    else:
        output_path = Path("orca_env_dump.yml")

    # Capture all environment variables
    env_data = dict(os.environ)

    # Write YAML file
    with open(output_path, "w", encoding="utf-8") as f:
        yaml.dump(
            env_data,
            f,
            default_flow_style=False,
            allow_unicode=True,
            sort_keys=True
        )

    print(f"[INFO] Dumped {len(env_data)} environment variables to:")
    print(f"       {output_path}")
    print()
    print("Example variables:")
    for key in sorted(env_data.keys()):
        if key.startswith("SLIC3R") or "FILAMENT" in key or "COLOR" in key:
            print(f"  {key} = {env_data[key]}")

if __name__ == "__main__":
    try:
        import yaml
    except ImportError:
        print("[ERROR] PyYAML not installed. Install with:")
        print("   pip install pyyaml")
        sys.exit(1)
    main()

