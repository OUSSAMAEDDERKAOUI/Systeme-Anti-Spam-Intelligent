import streamlit as st
import joblib

st.title("BMSecurity - Détecteur de SPAM")

# Charger le modèle sauvegardé
model = joblib.load('./models/spam_classifier_pipeline.joblib')

# Zone de texte pour l'utilisateur
email_text = st.text_area("Colle un email à analyser :", height=200)

# Bouton pour prédire
if st.button("Analyser"):
    if email_text.strip() == "":
        st.warning("Veuillez entrer un texte.")
    else:
        prediction = model.predict([email_text])[0]
        st.success("Résultat : " + ("SPAM 🚫" if prediction == 1 else "HAM ✅"))
