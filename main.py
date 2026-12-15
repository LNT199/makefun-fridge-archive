import os

MESSAGE = "Your sister's wedding rice is still in here. She's had a baby since. I'm not storing food anymore — I'm archiving your family."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(MESSAGE + "\n")
    print(MESSAGE)
    print(len(MESSAGE))


if __name__ == "__main__":
    main()
