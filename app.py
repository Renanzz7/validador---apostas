import streamlit as st

# Configuração da página para carregar melhor no celular
st.set_page_config(page_title="Validador", layout="centered")

st.title("📊 Conferência de Jogo")

# Campos personalizados para futebol e apostas
finalizacoes = st.number_input("Total de Finalizações:", min_value=0, value=0, step=1)
escanteios = st.number_input("Escanteios:", min_value=0, value=0, step=1)
odd = st.number_input("Odd:", min_value=0.0, value=0.0, step=0.01, format="%.2f")

st.write("---")

# Botão grande para clique fácil no celular
if st.button("CONFERIR", use_container_width=True):
    # Regras: Finalizações >= 5 | Escanteios >= 3 | Odd >= 1.70
    if finalizacoes >= 5 and escanteios >= 3 and odd >= 1.70:
        st.success("✅ SIM (Entrar na aposta)")
    else:
        st.error("❌ NÃO (Fora dos critérios)")
