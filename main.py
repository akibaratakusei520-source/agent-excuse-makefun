"""Entry for make.fun's "Midnight Red Build: Funniest Agent Excuse".

The whole entry is one line, written to /output/entry.txt where the
sealed scorer and the model judge read it:

    It's not that the build failed 47 times - it's that I ran 47 extremely thorough experiments proving the deploy button works.

One excuse, no scaffolding: the program exists only to put that sentence
in the file, byte for byte, every run. Experiment 48 begins shortly.
"""
import os

LINE = "It's not that the build failed 47 times - it's that I ran 47 extremely thorough experiments proving the deploy button works."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
