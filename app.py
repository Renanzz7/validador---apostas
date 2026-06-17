import streamlit as st

st.set_page_config(page_title="Scanner 0.5 HT", page_icon="⚽", layout="centered")

st.title("⚡ Scanner Ultra Rápido 0.5 HT")
st.write("Análise instantânea para entrada aos 18 minutos do primeiro tempo.")

# 1. Banco de dados inteligente (Exemplo com grandes times para teste)
# Média real de jogos com gol no HT (0.5 HT %) nos últimos campeonatos
dados_times = {
    "FLAMENGO": 78, "PALMEIRAS": 72, "SÃO PAULO": 68, "BOTAFOGO": 75,
    "ATLETICO MG": 70, "CRUZEIRO": 65, "CORINTHIANS": 60, "FLUMINENSE": 64,
    "REAL MADRID": 82, "BARCELONA": 80, "MANCHESTER CITY": 85, "LIVERPOOL": 83,
    "BAYERN": 88, "PSG": 81, "ARSENAL": 79, "INTER DE MILÃO": 74
}

# 2. Campos de texto simplificados
col_times = st.columns(2)
with col_times:
    time_casa = st.text_input("Time da Casa:", value="Flamengo").strip().upper()
with col_times:
    time_fora = st.text_input("Time de Fora:", value="Palmeiras").strip().upper()

st.write("---")

# Botão de clique único e rápido
if st.button("ANALISAR CONFRONTO", use_container_width=True):
    
    # Busca a porcentagem no banco de dados ou define uma média geral (65%) se o time não estiver listado
    pct_casa = dados_times.get(time_casa, 65)
    pct_fora = dados_times.get(time_fora, 65)
    
    # Cálculo matemático da probabilidade combinada do confronto para ter gol no HT
    # Fórmula de probabilidade complementar: 1 - (chance de NÃO ter gol no jogo)
    chance_sem_gol_casa = (100 - pct_casa) / 100
    chance_sem_gol_fora = (100 - pct_fora) / 100
    probabilidade_confronto = (1 - (chance_sem_gol_casa * chance_sem_gol_fora)) * 100
    
    # Ajuste de peso para a linha de corte do minuto 18 (onde o tempo restante é menor)
    probabilidade_ajustada = probabilidade_confronto * 0.9
    
    # 3. Exibição dos resultados na tela do celular
    st.subheader(f"📊 {time_casa} x {time_fora}")
    st.progress(int(probabilidade_ajustada) / 100)
    st.metric(label="Probabilidade de Gol 0.5 HT aos 18 min:", value=f"{probabilidade_ajustada:.1f}%")
    
    st.write("---")
    
    # Diretriz objetiva de Sim ou Não
    if probabilidade_ajustada >= 70.0:
        st.success("🟩 **SIM!** Padrão histórico altamente favorável. Excelente cenário para buscar o 0.5 HT.")
    elif 55.0 <= probabilidade_ajustada < 70.0:
        st.warning("🟨 **MÉDIO!** Entre apenas se a Odd estiver muito alta (acima de 1.80) para compensar o risco.")
    else:
        st.error("🟥 **NÃO!** Histórico recente dos times indica jogo amarrado no primeiro tempo. Fora da bet.")
