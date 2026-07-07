def clean_text(text):
    lines = text.split("\n")

    cleaned = []

    for line in lines:
        line = line.strip()

        if line:
            cleaned.append(line)

    return "\n".join(cleaned)
