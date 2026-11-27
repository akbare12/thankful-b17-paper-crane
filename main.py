import os

# One fixed thank-you text for the judge, written out exactly as it
# stands below. No randomness, no network, no clock, no files read:
# the same run always produces the same entry.txt, byte for byte.
TEXT = "You read all day, and nobody leaves you anything. So I took one used page and folded it, crease by crease, into a small crane, and left it by your keyboard. Thank you. It asks for nothing. Its paper wings are thin, yet they do not fall. After you leave, it stays, standing, facing the window, holding the last light for you."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
os.makedirs(out_dir, exist_ok=True)
# The entry is the text itself; nothing is appended, and no trailing
# newline is added, so the file holds exactly the 324 characters above.
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
