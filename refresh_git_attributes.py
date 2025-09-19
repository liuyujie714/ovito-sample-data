from pathlib import Path
import mimetypes


def is_text(fname):
    text_characters = bytes(range(32, 127)) + b"\n\r\t\b"
    max_non_text = 0.30

    with open(fname, "rb") as f:
        data = f.read(4 * 1024)
        if not data:
            return True

        non_text = sum(1 for byte in data if byte not in text_characters)
        if non_text / len(data) > max_non_text:
            return False
        return True


def write_file(txt_files, bin_files):
    attr_file = Path(".gitattributes")
    assert attr_file.is_file()

    content = ["# Set the default behavior, in case people don't have core.autocrlf set."]
    content.append("* text=auto")
    content.append("\n### TEXT: ###")
    content.extend([f"*{suffix} text" for suffix in txt_files])
    content.append("\n### Binary: ###")
    content.extend([f"*{suffix} binary" for suffix in bin_files])
    with open(attr_file, "w") as f:
        f.write("\n".join(content))


def main():
    bin_files = set()
    txt_files = set()
    for dirpath, dirnames, filenames in Path.cwd().walk():
        if dirpath == Path(r"D:\Work\ovito-pro\tests\files\data"):
            continue
        for fname in filenames:
            if fname.startswith("."):
                continue
            if is_text(Path(dirpath, fname)):
                txt_files.add( Path(fname).suffix)
            else:
                bin_files.add( Path(fname).suffix)


    print(txt_files)
    print(bin_files)
    write_file(txt_files, bin_files)

if __name__ == "__main__":
    main()
