import streamlit as st
import pandas as pd
import joblib

# Configuration
st.set_page_config(page_title="TARDIS", layout="centered")

st.title("TARDIS - Prédiction des retards de train")


# Load data & model
df = pd.read_csv("cleaned_dataset.csv")
model = joblib.load("model.joblib")

df.columns = (
    df.columns.str.strip()
    .str.lower()
    .str.replace(" ", "_")
    .str.replace("é", "e")
    .str.replace("à", "a")
    .str.replace("'", "_")
)

target = "retard_moyen_des_trains_en_retard_au_depart"

# Sidebar filter
st.sidebar.header("Filters")

services = sorted(df["service"].dropna().astype(str).str.strip().unique()) # Trie, Sup NaN, Conv en str, Sup espaces, unique

selected_service = st.sidebar.selectbox("Select Service", services)

filtered_df = df[df["service"] == selected_service]

# Summary metrics
st.header("Statistiques récapitulatives")

col1, col2, col3 = st.columns(3) # Crée une rangée de métrique

col1.metric("Retard moyen (min)", f"{filtered_df[target].mean():.2f}") # Afficher une moyenne arrondie à 2 décimales

col2.metric("Observations totales", len(filtered_df)) # Afficher le nb de lignes

punctuality = (filtered_df[target] == 0).mean() * 100 # if retard de train == 0 alors train à l'heure

col3.metric("Taux de ponctualité (%)", f"{punctuality:.1f}")

# Delay distribution
st.header("Distribution des retards")

counts, bin_edges = pd.cut(filtered_df[target], bins=20, retbins=True) # Afficher les retards en 20 intervalles 

hist = counts.value_counts().sort_index() # Comte nb de valeurs dans chaque intervalle
bin_centers = [(bin_edges[i] + bin_edges[i + 1]) / 2 for i in range(len(bin_edges) - 1)] # Calcul de chaque intervalle

chart_df = pd.DataFrame({"Retard (min)": bin_centers, "Compte": hist.values})

st.line_chart(chart_df.set_index("Retard (min)"))
                                                                
# Prediction section
st.markdown("---")
st.header("Prévoir le retard moyen")

col1, col2 = st.columns(2)

with col1:
    service = st.selectbox("Service", services)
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
    gare_depart = st.selectbox("Gare de départ", gare_depart)

    gare_arrivee = (
        df["gare_d_arrivee"]
        .dropna()
        .astype(str)
        .str.strip()
        .str.upper()
        .str.replace(r"\bSAINT\b", "ST", regex=True)
    )                                                              

    gare_arrivee = gare_arrivee[gare_arrivee != "0"] # Sup 0
    gare_arrivee = sorted(gare_arrivee.unique())
    gare_arrivee = st.selectbox("Gare d'arrivée", gare_arrivee)

with col2:
    duree = st.number_input("Durée moyenne du voyage", min_value=0.0)
    circulations = st.number_input("Trains prévus", min_value=0)
    annules = st.number_input("Trains annulés", min_value=0)
    retard_depart = st.number_input("Trains retardés au départ", min_value=0)

if st.button("Prédire le retard"):
    input_df = pd.DataFrame(
        {
            "service": [service],
            "gare_de_depart": [gare_depart],
            "gare_d_arrivee": [gare_arrivee],
            "duree_moyenne_du_trajet": [duree],
            "nombre_de_circulations_prevues": [circulations],
            "nombre_de_trains_annules": [annules],
            "nombre_de_trains_en_retard_au_depart": [retard_depart],
        }
    )

    prediction = model.predict(input_df)[0] # Prédiction avec le model
    st.success(f"Retard moyen prévu: {prediction:.2f} minutes")


#### Base du code final 

# import streamlit as st
# import pandas as pd
# import joblib
# import numpy as np
# import matplotlib.pyplot as plt
# import seaborn as sns


# st.title("Affichage de données et graphiques")
# st.header("Paramètres")
# data = pd.read_csv("cleaned_dataset.csv")

# ### Navigation & Saison

# st.sidebar.info("Informations Complémentaires")

# select_service = st.sidebar.selectbox(
#     "Sélectionner un service", data["Service"].dropna().unique()
# )

# select_season = st.sidebar.selectbox(
#     "Sélectionner une saison", data["season"].replace("Unknown", "").dropna().unique()
#     ) # SUPPRIMER SECTION VIDE

# ### Gare Départ & Arrivée

# data.columns = (data.columns.str.strip()
#               .str.lower()
#               .str.replace(" ", "_")
#               .str.replace("é", "e")
#               .str.replace("à", "a")
#               .str.replace("'", "_"))

# data["gare_de_depart"] = (
#     data["gare_de_depart"]
#     .astype(str)
#     .str.strip()
#     .str.upper()
#     .str.replace("SAINT", "ST", regex=False))

# data = data.loc[data["gare_de_depart"] != "0"]
# depart = sorted(data["gare_de_depart"].dropna().unique())
# st.selectbox("Gare de départ:", depart)

# data["gare_d_arrivee"] = (
#     data["gare_d_arrivee"]
#     .astype(str)
#     .str.strip()
#     .str.upper()
#     .str.replace("SAINT", "ST", regex=False)
# )

# data = data.loc[data["gare_d_arrivee"] != "0"]
# arrivee = sorted(data["gare_d_arrivee"].dropna().unique())
# st.selectbox("Gare d'arrivée:", arrivee)

# ### Durée & Nombres

# date = st.text_input("Durée Moyenne Trajet:","")
# date = st.text_input("Nombre Circulations prévues:","")
# date = st.text_input("Nombre Trains annulés:","")

# ### Bouton & Tableau des données

# st.button("Click")

# st.header("Tableau des données")
# st.write(data)

# ### Graphique des données

# st.header("Durée moyenne/Circulation prévues")
# cat = pd.DataFrame(
#     np.random.randn(13, 3),
#     columns=["service", "month", "year"]),
# st.line_chart(data.set_index("duree_moyenne_du_trajet")["nombre_de_circulations_prevues"])

# ###

