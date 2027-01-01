import re
import pandas as pd
import streamlit as st

st.set_page_config(page_title="AI Invoice Automation", layout="wide")
st.title("AI Invoice Automation for SMEs")
st.write("Paste invoice text, extract key fields, validate total, export to Excel.")

text = st.text_area("Paste invoice text here", height=250, placeholder="Invoice No: INV-001\nDate: 2027-01-01\nCompany: ABC Ltd\nSubtotal: 1000\nTax: 200\nTotal: 1200")

def find(pattern, text):
    m = re.search(pattern, text, re.IGNORECASE)
    return m.group(1).strip() if m else ""

def money(pattern, text):
    value = find(pattern, text).replace(",", "").replace(" ", "")
    try:
        return float(value)
    except:
        return 0.0

if st.button("Extract Invoice Data"):
    data = {
        "invoice_no": find(r"Invoice\s*(?:No|Number|#)[:\s]*([A-Za-z0-9\-/]+)", text),
        "date": find(r"Date[:\s]*([0-9]{4}-[0-9]{2}-[0-9]{2}|[0-9]{2}[./][0-9]{2}[./][0-9]{4})", text),
        "company": find(r"Company[:\s]*(.+)", text),
        "subtotal": money(r"Subtotal[:\s]*([0-9,.\s]+)", text),
        "tax": money(r"Tax[:\s]*([0-9,.\s]+)", text),
        "total": money(r"Total[:\s]*([0-9,.\s]+)", text),
    }
    expected = round(data["subtotal"] + data["tax"], 2)
    data["validation"] = "OK" if expected == round(data["total"], 2) else f"MISMATCH: expected {expected}"

    df = pd.DataFrame([data])
    st.dataframe(df, use_container_width=True)

    if data["validation"] == "OK":
        st.success("Total validated successfully")
    else:
        st.error(data["validation"])
st.download_button("Download Excel CSV", df.to_csv(index=False), "invoice.csv", "text/csv") if 'df' in locals() else None
