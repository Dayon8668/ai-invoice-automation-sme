import streamlit as st
import pandas as pd
import re

st.title("AI Invoice Automation for SMEs")
st.write("Paste invoice text, extract data, validate total, download Excel CSV.")

text = st.text_area("Invoice Text", "Invoice No: INV-001\nDate: 2027-01-01\nCompany: ABC Ltd\nSubtotal: 1000\nTax: 200\nTotal: 1200", height=180)

def find(pattern):
    m = re.search(pattern, text, re.I)
    return m.group(1).strip() if m else ""

def num(pattern):
    v = find(pattern).replace(",", "")
    return float(v) if v else 0

if st.button("Extract Invoice Data"):
    subtotal = num(r"Subtotal:\s*([\d,.]+)")
    tax = num(r"Tax:\s*([\d,.]+)")
    total = num(r"(?<!Sub)Total:\s*([\d,.]+)")
    ok = abs((subtotal + tax) - total) < 0.01
    st.session_state.df = pd.DataFrame([{
        "invoice_no": find(r"Invoice No:\s*(.+)"),
        "date": find(r"Date:\s*(.+)"),
        "company": find(r"Company:\s*(.+)"),
        "subtotal": subtotal,
        "tax": tax,
        "total": total,
        "validation": "OK" if ok else "Mismatch"
    }])

if "df" in st.session_state:
    df = st.session_state.df
    st.dataframe(df, use_container_width=True)
    if df.iloc[0]["validation"] == "OK":
        st.success("Total validated successfully")
    else:
        st.error("Total mismatch")
    st.download_button("Download Excel CSV", df.to_csv(index=False), "invoice.csv", "text/csv")
