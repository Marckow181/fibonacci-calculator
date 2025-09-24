import streamlit as st
import pandas as pd

# Tytuł aplikacji
st.title("Kalkulator Poziomów Cenowych Fibonacciego")

# Opis
st.markdown("""
Aplikacja wyświetla poziomy cenowe na podstawie podanych ćwiartek (0–25%, 25–50%, 50–75%, 75–100%) 
z uwzględnieniem poziomów Fibonacciego: 23,6%, 38,2%, 61,8% (złota proporcja) oraz 78,6%.
""")

# Dane w formie słownika
data = {
    "Ćwiartka": ["0–25%", "25–50%", "50–75%", "75–100%"],
    "Start → Koniec": ["2087 → 2264", "2264 → 2441", "2441 → 2618", "2618 → 2795"],
    "23,6%": [2128.8, 2305.8, 2482.8, 2659.8],
    "38,2%": [2154.6, 2331.6, 2508.6, 2685.6],
    "61,8% (złota)": [2196.4, 2373.4, 2550.4, 2727.4],
    "78,6%": [2226.1, 2403.1, 2580.1, 2757.1]
}

# Tworzenie DataFrame
df = pd.DataFrame(data)

# Wyświetlanie tabeli
st.subheader("Podsumowanie Poziomów Cenowych")
st.table(df)

# Interaktywna sekcja do wyboru ćwiartki
st.subheader("Wybierz ćwiartkę, aby zobaczyć szczegóły")
quarter = st.selectbox("Wybierz ćwiartkę:", df["Ćwiartka"])

# Wyświetlanie szczegółów dla wybranej ćwiartki
selected_row = df[df["Ćwiartka"] == quarter]
if not selected_row.empty:
    st.write(f"**Szczegóły dla ćwiartki {quarter}:**")
    st.write(f"**Zakres:** {selected_row['Start → Koniec'].values[0]}")
    st.write(f"**23,6%:** {selected_row['23,6%'].values[0]}")
    st.write(f"**38,2%:** {selected_row['38,2%'].values[0]}")
    st.write(f"**61,8% (złota):** {selected_row['61,8% (złota)'].values[0]}")
    st.write(f"**78,6%:** {selected_row['78,6%'].values[0]}")