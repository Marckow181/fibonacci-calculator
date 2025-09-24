import streamlit as st
import pandas as pd

# Tytuł aplikacji
st.title("Kalkulator Poziomów Cenowych Fibonacciego")

# Opis
st.markdown("""
Aplikacja wyświetla poziomy cenowe na podstawie podanych ćwiartek (0–25%, 25–50%, 50–75%, 75–100%) 
z uwzględnieniem poziomów Fibonacciego: 23,6%, 38,2%, 61,8% (złota proporcja) oraz 78,6%.
""")

# Dane w formie słownika (oryginalna tabela)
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

# Interaktywna sekcja do wyboru ćwiartki i wprowadzania nowych danych
st.subheader("Edytuj lub oblicz nowe poziomy dla wybranej ćwiartki")
quarter = st.selectbox("Wybierz ćwiartkę:", df["Ćwiartka"])

# Pobranie danych dla wybranej ćwiartki
selected_row = df[df["Ćwiartka"] == quarter].iloc[0]
start_end = selected_row["Start → Koniec"].split(" → ")
default_start = float(start_end[0])
default_end = float(start_end[1])

# Wprowadzanie nowych danych
new_start = st.number_input("Nowa cena startowa", value=default_start, step=0.1)
new_end = st.number_input("Nowa cena końcowa", value=default_end, step=0.1)

# Obliczenia nowych poziomów Fibonacciego
if st.button("Oblicz nowe poziomy"):
    range_price = new_end - new_start
    new_levels = {
        "23,6%": new_start + range_price * 0.236,
        "38,2%": new_start + range_price * 0.382,
        "61,8% (złota)": new_start + range_price * 0.618,
        "78,6%": new_start + range_price * 0.786
    }
    st.subheader("Nowe obliczone poziomy cenowe")
    for level, value in new_levels.items():
        st.write(f"{level}: {value:.1f}")

# Wyświetlanie szczegółów dla wybranej ćwiartki (oryginalnych danych)
st.subheader("Szczegóły dla wybranej ćwiartki")
st.write(f"**Zakres:** {selected_row['Start → Koniec']}")
st.write(f"**23,6%:** {selected_row['23,6%']}")
st.write(f"**38,2%:** {selected_row['38,2%']}")
st.write(f"**61,8% (złota):** {selected_row['61,8% (złota)']}")
st.write(f"**78,6%:** {selected_row['78,6%']}")