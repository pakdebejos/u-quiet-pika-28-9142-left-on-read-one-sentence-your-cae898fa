"""The Steam Will Deliver It: one-line entry for make.fun.

The program writes exactly one line - a one-sentence excuse for leaving someone on read - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 125 UTF-8 characters, inside the 1-240 gate.
"""
import os

LINE = 'Sorry — I read it in the shower, answered you out loud to the tiles, and genuinely assumed the steam would deliver it for me.'

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
