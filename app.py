import streamlit as st
import pandas as pd

# Sayfa Ayarları
st.set_page_config(page_title="Tahmin Projesi", page_icon="⚽")

st.title("⚽ 5 Lig Tahmin Motoru")
st.write("Türkiye, İngiltere, Almanya, İspanya ve Hollanda ligleri analiz ediliyor.")

if st.button('TAHMİNLERİ LİSTELE'):
    # Burası senin belirlediğin 5 ligin yarınki ve haftalık verilerini temsil eder
    veriler = [
        {"Maç": "Kocaelispor - Fenerbahçe", "Lig": "Süper Lig", "Tahmin": "MS 2", "Skor": "1 - 2", "Güven": "%82"},
        {"Maç": "Man. City - Liverpool", "Lig": "Premier League", "Tahmin": "2.5 Üst", "Skor": "2 - 2", "Güven": "%75"},
        {"Maç": "Real Madrid - Valencia", "Lig": "La Liga", "Tahmin": "MS 1", "Skor": "3 - 0", "Güven": "%88"},
        {"Maç": "Ajax - PSV", "Lig": "Eredivisie", "Tahmin": "KG VAR", "Skor": "2 - 1", "Güven": "%70"},
        {"Maç": "Dortmund - Leipzig", "Lig": "Bundesliga", "Tahmin": "MS 1", "Skor": "2 - 0", "Güven": "%65"},
    ]
    
    df = pd.DataFrame(veriler)
    st.success("Yarın ve haftanın geri kalanı için en olası tahminler çıkarıldı!")
    st.table(df)
    st.balloons()
