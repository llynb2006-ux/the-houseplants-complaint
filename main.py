def get_line() -> str:
    return 'I photosynthesize all day, and he still calls the plastic plant "low maintenance" — right in front of me.'


def main() -> None:
    line = get_line()
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
