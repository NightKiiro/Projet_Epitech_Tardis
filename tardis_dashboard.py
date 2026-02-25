import streamlit as st
import pandas as pd
import numpy as np
import joblib
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("cleaned_dataset.csv")

df.columns = (
    df.columns.str.strip()
    .str.lower()
    .str.replace(" ", "_")
    .str.replace("é", "e")
    .str.replace("à", "a")
    .str.replace("'", "_")
)

model = joblib.load("model.joblib")

st.title("TARDIS - SNCF Prédiction de retard")

target = "retard_moyen_des_trains_en_retard_au_depart"


avg_delay = df[target].mean()
total_routes = len(df)
total_trains = df["nombre_de_circulations_prevues"].sum()

st.metric("Délai moyen (min)", f"{avg_delay:.2f}")
st.metric("Observation totale", total_routes)
st.metric("Nombre total de trains prévus",  int(total_trains))


st.header("Distribution des retards")

plt.figure(figsize=(8,5))

fig, ax = plt.subplots()
sns.histplot(df[target],kde=True)
plt.xlabel("Délai moyen (min)")
plt.ylabel("Compte")
plt.xlim(0, 60)

st.pyplot(fig)

services = (
    df["service"]
    .dropna()
    .astype(str)
    .str.strip()
)

services = services[services != "0"]
services = sorted(services.unique())

gare_depart = (
    df["gare_de_depart"]
    .dropna()
    .astype(str)
    .str.strip()
    .str.upper()
    .str.replace(r"\bSAINT\b", "ST", regex=True)
)

gare_depart = gare_depart[gare_depart != "0"]
gare_depart = sorted(gare_depart.unique())

gare_arrivee = (
    df["gare_d_arrivee"]
    .dropna()
    .astype(str)
    .str.strip()
    .str.upper()
    .str.replace(r"\bSAINT\b", "ST", regex=True)
)

gare_arrivee = gare_arrivee[gare_arrivee != "0"]
gare_arrivee = sorted(gare_arrivee.unique())

st.header("Prédire le délai moyen")
service = st.selectbox("Service", services)
gare_depart = st.selectbox("Gare de départ", gare_depart)
gare_arrivee = st.selectbox("Gare d'arrivée", gare_arrivee)

duree = st.number_input("Durée moyenne du trajet", min_value=0)
circulations = st.number_input("Trains prévus", min_value=0)
annules = st.number_input("Trains annulés", min_value=0)
retard_depart = st.number_input("Trains en retard au départ", min_value=0)

if st.button("Prédire"):
    input_df = pd.DataFrame(
        {
            "service": [service],
            "gare_de_depart": [gare_depart],
            "gare_d_arrivee": [gare_arrivee],
            "duree_moyenne_du_trajet": [duree],
            "nombre_de_circulations_prevues" : [circulations],
            "nombre_de_trains_annules": [annules],
            "nombre_de_trains_en_retard_au_depart": [retard_depart],
        }
    )
    prediction = model.predict(input_df)[0]

    st.success(f"Délai moyen prévu: {prediction:.2f} minutes")