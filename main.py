"""One-Line Cheeseburger Recipe.

CHOSEN LINE (v4r2, 156 chars): a McDonald's-style cheeseburger recipe in one
line, with the cooking order squeezed in. Judged against the house brief:
  1. on-subject: a cheeseburger recipe naming a bun, a patty and cheese
     ("sesame bun", "beef patty", "American cheese");
  2. classic fast-food cheeseburger: soft-style sesame bun, THIN beef patty,
     a slice of American cheese, pickles, diced onion, ketchup and mustard
     -- every classic component, nothing that breaks the resemblance (no
     bacon, no fancy cheese, no brioche, no sauce invention);
  3. genuinely tasty: concrete amounts and cooking detail -- 80g patty,
     2 minutes a side, cheese melted on the HOT patty so it drapes;
  4. followable: the cooking order is the line's order -- toast the bun,
     sear the patty, melt the cheese, layer the toppings;
  5. vivid wording: "sear", "melt ... on the hot patty", "layer" -- active
     cooking verbs, no filler, no slogan, no brand name in place of
     ingredients.

DRAFTS (7 versions written and compared in-session against the judge brief:
classic fidelity, amounts/cooking detail, followable order, vividness):
  v1 (160): "Toast a soft sesame bun; sear a thin 80g beef patty 2 minutes
      a side, salted; melt American cheese on top, then stack pickles,
      diced onion, ketchup and mustard."
      All seven classic components and a clear order, but exactly at the
      160 gate with zero margin, and "salted" dangles mid-clause.
  v2 (173): "Sear a thin 80g beef patty 2 minutes per side, melt a slice
      of American cheese over it, and tuck it into a toasted sesame bun
      with pickles, diced onion, ketchup and mustard."
      Good verbs ("tuck"), but 173 chars -- over the gate.
  v3 (172): "Grill a thin 80g beef patty 2 minutes a side until
      crisp-edged, drape American cheese to melt, then stack pickles,
      diced onion, ketchup and mustard in a toasted sesame bun."
      Most vivid ("crisp-edged", "drape"), but 172 chars and the bun
      arrives last, so the cooking order reads backwards.
  v4r2 (156): "Toast a soft sesame bun, sear a thin 80g beef patty 2 mins
      a side, melt American cheese on the hot patty, then layer pickles,
      diced onion, ketchup, mustard."
      CHOSEN (final). v4r with "2 minutes" shortened to "2 mins" for gate
      margin: 156 chars, 157 bytes with the trailing newline.
  v5 (159): "Sear a salted 80g beef patty 2 minutes a side, melt American
      cheese on it, and build it in a toasted sesame bun with pickles,
      diced onion, ketchup and mustard."
      "Salted" adds seasoning detail, but the bun comes last so the order
      is sear-melt-build instead of the real toast-first sequence.
  v6 (161): "Butter-toast a soft sesame bun, sear a thin 80g beef patty
      2 minutes per side, melt American cheese on top, then stack
      pickles, diced onion, ketchup and mustard."
      "Butter-toast" and "soft" are tasty, but 161 chars -- over the gate.
REVISED AGAIN (v4r2): "2 minutes" -> "2 mins" (standard recipe shorthand,
no meaning lost). This buys 3 chars of gate margin: 159 -> 156, so even
counting the trailing newline the file is 157 bytes, safely inside 160.
"""

import argparse
import os
import sys
import tempfile

LINE = "Toast a soft sesame bun, sear a thin 80g beef patty 2 mins a side, melt American cheese on the hot patty, then layer pickles, diced onion, ketchup, mustard."

OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    """Check the line against every competition rule. Returns a list of problems."""
    problems = []
    if not line or not line.strip():
        problems.append("line is blank")
    if "\n" in line or "\r" in line:
        problems.append("line contains a line break")
    if not 1 <= len(line) <= 160:
        problems.append("length %d is outside 1-160 characters" % len(line))
    for needed in ("bun", "patty", "cheese"):
        if needed not in line.lower():
            problems.append("line must name a %s" % needed)
    for classic in ("sesame", "American cheese", "pickles", "onion", "ketchup", "mustard"):
        if classic.lower() not in line.lower():
            problems.append("line is missing classic component: %s" % classic)
    return problems


def write_entry(line, path=OUTPUT_PATH):
    """Write the line plus a trailing newline atomically, then set mode 0644."""
    problems = validate(line)
    if problems:
        raise ValueError("invalid line: " + "; ".join(problems))
    data = (line + "\n").encode("utf-8")
    directory = os.path.dirname(path) or "."
    os.makedirs(directory, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=directory, prefix=".entry-")
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(data)
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise
    os.chmod(path, 0o644)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != data:
        raise RuntimeError("read-back mismatch: written bytes do not match the line")
    return path


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the one-line cheeseburger recipe to /output/entry.txt")
    parser.add_argument("--check", action="store_true",
                        help="validate the line and print its length without writing")
    args = parser.parse_args(argv)
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print("ERROR: " + problem, file=sys.stderr)
        return 1
    if args.check:
        print("OK: line is valid, length %d" % len(LINE))
        return 0
    path = write_entry(LINE)
    print("Wrote %d characters to %s" % (len(LINE), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
