from planner import create_plan
from summarizer import summarize_research
from followup import generate_followup_queries
from researcher import search_web
from reflection import reflect
from writer import write_report


topic = input(
    "Research Topic: "
).strip()

plan = create_plan(
    topic
)

all_research = ""

for step in plan:

    print(
        f"\nResearching: {step}"
    )

    result = search_web(
        step
    )

    all_research += (
        f"\n\n## {step}\n\n"
        + result
    )

summary = summarize_research(
    all_research
)

all_research += (
    "\n\n# AI Generated Summary\n\n"
    + summary
)

review = reflect(
    all_research
)

print(
    "\nReflection:\n"
)

print(review)

followups = generate_followup_queries(
    topic,
    review
)

print(
    "\nFollow-Up Research Tasks:\n"
)

print(followups)

all_research += (
    "\n\n# Reflection\n\n"
    + review
)

all_research += (
    "\n\n# Follow-Up Tasks\n\n"
    + followups
)

print(
    "\nAgent decided more research is needed..."
)

queries = []

for line in followups.split("\n"):

    line = line.strip()

    if (
        line.startswith("*")
        or line.startswith("-")
        or line.startswith("1.")
        or line.startswith("2.")
        or line.startswith("3.")
    ):

        line = (
            line.replace("*", "")
            .replace("-", "")
            .replace("1.", "")
            .replace("2.", "")
            .replace("3.", "")
            .strip()
        )

        if len(line) > 10:

            queries.append(line)

for query in queries[:3]:

    print(
        f"\nExecuting: {query}"
    )

    try:

        new_research = search_web(
            query
        )

        all_research += (
            f"\n\n## Follow-Up Research: {query}\n\n"
            + new_research
        )

    except Exception as e:

        print(
            f"Error: {e}"
        )

report = write_report(
    topic,
    all_research
)

print(
    f"\nReport saved as {report}"
)