import streamlit as st

st.set_page_config(page_title="Consultoria Jurídica", page_icon="⚖️")
st.title("Atendimento Virtual - Advocacia")

st.session_state.messages = []

if not st.session_state.prefs_defined:
    st.markdown(
        """
        Bem-vindo ao atendimento automatizado da nossa consultoria jurídica.
        Nosso horário de atendimento é de segunda à sexta, das 09:00 às 17:00.
        Por favor, informe seu nome e descreva sua dúvida jurídica.
        *Este atendimento é fictício e tem como objetivo demonstrar uma estrutura de chatbot utilizando Streamlit.*
        *Caso esteja fora do horário, você pode deixar sua mensagem que será respondida assim que possível.*
        *Você pode falar diretamente com um advogado pelo botão abaixo.*
        """
    )

faq = {
    "Como abrir um processo trabalhista?": "Você deve reunir provas, procurar um advogado especializado e registrar a reclamação na Justiça do Trabalho.",
    "Quais são os direitos em caso de demissão sem justa causa?": "Você tem direito ao aviso prévio, saldo de salário, férias proporcionais, 13º salário e saque do FGTS com multa de 40%.",
    "Como funciona a guarda compartilhada?": "A guarda compartilhada permite que ambos os pais participem das decisões sobre a vida dos filhos, mesmo que não vivam juntos.",
    "O que é inventário e como fazer?": "Inventário é o processo legal de partilha de bens após o falecimento de alguém. Pode ser feito judicialmente ou extrajudicialmente com auxílio de um advogado."
}

for msg in st.session_state.messages:
    st.markdown(f"**{msg['role']}**: {msg['content']}")

pergunta = st.chat_input("Digite sua dúvida jurídica")

for item in faq.keys():
    if st.button(item):
        pergunta = item

if pergunta:
    resposta = faq.get(pergunta, "Desculpe, não encontrei uma resposta para isso.")
    st.session_state.messages.append({"role": "Usuário", "content": pergunta})
    st.session_state.messages.append({"role": "Assistente", "content": resposta})
    st.markdown(f"**Assistente**: {resposta}")

    if resposta == "Desculpe, não encontrei uma resposta para isso.":
        st.markdown(
            """
            Caso prefira, você pode entrar em contato diretamente conosco pelo WhatsApp:
            [Falar com um advogado](https://wa.me/5561999999999)
            """
        )
