import streamlit as st
import requests
import json
import pandas as pd
from datetime import datetime

API_URL = st.secrets.get("API_URL", "http://localhost:8000")

st.set_page_config(page_title="Contract Clause Risk Analyzer", layout="wide")
st.title("Contract Clause Risk Analyzer")
st.caption("Upload a contract, get risk scores per clause, and download an annotated PDF report")

with st.sidebar:
    st.header("Previous Analyses")
    try:
        resp = requests.get(f"{API_URL}/api/analyze", params={"limit": 20})
        if resp.status_code == 200:
            analyses = resp.json()
            if analyses:
                for item in analyses:
                    score = item.get("overall_risk_score", 0)
                    emoji = "Low" if score < 0.2 else "Medium" if score < 0.5 else "High"
                    with st.expander(f"[{emoji}] {item['filename']} (Score: {score:.2f})"):
                        st.write(f"**Clauses:** {item['clause_count']}")
                        st.write(f"**Created:** {item['created_at'][:16]}")
                        if item.get("annotated_pdf_url"):
                            pdf_resp = requests.get(f"{API_URL}{item['annotated_pdf_url']}")
                            if pdf_resp.status_code == 200:
                                st.download_button(
                                    "Download PDF",
                                    pdf_resp.content,
                                    file_name=f"Contract_Analysis_{item['id'][:8]}.pdf",
                                    mime="application/pdf"
                                )
            else:
                st.info("No analyses yet")
        else:
            st.warning("Could not load history")
    except:
        pass

st.subheader("Upload Contract")
uploaded_file = st.file_uploader("Choose a PDF, DOCX, or TXT file", type=["pdf", "docx", "txt"])
if uploaded_file:
    if st.button("Analyze Contract"):
        with st.spinner("Processing contract... This may take a moment."):
            files = {"file": (uploaded_file.name, uploaded_file.getvalue(), uploaded_file.type)}
            try:
                resp = requests.post(f"{API_URL}/api/analyze", files=files, timeout=120)
                if resp.status_code == 200:
                    data = resp.json()
                    st.session_state["result"] = data
                    st.success("Analysis complete!")
                else:
                    st.error(f"Error: {resp.text}")
            except Exception as e:
                st.error(f"Connection error: {e}")

if "result" in st.session_state:
    data = st.session_state["result"]
    st.divider()
    st.subheader(f"Analysis: {data['filename']}")

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Clauses", data["clause_count"])
    col2.metric("Overall Risk Score", f"{data['overall_risk_score']:.2f}")
    col3.metric("Analyzed", data["created_at"][:16])

    risks = [c['risk_level'] for c in data['clauses']]
    risk_counts = {"high": 0, "medium": 0, "low": 0}
    for r in risks:
        risk_counts[r] = risk_counts.get(r, 0) + 1
    st.write("**Risk Distribution**")
    col_high, col_med, col_low = st.columns(3)
    col_high.metric("High", risk_counts["high"])
    col_med.metric("Medium", risk_counts["medium"])
    col_low.metric("Low", risk_counts["low"])

    st.subheader("Clause-level Analysis")
    df_data = []
    for c in data['clauses']:
        df_data.append({
            "Clause #": c['clause_index']+1,
            "Clause Text": c['clause_text'][:100] + "..." if len(c['clause_text']) > 100 else c['clause_text'],
            "Risk Score": f"{c['risk_score']:.2f}",
            "Risk Level": c['risk_level'].upper(),
            "Best Match": c.get('best_match', '')[:60] + "...",
            "Explanation": c.get('explanation', '')[:80] + "..."
        })
    df = pd.DataFrame(df_data)
    st.dataframe(df, use_container_width=True, hide_index=True)

    if data.get("annotated_pdf_url"):
        pdf_resp = requests.get(f"{API_URL}{data['annotated_pdf_url']}")
        if pdf_resp.status_code == 200:
            st.download_button(
                "Download Annotated PDF Report",
                pdf_resp.content,
                file_name=f"Contract_Analysis_{data['id'][:8]}.pdf",
                mime="application/pdf"
            )
