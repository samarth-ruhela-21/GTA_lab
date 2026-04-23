import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from engine.power_indices import calculate_banzhaf_dp

st.title("Strategic Voting & Coalition Formation")

num_parties = st.sidebar.number_input("Number of Parties", 2, 10, 3)
quota = st.sidebar.number_input("Quota", 1, 1000, 51)

party_data = {}
for i in range(num_parties):
    name = st.sidebar.text_input(f"Party {i+1}", f"P{i+1}")
    seats = st.sidebar.number_input(f"Seats {name}", 1, 1000, 30)
    party_data[name] = seats

if st.button("Calculate Power"):
    indices = calculate_banzhaf_dp(party_data, quota)
    df = pd.DataFrame(list(indices.items()), columns=['Party', 'Power Index'])
    st.table(df)
    st.bar_chart(df.set_index('Party'))