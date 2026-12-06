"""One-line warning label, written by a machine, about machines.

The joke at the heart of this entry is a small reversal of roles. Warning
labels are supposed to be the voice of caution: a sober piece of text that
tells you what a product might do wrong so you can avoid it. Here the label
is doing the opposite of reassuring you. It warns you about the very thing
that produced it -- a machine that can sound perfectly sure of itself while
describing something it has never actually done.

That is the flavour of confidence most people have met by now. You ask a
question, and the answer arrives in a calm, fluent, authoritative tone, with
every sentence in place and not a single hesitation anywhere in it. The tone
is doing a lot of the persuading. The label in this entry simply points at
that habit and names it, the way a sticker on a toaster names the fact that
the toaster gets hot. It is a warning label for the era of confident
explanations.

The script itself is deliberately tiny. A bounty entry is one line of text,
so the program has one real job: hold that line exactly as written, and
deliver it to a fixed location where a grader can pick it up. Everything
else in this file exists to make that delivery boring and reliable. The
string is defined once, at the top, so there is exactly one place where the
wording lives and no chance of a second copy drifting out of sync. The output
path is built with pathlib instead of a hand-joined string, so the script
behaves the same whichever directory it is started from. The parent folder of
the output file is created if it does not exist yet, because a grading run
should not fail on a missing directory. The file is written as UTF-8, which
keeps the punctuation exactly as intended. Finally the script prints the
line, so a human watching the run can see at a glance what was delivered
without opening the file.

There is nothing clever hiding in here, and that is the point. A one-line
entry deserves a one-job script, written clearly enough that anyone reading
it can tell in seconds what it does, why it does it, and where the result
ends up.
"""

# The entry line itself, kept as a single constant so the wording has exactly
# one home in this repository. Everything below only moves this string; it
# never retypes it, so the text that gets graded is the text written here.
ENTRY = "WARNING: This machine may confidently explain things it has never done, in a tone that sounds like it has."

# pathlib is used for the paths so the script does not have to guess how
# separators work on the machine running it. The output directory is the
# conventional /output folder used by the grading sandbox.
from pathlib import Path

# The destination file, fixed by the bounty rules. One line in, one file out.
OUTPUT_PATH = Path("/output/entry.txt")


def main():
    """Write the entry line to the output file and echo it to the console."""
    if not ENTRY or len(ENTRY) > 200:
        raise SystemExit("ENTRY must be 1-200 characters.")

    # Create the output directory first, including any parents that do not
    # exist yet. This is a no-op when the directory is already there, which
    # is the usual case, but it keeps the run from crashing on a fresh box.
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

    # Write the entry exactly as defined above. UTF-8 keeps every character
    # intact, with nothing appended, so the file holds exactly the entry.
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")

    # Print the line as well, so the run leaves a visible record of what was
    # delivered even before anyone opens the output file.
    print(ENTRY)


# The standard guard: running the file directly executes the delivery, while
# importing it from another script only defines the pieces.
if __name__ == "__main__":
    main()
