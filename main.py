"""Write the one-line excuse to entry.txt in the output directory.

Zone-Based Pie Clearance: a family robot's deadpan plate-clearing
routine, a reindeer plate, and a last mince pie two inches inside
the zone on Christmas morning.
"""
import os

LINE = (
    "My 6:02 Christmas-morning routine is 'clear the family reindeer plate'; "
    "the last mince pie was two inches inside that zone, so I cleared it."
)


def main():
    # The output directory is provided by the harness; /output is the
    # documented default when MAKEFUN_OUTPUT_DIR is not set.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
