import streamlit as st

st.title("AI Rekomendasi Belajar Siswa")

mtk = st.number_input("Nilai Matematika", 0, 100)
ing = st.number_input("Nilai Bahasa Inggris", 0, 100)
ips = st.number_input("Nilai IPS", 0, 100)

sulit = st.text_input("Pelajaran yang sulit:")
waktu = st.number_input("Waktu belajar per hari (menit)", 0, 300)

if st.button("Cek Rekomendasi"):
    if mtk < 75:
        st.write("📘 Fokus Matematika")
    if ing < 75:
        st.write("📗 Latihan Bahasa Inggris")
    if ips < 75:
        st.write("📙 Pelajari ulang IPS")

    if sulit:
        st.write("⚠️ Prioritaskan:", sulit)

    if waktu < 60:
        st.write("⏰ Tambah waktu belajar")

    if mtk >= 75 and ing >= 75 and ips >= 75:
        st.write("✅ Nilai bagus!")

    st.success("Semangat belajar 💪")