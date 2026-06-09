import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from dotenv import load_dotenv

load_dotenv()

# ── Page Config ──────────────────────────────────────────
st.set_page_config(page_title="Apple Earnings Extractor", page_icon="📊")
st.title("📊 Earnings Data Extractor")
st.write("Paste a financial news article and extract key earnings metrics.")

# ── LangChain Setup ───────────────────────────────────────
parser = JsonOutputParser()

prompt = PromptTemplate.from_template("""
From the below news article, extract revenue and eps in JSON format 
containing the following keys:
'revenue_actual', 'revenue_expected', 'eps_actual', 'eps_expected'

Only return valid JSON. No preamble.

Article
======
{article}
""")

llm = ChatGroq(model_name="llama-3.3-70b-versatile", temperature=0)
chain = prompt | llm | parser

# ── UI ────────────────────────────────────────────────────
article_text = st.text_area(
    label="Paste News Article Here",
    height=200,
    placeholder="Apple Inc. reported revenue of $111.18 billion..."
)

if st.button("Extract Metrics"):
    if article_text.strip() == "":
        st.warning("Please paste an article first!")
    else:
        with st.spinner("Extracting..."):
            result = chain.invoke({"article": article_text})

        st.success("Extraction Complete!")

        # Show metrics in nice cards
        col1, col2 = st.columns(2)
        col3, col4 = st.columns(2)

        col1.metric("Revenue Actual",   f"${result.get('revenue_actual')}B")
        col2.metric("Revenue Expected", f"${result.get('revenue_expected')}B")
        col3.metric("EPS Actual",       f"${result.get('eps_actual')}")
        col4.metric("EPS Expected",     f"${result.get('eps_expected')}")

        # Also show raw JSON
        st.subheader("Raw JSON Output")
        st.json(result)