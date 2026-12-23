import streamlit as st

st.title("❤️ Coração do KLQ")

st.write("SEJA BEM-VINDA AO CORAÇÃO DO KLQ!")
st.write("Hoje faremos uma entrevista muito especial!!!")

nome = st.text_input("Qual é o seu nome?")

if st.button("Entrar"):
    if nome.strip().lower() == "yasmim":
        st.success("SEJA MUITO BEM-VINDA, MEU AMOR! ❤️")
        st.write("Saiba que eu te amo muito e que tudo que eu mais quero nessa vida é te fazer feliz. Fiz isso aqui porque é o pouco que estou aprendendo, mas quero deixar meu grande agradecimento a você por tudo que fez por mim nesses anos em que estamos juntos.")
    else:
        st.error("SAIA DAQUI!!!! 😂")
