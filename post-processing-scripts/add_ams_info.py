import json
import sys
import re

# ==========================
# CONFIG: Map filament names to RGB
# ==========================
# Example: material name -> RGB color
FILAMENT_COLORS = {
    "PLA": [255, 255, 255],
    "PETG": [0, 193, 174],
    "PETG_RED": [244, 0, 0],
    "PETG_YELLOW": [255, 235, 49],
    # Add more as needed
}

# Flush volumes example (can be adapted)
FLUSH_MULTIPLIER = 1.0
FLUSH_VECTOR_DEFAULT = [140.0]*16
FLUSH_MATRIX_DEFAULT = [
    0.0,538.0,612.0,691.0,157.0,0.0,496.0,539.0,173.0,276.0,0.0,214.0,196.0,278.0,240.0,0.0
]

# ==========================
# FUNCTIONS
# ==========================

def extract_filaments_from_gcode(gcode_lines):
    """
    Extract materials from toolchange comment blocks or T[n] commands.
    Returns a list of unique filament names in order of appearance.
    """
    filaments = []
    current_material = None

    for line in gcode_lines:
        line = line.strip()
        # Look for CP TOOLCHANGE comment
        match = re.match(r'; material : (.+?) -> (.+)', line)
        if match:
            old_mat, new_mat = match.groups()
            if new_mat not in filaments:
                filaments.append(new_mat)
        # Optional: detect T0/T1 commands if used instead of comment blocks
        t_match = re.match(r'T(\d+)', line)
        if t_match:
            tool_index = int(t_match.group(1))
            mat_name = f"TOOL{tool_index}"  # Optional mapping
            if mat_name not in filaments:
                filaments.append(mat_name)

    return filaments

def build_ams_info(filament_list):
    """
    Builds the AMS info block as a list of lines.
    """
    paint_info = []
    for index, mat in enumerate(filament_list):
        color = FILAMENT_COLORS.get(mat, [0,0,0])  # default black if unknown
        paint_info.append({
            "material_type": mat,
            "paint_color": color,
            "paint_index": index
        })
    
    project_info = {
        "flush_multiplier": FLUSH_MULTIPLIER,
        "flush_volumes_matrix": FLUSH_MATRIX_DEFAULT,
        "flush_volumes_vector": FLUSH_VECTOR_DEFAULT
    }

    ams_lines = [
        "; ams_info = begin",
        f"; paint_info = {json.dumps(paint_info)}",
        f"; project_info = {json.dumps(project_info)}",
        "; ams_info = end"
    ]
    return ams_lines

def append_ams_info_to_gcode(input_file, output_file):
    with open(input_file, "r") as f:
        gcode_lines = f.readlines()

    filaments = extract_filaments_from_gcode(gcode_lines)
    if not filaments:
        print("Warning: No filament changes detected, using default filament PLA")
        filaments = ["PLA"]

    ams_block = build_ams_info(filaments)

    # Remove any existing ams_info block at the end
    gcode_lines_cleaned = []
    skip = False
    for line in gcode_lines:
        if line.strip() == "; ams_info = begin":
            skip = True
        if not skip:
            gcode_lines_cleaned.append(line)
        if line.strip() == "; ams_info = end":
            skip = False

    # Append new AMS info at the end
    gcode_lines_cleaned.append("\n")
    for line in ams_block:
        gcode_lines_cleaned.append(line + "\n")

    # Write to output
    with open(output_file, "w") as f:
        f.writelines(gcode_lines_cleaned)

    print(f"AMS info appended for {len(filaments)} filaments: {filaments}")
    print(f"Output written to: {output_file}")

# ==========================
# MAIN
# ==========================
if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python add_ams_info.py input.gcode output.gcode")
        sys.exit(1)
    
    input_gcode = sys.argv[1]
    output_gcode = sys.argv[2]

    append_ams_info_to_gcode(input_gcode, output_gcode)

