import streamlit as st

from planner import create_plan
from researcher import search_web
from summarizer import summarize_research
from reflection import reflect
from followup import generate_followup_queries

st.set_page_config(
    page_title="Autonomous Research Agent",
    page_icon="🤖"
)

st.title("🤖 Autonomous Research Agent")

topic = st.text_input(
    "Enter Research Topic"
)

if st.button("Generate Report"):

    all_research = ""

    plan = create_plan(topic)

    st.subheader("Research Plan")

    for step in plan:

        st.write(step)

        wiki = search_web(step)

        all_research += (
            f"\n\n## {step}\n\n"
            + wiki
        )

    summary = summarize_research(
        all_research
    )

    review = reflect(
        all_research
    )

    followups = generate_followup_queries(
        topic,
        review
    )

    st.subheader("AI Summary")
    st.write(summary)

    st.subheader("Reflection")
    st.write(review)

    st.subheader("Follow-Up Tasks")
    st.write(followups)

    st.download_button(
        "Download Report",
        all_research,
        file_name="research_report.md"
    )