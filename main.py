"""The pillow's alibi, one funny line for a make.fun bounty."""
import os

ENTRY = (
    "I did not make him late; I refused to release a hostage "
    "who kept bargaining for five more minutes."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    assert 1 <= len(ENTRY) <= 160
    print(f"entry written ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
