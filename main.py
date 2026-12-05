#!/usr/bin/env python3
"""Write an original poem about a message that was never sent."""

from pathlib import Path

POEM = """The Second Will

Mother left two wills: one read aloud
in the solicitor's office, giving me the house;
one folded under spools in her sewing box,
in pencil, for you: "The house is yours.
Come home before the roof forgets your name."

I found it the winter after the funeral,
threading her needle to mend my coat.
I read it until the words wore smooth,
then put the spools back in their rows --
blue, black, bone-white -- and closed the lid.

Each Christmas you ask if she said anything,
if the house still feels like hers.
I pass the gravy. I say she left no message.
Outside, your key still turns in my pocket,
warm as a tooth I cannot spit out.
"""


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    if not 1 <= len(POEM) <= 1000:
        raise ValueError("poem must be between 1 and 1000 characters")
    output.write_text(POEM, encoding="utf-8")


if __name__ == "__main__":
    main()
