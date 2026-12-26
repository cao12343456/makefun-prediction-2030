"""Save my 2030 world prediction to entry.txt.

Judgmental fridges and gossiping cars, compressed into one line
and written wherever the runner wants its entries.
"""

import os

ENTRY = "By 2030 my fridge will judge my life choices, my car will gossip with traffic lights, and meetings will finally be emails sent by robots."


def where_to_write():
    # The harness mounts /output; locally we just make our own.
    if os.path.isdir("/output"):
        return "/output"
    local_dir = os.path.join(os.getcwd(), "output")
    os.makedirs(local_dir, exist_ok=True)
    return local_dir


def main():
    file_path = os.path.join(where_to_write(), "entry.txt")
    with open(file_path, "w", encoding="utf-8") as stream:
        stream.write(ENTRY + "\n")
    print(file_path)


if __name__ == "__main__":
    main()
