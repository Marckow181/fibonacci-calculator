import streamlit as st
import pandas as pd

# Tytuł aplikacji
st.title("Kalkulator Poziomów Cenowych Fibonacciego")

# Sekcja wprowadzania danych
st.subheader("Wprowadź nowe dane")
start_price = st.number_input("Cena startowa", value=2087.0, step=0.1)
end_price = st.number_input("Cena końcowa", value=2264.0, step=0.1)

# Obliczenia poziomów Fibonacciego
range_price = end_price - start_price
levels = {
    "23,6%": start_price + range_price * 0.236,
    "38,2%": start_price + range_price * 0.382,
    "61,8% (złota)": start_price + range_price * 0.618,
    "78,6%": start_price + range_price * 0.786
}

# Wyświetlanie wyników
st.subheader("Obliczone poziomy cenowe")
for level, value in levels.items():
    st.write(f"{level}: {value:.1f}")

# Opcjonalna tabela z wynikami
data = {"Poziom": list(levels.keys()), "Wartość": list(levels.values())}
df = pd.DataFrame(data)
st.table(df)