import streamlit as st
import pandas as pd

st.set_page_config(page_title="Quantum Tutor Data Studio", layout="wide")
raw = pd.read_csv("quantum_qa_raw.csv")
ad = pd.read_csv("adapted.csv")
m = raw.merge(ad[["prompt", "enhanced_completion"]], on="prompt", how="left")
fence = chr(96) * 3

st.title("Quantum Tutor Data Studio")
st.caption("A quantum computing and Qiskit Q&A dataset, adapted into friendly Hinglish explanations for first-year students using Adaption Adaptive Data.")

raw_words = raw["completion"].astype(str).str.split().str.len().mean()
new_words = m["enhanced_completion"].astype(str).str.split().str.len().mean()
with_code = int(m["enhanced_completion"].astype(str).str.contains(fence, regex=False).sum())

c1, c2, c3, c4 = st.columns(4)
c1.metric("Rows adapted", str(len(m)) + " / " + str(len(raw)))
c2.metric("Avg answer length (raw)", str(round(raw_words)) + " words")
c3.metric("Avg answer length (adapted)", str(round(new_words)) + " words")
c4.metric("Answers with Qiskit code", with_code)

tab1, tab2, tab3 = st.tabs(["Before vs After", "Raw data", "Adapted data"])

with tab1:
    q = st.selectbox("Pick a question", m["prompt"].tolist())
    row = m[m["prompt"] == q].iloc[0]
    left, right = st.columns(2)
    with left:
        st.subheader("Before (raw)")
        st.write(row["completion"])
    with right:
        st.subheader("After (adapted by Adaption)")
        st.markdown(str(row["enhanced_completion"]))

with tab2:
    st.dataframe(raw, use_container_width=True)

with tab3:
    s = st.text_input("Search adapted data")
    view = m
    if s:
        mask = m.astype(str).apply(lambda r: r.str.contains(s, case=False).any(), axis=1)
        view = m[mask]
    st.dataframe(view, use_container_width=True)
    st.download_button("Download adapted dataset", ad.to_csv(index=False), "adapted.csv")
