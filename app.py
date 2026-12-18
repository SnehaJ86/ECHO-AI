import streamlit as st
import pandas as pd
import plotly.express as px
import json
from datetime import datetime

from modules.extractor import extract_text_from_input
from echo_core import run_echo
from modules.report_generator import generate_pdf_report

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="ECHO AI",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# LOAD CSS
# ==========================================

def load_css():

    with open("assets/style.css", "r") as file:

        st.markdown(
            f"<style>{file.read()}</style>",
            unsafe_allow_html=True
        )


load_css()


# ==========================================
# SESSION STATE
# ==========================================

if "analysis_history" not in st.session_state:

    st.session_state.analysis_history = []


if "current_analysis" not in st.session_state:

    st.session_state.current_analysis = None


# ==========================================
# HELPER FUNCTIONS
# ==========================================

def get_all_claims():

    claims = []

    for analysis in st.session_state.analysis_history:

        for item in analysis["results"]:

            verification = item["verification"]

            claims.append({

                "Claim": item["claim"],

                "Verdict": verification["verdict"],

                "Confidence": verification.get(
                    "confidence", 0
                ),

                "Evidence": item.get("evidence", []),

                "Explanation": verification.get(
                    "explanation", ""
                )

            })

    return claims


def get_verdict_counts(claims):

    counts = {

        "SUPPORTED": 0,
        "REFUTED": 0,
        "MIXED": 0,
        "INSUFFICIENT": 0

    }

    for claim in claims:

        verdict = claim["Verdict"]

        if verdict in counts:

            counts[verdict] += 1

    return counts


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown(
        """
        <h1 style='color:#60a5fa;'>🔍 ECHO AI</h1>
        <p style='color:#94a3b8;'>
        Evidence Intelligence Platform
        </p>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    st.markdown("### Navigation")

    page = st.radio(

        "Select Page",

        [
            "Overview",
            "Verify Content",
            "Evidence Explorer",
            "Verification History"
        ],

        label_visibility="collapsed"

    )

    st.divider()

    st.markdown("### System Status")

    st.success("Application Running")

    st.caption("ECHO AI Version 2.0")


# ==========================================
# OVERVIEW PAGE
# ==========================================

if page == "Overview":

    st.markdown(
        "<p class='section-label'>DASHBOARD</p>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<p class='echo-title'>Welcome to ECHO AI</p>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<p class='echo-subtitle'>"
        "Evidence-based claim verification and "
        "intelligent content analysis."
        "</p>",
        unsafe_allow_html=True
    )

    st.divider()

    claims = get_all_claims()

    counts = get_verdict_counts(claims)

    total_claims = len(claims)

    total_sources = sum(

        len(claim["Evidence"])

        for claim in claims

    )

    # METRIC CARDS

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Claims",
        total_claims
    )

    col2.metric(
        "Supported",
        counts["SUPPORTED"]
    )

    col3.metric(
        "Refuted",
        counts["REFUTED"]
    )

    col4.metric(
        "Sources Retrieved",
        total_sources
    )

    st.divider()

    # CHARTS

    left, right = st.columns(2)

    with left:

        st.subheader("Verification Distribution")

        if total_claims > 0:

            chart_data = pd.DataFrame({

                "Verdict": list(counts.keys()),

                "Count": list(counts.values())

            })

            chart_data = chart_data[
                chart_data["Count"] > 0
            ]

            fig = px.pie(

                chart_data,

                names="Verdict",

                values="Count",

                hole=0.65,

                template="plotly_dark"

            )

            fig.update_layout(

                paper_bgcolor="#0b1120",

                plot_bgcolor="#0b1120",

                font_color="white"

            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        else:

            st.info(
                "Run your first verification to see analytics."
            )

    with right:

        st.subheader("Verdict Summary")

        for verdict, count in counts.items():

            st.write(
                f"**{verdict}:** {count}"
            )

            if total_claims:

                st.progress(count / total_claims)

            else:

                st.progress(0)

    st.divider()

    # RECENT ANALYSES

    st.subheader("Recent Analyses")

    if st.session_state.analysis_history:

        recent_data = []

        for analysis in reversed(
            st.session_state.analysis_history[-5:]
        ):

            recent_data.append({

                "Document": analysis["name"],

                "Input Type": analysis["input_type"],

                "Claims": len(analysis["results"]),

                "Date": analysis["date"]

            })

        df = pd.DataFrame(recent_data)

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info(
            "No analyses available yet. "
            "Go to Verify Content to get started."
        )


# ==========================================
# VERIFY CONTENT PAGE
# ==========================================

elif page == "Verify Content":

    st.markdown(
        "<p class='section-label'>ANALYSIS WORKSPACE</p>",
        unsafe_allow_html=True
    )

    st.title("Verify Content")

    st.write(
        "Analyze articles, documents and "
        "webpage content using ECHO AI."
    )

    input_type = st.selectbox(

        "Choose input type",

        ["Text", "PDF", "URL"]

    )

    content = None

    file_name = ""

    # TEXT INPUT

    if input_type == "Text":

        content = st.text_area(

            "Enter content to analyze",

            height=220,

            placeholder="Paste your article or text here..."

        )

        file_name = "Text Analysis"

    # PDF INPUT

    elif input_type == "PDF":

        uploaded_file = st.file_uploader(

            "Upload PDF",

            type=["pdf"]

        )

        if uploaded_file:

            content = uploaded_file

            file_name = uploaded_file.name

    # URL INPUT

    elif input_type == "URL":

        content = st.text_input(

            "Enter webpage URL",

            placeholder="https://example.com/article"

        )

        file_name = content if content else "URL Analysis"

    st.divider()

    # ANALYZE

    if st.button(
        "🔍 Analyze with ECHO",
        use_container_width=True
    ):

        if not content:

            st.warning(
                "Please provide content before analyzing."
            )

        else:

            try:

                with st.spinner(
                    "Extracting content..."
                ):

                    text = extract_text_from_input(

                        input_type.lower(),

                        content

                    )

                if not text or not text.strip():

                    st.error(
                        "No readable text found."
                    )

                    st.stop()

                with st.spinner(
                    "Extracting claims and investigating evidence..."
                ):

                    output = run_echo(text)

                results = output["results"]

                analysis = {

                    "name": file_name,

                    "input_type": input_type,

                    "date": datetime.now().strftime(
                        "%d-%m-%Y %H:%M"
                    ),

                    "results": results

                }

                st.session_state.current_analysis = analysis

                st.session_state.analysis_history.append(
                    analysis
                )

                st.success(
                    "Analysis completed successfully!"
                )

                st.rerun()

            except Exception as e:

                st.error(
                    f"Analysis failed: {str(e)}"
                )

    # DISPLAY RESULTS

    if st.session_state.current_analysis:

        analysis = st.session_state.current_analysis

        results = analysis["results"]

        st.divider()

        st.subheader("Verification Results")

        counts = {
            "SUPPORTED": 0,
            "REFUTED": 0,
            "MIXED": 0,
            "INSUFFICIENT": 0
        }

        for item in results:

            verdict = item["verification"]["verdict"]

            if verdict in counts:
                counts[verdict] += 1

        cols = st.columns(4)

        for index, (verdict, count) in enumerate(counts.items()):

            cols[index].metric(verdict, count)

        st.divider()

        for index, item in enumerate(results, 1):

            verification = item["verification"]

            verdict = verification["verdict"]

            with st.expander(
                f"Claim {index}: {item['claim']}",
                expanded=False
            ):

                st.markdown(f"### Verdict: {verdict}")

                st.write(verification["explanation"])

                st.write(
                    "Confidence:",
                    verification.get("confidence", "N/A")
                )

                st.markdown("#### Retrieved Evidence")

                for evidence in item.get("evidence", []):

                    st.markdown(
                        f"**{evidence.get('title', 'Source')}**"
                    )

                    st.write(evidence.get("content", ""))

                    url = evidence.get("url")

                    if url:
                        st.markdown(f"[View Source]({url})")

        # DOWNLOAD REPORTS

        st.divider()

        st.subheader("Download Reports")

        col1, col2 = st.columns(2)

        # PDF REPORT

        with col1:

            pdf_data = generate_pdf_report(results)

            st.download_button(
                label="📄 Download PDF Report",
                data=pdf_data,
                file_name="ECHO_AI_Verification_Report.pdf",
                mime="application/pdf",
                use_container_width=True
            )

        # JSON REPORT

        with col2:

            report = json.dumps(
                analysis,
                indent=4,
                default=str
            )

            st.download_button(
                label="Download JSON Report",
                data=report,
                file_name="echo_verification_report.json",
                mime="application/json",
                use_container_width=True
            )



# ==========================================
# EVIDENCE EXPLORER
# ==========================================
elif page == "Evidence Explorer":

    st.title("Evidence Explorer")

    st.write(
        "Explore the evidence retrieved during "
        "your verification sessions."
    )

    claims = get_all_claims()

    if claims:

        selected_verdict = st.selectbox(

            "Filter by verdict",

            [
                "ALL",
                "SUPPORTED",
                "REFUTED",
                "MIXED",
                "INSUFFICIENT"
            ]

        )

        for index, claim in enumerate(claims, 1):

            if (

                selected_verdict != "ALL"

                and claim["Verdict"] != selected_verdict

            ):

                continue

            with st.expander(
                f"Claim {index}: {claim['Claim']}"
            ):

                st.write(
                    "Verdict:",
                    claim["Verdict"]
                )

                st.write(
                    claim["Explanation"]
                )

                for evidence in claim["Evidence"]:

                    st.markdown(
                        f"**{evidence.get('title', 'Source')}**"
                    )

                    st.write(
                        evidence.get("content", "")
                    )

                    url = evidence.get("url")

                    if url:

                        st.markdown(
                            f"[Open Source]({url})"
                        )

    else:

        st.info(
            "No evidence available. "
            "Perform an analysis first."
        )


# ==========================================
# VERIFICATION HISTORY
# ==========================================

elif page == "Verification History":

    st.title("Verification History")

    st.write(
        "View analyses performed during this session."
    )

    if st.session_state.analysis_history:

        for index, analysis in enumerate(
            reversed(st.session_state.analysis_history),
            1
        ):

            with st.expander(
                f"{index}. {analysis['name']} "
                f"({analysis['date']})"
            ):

                st.write(
                    "Input Type:",
                    analysis["input_type"]
                )

                st.write(
                    "Total Claims:",
                    len(analysis["results"])
                )

                for item in analysis["results"]:

                    st.write(
                        item["claim"]
                    )

                    st.write(
                        "Verdict:",
                        item["verification"]["verdict"]
                    )

                    st.divider()

    else:

        st.info(
            "Your analysis history will appear here."
        )