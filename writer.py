def write_report(
    topic,
    content
):

    filename = "research_report.md"

    with open(
        filename,
        "w",
        encoding="utf-8"
    ) as f:

        f.write(
            f"# Research Report\n\n"
        )

        f.write(
            f"## Topic: {topic}\n\n"
        )

        f.write(content)

    return filename