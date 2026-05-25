import streamlit as st
import datetime

# Configuração da página para parecer um app mobile quando aberta no celular
st.set_page_config(
    page_title="CalisProg - Periodizador",
    page_icon="💪",
    layout="centered"
)

# --- BANCO DE DADOS SIMULADO (Session State) ---
if "initialized" not in st.session_state:
    st.session_state.initialized = True
    # Estado atual de evolução do usuário em cada categoria
    st.session_state.user_progress = {
        "Empurrar": {"level": 1, "name": "Flexão de Joelhos", "series": 3, "reps": 8, "history_streak": 0},
        "Puxar": {"level": 1, "name": "Remada Australiana", "series": 3, "reps": 8, "history_streak": 0},
        "Pernas": {"level": 1, "name": "Agachamento Livre", "series": 3, "reps": 10, "history_streak": 0}
    }

# --- ESTRUTURA DE PROGRESSÃO (A Lógica do App) ---
PROGRESSION_TREE = {
    "Empurrar": {
        1: {"name": "Flexão de Joelhos", "series": 3, "reps": 8},
        2: {"name": "Flexão Tradicional", "series": 3, "reps": 10},
        3: {"name": "Flexão Diamante", "series": 3, "reps": 12},
        4: {"name": "Flexão Declinada", "series": 4, "reps": 10}
    },
    "Puxar": {
        1: {"name": "Remada Australiana", "series": 3, "reps": 8},
        2: {"name": "Barra Fixa com Elástico", "series": 3, "reps": 6},
        3: {"name": "Barra Fixa (Pull-up)", "series": 4, "reps": 6},
        4: {"name": "Barra Fixa Pronada (L-Sit)", "series": 4, "reps": 8}
    },
    "Pernas": {
        1: {"name": "Agachamento Livre", "series": 3, "reps": 10},
        2: {"name": "Agachamento Búlgaro", "series": 3, "reps": 8},
        3: {"name": "Passada Caminhando", "series": 4, "reps": 12},
        4: {"name": "Pistol Squat (Unilateral)", "series": 3, "reps": 6}
    }
}

# --- INTERFACE DO USUÁRIO (UI MOBILE) ---
st.title("💪 CalisProg")
st.caption("Periodização Inteligente de Calistenia")
st.write(f"📅 **Data de hoje:** {datetime.date.today().strftime('%d/%m/%Y')}")

st.markdown("---")

st.subheader("🏋️ Seu Treino do Dia")
st.info("Complete a meta de repetições por **2 treinos seguidos** para evoluir o exercício!")

# Renderiza os exercícios atuais baseados na evolução do usuário
all_completed = True
updates_to_make = {}

for category, current_status in st.session_state.user_progress.items():
    with st.expander(f"🔹 {category}: {current_status['name']}", expanded=True):
        st.write(f"🎯 **Meta Atual:** {current_status['series']} séries de {current_status['reps']} repetições")
        st.write(f"🔥 Sequência de Sucesso: `{current_status['history_streak']}/2` treinos")
        
        # Feedback do usuário para o treino atual
        feedback = st.radio(
            "Você conseguiu completar todas as séries e repetições?",
            ["Ainda não treinei", "Sim, completei tudo perfeitamente!", "Não, falhei em algumas séries"],
            key=f"radio_{category}"
        )
        
        updates_to_make[category] = feedback

st.markdown("---")

# Botão para finalizar o treino e rodar o algoritmo de sobrecarga linear
if st.button("✅ CONCLUIR TREINO", use_container_width=True, type="primary"):
    success_messages = []
    level_up_messages = []
    
    for category, feedback in updates_to_make.items():
        status = st.session_state.user_progress[category]
        
        if feedback == "Sim, completei tudo perfeitamente!":
            status["history_streak"] += 1
            
            # Se bateu a meta 2 vezes seguidas -> LEVEL UP
            if status["history_streak"] >= 2:
                next_level = status["level"] + 1
                if next_level in PROGRESSION_TREE[category]:
                    next_exercise = PROGRESSION_TREE[category][next_level]
                    status["level"] = next_level
                    status["name"] = next_exercise["name"]
                    status["series"] = next_exercise["series"]
                    status["reps"] = next_exercise["reps"]
                    status["history_streak"] = 0
                    level_up_messages.append(f"🚀 **UPGRADE EM {category.upper()}!** Você evoluiu para: *{next_exercise['name']}*!")
                else:
                    status["history_streak"] = 2 # Mantém no máximo se chegou ao fim da árvore
                    success_messages.append(f"🏆 {category}: Você está no nível máximo atual!")
            else:
                success_messages.append(f"✅ {category}: Progresso salvo! Só mais 1 treino perfeito para evoluir.")
                
        elif feedback == "Não, falhei em algumas séries":
            status["history_streak"] = 0 # Quebra a sequência de sobrecarga linear
            success_messages.append(f"⚠️ {category}: Sequência resetada. Continue tentando a mesma meta no próximo treino!")

    # Exibe os resultados na tela de forma limpa
    if level_up_messages:
        for msg in level_up_messages:
            st.balloons()
            st.success(msg)
    
    if success_messages:
        st.write("### 📝 Resumo do Treino:")
        for msg in success_messages:
            st.write(msg)
            
    st.toast("Treino registrado com sucesso!")