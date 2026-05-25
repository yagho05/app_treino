import streamlit as st

# Configuração da página com visual focado em dispositivos móveis
st.set_page_config(
    page_title="CalisProg - MVP",
    page_icon="💪",
    layout="centered"
)

# --- ÁRVORE DE PROGRESSÃO DE SOBRECARGA LINEAR ---
# Mapeia os exercícios, séries e repetições para cada nível (Iniciante, Intermediário, Avançado)
PROGRESSION_TREE = {
    "Empurrar": {
        1: {"name": "Flexão de Joelhos", "series": 3, "reps": 8},
        2: {"name": "Flexão Tradicional", "series": 3, "reps": 10},
        3: {"name": "Flexão Diamante", "series": 3, "reps": 12},
        4: {"name": "Flexão Declinada (Pés no banco)", "series": 4, "reps": 10},
        5: {"name": "Pseudo Planche Push-up", "series": 4, "reps": 8}
    },
    "Puxar": {
        1: {"name": "Remada Australiana (Barra Baixa)", "series": 3, "reps": 8},
        2: {"name": "Barra Fixa com Elástico (Band)", "series": 3, "reps": 6},
        3: {"name": "Barra Fixa Tradicional (Pull-up)", "series": 4, "reps": 6},
        4: {"name": "Barra Fixa Supinada com Isometria", "series": 4, "reps": 8},
        5: {"name": "Barra Fixa L-Sit", "series": 4, "reps": 6}
    },
    "Pernas": {
        1: {"name": "Agachamento Livre", "series": 3, "reps": 10},
        2: {"name": "Agachamento Búlgaro", "series": 3, "reps": 8},
        3: {"name": "Passada Caminhando (Afundo)", "series": 4, "reps": 12},
        4: {"name": "Nordic Curl Drop (Posterior)", "series": 3, "reps": 6},
        5: {"name": "Pistol Squat (Unilateral)", "series": 3, "reps": 6}
    }
}

# --- GERENCIAMENTO DE ESTADO (Session State - Nosso Banco de Dados Temporário) ---
if "user_profile" not in st.session_state:
    st.session_state.user_profile = None

if "current_workout" not in st.session_state:
    st.session_state.current_workout = {}

# --- TELA 1: CADASTRO / CONFIGURAÇÃO INICIAL (ONBOARDING) ---
if st.session_state.user_profile is None:
    st.title("💪 Bem-vindo ao CalisProg")
    st.subheader("Configure seu perfil de treino ao ar livre")
    
    sexo = st.selectbox("Sexo:", ["Masculino", "Feminino"])
    idade = st.number_input("Idade:", min_value=12, max_value=90, value=25)
    peso = st.number_input("Peso (kg):", min_value=30.0, max_value=200.0, value=75.0, step=0.1)
    
    frequencia = st.slider("Quantas vezes por semana pretende treinar?", 3, 6, 4)
    
    condicionamento = st.select_slider(
        "Qual seu condicionamento físico atual na calistenia?",
        options=["Iniciante", "Intermediário", "Avançado"]
    )
    
    if st.button("GERAR MEU CRONOGRAMA DE TREINOS", use_container_width=True, type="primary"):
        # Define o nível numérico inicial baseado no perfil escolhido
        start_level = {"Iniciante": 1, "Intermediário": 3, "Avançado": 4}[condicionamento]
        
        st.session_state.user_profile = {
            "sexo": sexo, "idade": idade, "peso": peso, 
            "frequencia": frequencia, "nivel_original": condicionamento
        }
        
        # Monta a estrutura de treino atualizada com base na árvore de progressão
        st.session_state.current_workout = {
            "Empurrar": {"level": start_level, **PROGRESSION_TREE["Empurrar"][start_level], "streak": 0},
            "Puxar": {"level": start_level, **PROGRESSION_TREE["Puxar"][start_level], "streak": 0},
            "Pernas": {"level": start_level, **PROGRESSION_TREE["Pernas"][start_level], "streak": 0}
        }
        st.rerun()

