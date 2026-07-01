import streamlit as st
import pandas as pd

st.set_page_config(page_title="Churn Risk Dashboard", layout="centered")

st.title("Seller Churn Risk Dashboard")
st.caption("Draft v0.1 | Deadline: Jumat")

st.warning("⚠️ Status: Menggunakan data dummy untuk testing")

try:
    df = pd.read_csv('seller_data.csv')
except FileNotFoundError:
    st.error("File `seller_data.csv` tidak ditemukan. Upload file terlebih dahulu.")
    st.stop()

seller_list = df['seller_id'].tolist()
selected = st.selectbox("Pilih Seller ID:", seller_list)

data = df[df['seller_id'] == selected].iloc[0]

st.write("---")
col1, col2 = st.columns(2)
col1.metric("Risk Score", f"{data['churn_prob']:.0%}")
col2.metric("Tidak Aktif Selama", f"{data['recency_days']} hari")

st.write("---")
st.subheader("Rekomendasi Aksi:")

if data['churn_prob'] > 0.7 and data['recency_days'] > 90:
    st.error("🚨 Prioritas Tinggi: Seller >90 hari tidak aktif + High Risk. Segera hubungi.")
elif data['churn_prob'] > 0.7:
    st.warning("⚠️ Perlu Perhatian: High Risk. Kirim penawaran/insentif 30 hari.")
else:
    st.success("✅ Aman: Risk rendah. Lanjutkan monitoring rutin.")

st.write("---")
st.caption("Next: Update dengan data real")