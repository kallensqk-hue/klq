import streamlit as st

st.title("CORAÇÃO DO KAUÃ KALLENSQ")

st.write("SEJA BEM-VINDA AO CORAÇÃO DO KLQ!")
st.write("Hoje faremos uma entrevista muito especial!!!")

nome = st.text_input("Qual é o seu nome?")

if st.button("Entrar"):
    if nome.strip().lower() == "yasmim":
        st.success("SEJA MUITO BEM-VINDA, MEU AMOR! ❤️")

        st.write("Saiba que eu te amo muito e que tudo que eu mais quero nessa vida é te fazer feliz para sempre. Fiz isso aqui porque é o pouco que estou aprendendo, mas quero deixar meu grande agradecimento a você por tudo que fez por mim nesses anos em que estamos juntos. Se não fosse você, talvez eu não seria quem sou hoje e não estaria quebrando a cabeça pra fazer coisas que a um tempo atrás eu julgaria simples.Sei que não e muita coisa e nem muito bonito, mas eu fiz isso de todo o coração. ")

        st.image("1557214e-cc53-4b34-a398-89ea4648eeeb.jpg")
        st.image("c39e928e-6660-41ea-aeda-dfe7a780005f.jpg")

    else:
        st.error("SAIA DAQUI!!!! 😂")
        st.image("foto_else.jpg", caption="Olha quem você não é! ❤️")