# --- TELA 2: DASHBOARD E EXECUÇÃO DO TREINO ---
else:
    profile = st.session_state.user_profile
    st.title("🏃‍♂️ CalisProg Tracker")
    
    # Resumo do perfil na parte superior (rebatendo sexo/idade/peso para controle visual)
    st.text(f"Perfil: {profile['sexo']}, {profile['idade']} anos, {profile['peso']}kg | Rotina: {profile['frequencia']}x na semana")
    
    st.markdown("---")
    st.subheader("🏋️ Seu Treino do Dia")
    st.caption("Marque a caixa de seleção APENAS se você completou todas as séries e repetições estipuladas.")

    # Dicionário temporário para guardar as respostas do usuário neste treino
    feedbacks = {}

    # Renderização dinâmica dos Cards de Exercício
    for category, exercise_data in st.session_state.current_workout.items():
        with st.container(border=True):
            st.markdown(f"### **{exercise_data['name']}**")
            st.markdown(f"**Foco:** {category} | **Nível:** {exercise_data['level']}")
            
            # Mostra a meta exata de treino calculada pela periodização linear
            st.info(f"🎯 **Meta:** {exercise_data['series']} séries de {exercise_data['reps']} repetições")
            
            # Barra de progresso visual do Streak (0/2, 1/2 ou 2/2)
            progress_value = exercise_data['streak'] / 2.0
            st.progress(progress_value, text=f"Sequência de treinos perfeitos: {exercise_data['streak']}/2")
            
            # Input de validação do usuário
            feedbacks[category] = st.checkbox("Bati a meta com boa execução!", key=f"check_{category}")

    st.markdown("---")

    # --- ALGORITMO DE SOBRECARGA LINEAR ---
    if st.button("✅ FINALIZAR SESSÃO DE TREINO", use_container_width=True, type="primary"):
        level_up_alerts = []
        regular_alerts = []
        
        for category, achieved in feedbacks.items():
            current_exercise = st.session_state.current_workout[category]
            
            if achieved:
                current_exercise["streak"] += 1
                
                # Se completou 2 treinos perfeitos seguidos -> Dispara o Level Up
                if current_exercise["streak"] >= 2:
                    next_level = current_exercise["level"] + 1
                    
                    if next_level in PROGRESSION_TREE[category]:
                        # Evolui o usuário para o próximo nível da árvore
                        next_exercise = PROGRESSION_TREE[category][next_level]
                        st.session_state.current_workout[category] = {
                            "level": next_level,
                            "name": next_exercise["name"],
                            "series": next_exercise["series"],
                            "reps": next_exercise["reps"],
                            "streak": 0 # Reseta o contador para o novo patamar
                        }
                        level_up_alerts.append(f"🚀 **UPGRADE EM {category.upper()}!** Você subiu para: *{next_exercise['name']}*")
                    else:
                        # Se chegou ao topo do app
                        current_exercise["streak"] = 2
                        regular_alerts.append(f"🏆 {category}: Você já atingiu o nível máximo disponível!")
                else:
                    regular_alerts.append(f"✅ {category}: Progresso registrado! Mais 1 treino perfeito e você evolui.")
            else:
                # SE FALHOU: Aplica a punição da sobrecarga linear, resetando a sequência para zero
                if current_exercise["streak"] > 0:
                    regular_alerts.append(f"⚠️ {category}: Você quebrou a sequência. O contador voltou para 0/2.")
                else:
                    regular_alerts.append(f"💪 {category}: Mantendo a mesma meta para o próximo treino. Persista!")
                current_exercise["streak"] = 0

        # Renderiza os feedbacks na tela após o processamento matemático
        if level_up_alerts:
            st.balloons()
            for alert in level_up_alerts:
                st.success(alert)
                
        if regular_alerts:
            for alert in regular_alerts:
                st.write(alert)
                
        st.toast("Estatísticas de treino atualizadas!")
        
    # Botão para resetar o app caso queira testar com outro perfil de condicionamento
    if st.button("🔄 Resetar Aplicativo", type="secondary"):
        st.session_state.user_profile = None
        st.session_state.current_workout = {}
        st.rerun()