import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Dashboard Commercial & Recouvrement", layout="wide")

st.title("📊 Dashboard Commercial & Suivi des Impayés")
st.markdown("Pilotage du chiffre d'affaires, conversion des devis et relance client.")

# Chargement des données
df = pd.read_csv("data.csv")
devis = df[df["Type"] == "Devis"]
factures = df[df["Type"] == "Facture"]

# KPIs principaux
ca_total = factures["Montant_HT"].sum()
ca_encaisse = factures[factures["Statut"] == "Payée"]["Montant_HT"].sum()
impayes = factures[factures["Statut"] == "Impayée"]["Montant_HT"].sum()
taux_conv = (len(devis[devis["Statut"] == "Accepté"]) / len(devis)) * 100

col1, col2, col3, col4 = st.columns(4)
col1.metric("💰 CA Facturé (HT)", f"{ca_total:,.0f} TND")
col2.metric("✅ CA Encaissé", f"{ca_encaisse:,.0f} TND")
col3.metric("⚠️ Total Impayés", f"{impayes:,.0f} TND")
col4.metric("📈 Taux Conversion Devis", f"{taux_conv:.1f} %")

st.divider()

# Graphiques
c1, c2 = st.columns(2)

with c1:
    st.subheader("Statut des Factures")
    fig_fac = px.pie(factures, names="Statut", values="Montant_HT", hole=0.4,
                     color="Statut", color_discrete_map={"Payée": "#2ecc71", "Impayée": "#e74c3c"})
    st.plotly_chart(fig_fac, use_container_width=True)

with c2:
    st.subheader("Statut des Devis")
    fig_dev = px.bar(devis, x="Client", y="Montant_HT", color="Statut", barmode="group")
    st.plotly_chart(fig_dev, use_container_width=True)

# Tableau des retards (Aging Report)
st.subheader("🚨 Clients en Retard de Paiement (À relancer)")
retards = factures[factures["Statut"] == "Impayée"].sort_values(by="Jours_Retard", ascending=False)
st.dataframe(retards[["ID_Document", "Client", "Date_Emission", "Montant_HT", "Jours_Retard"]], use_container_width=True)
