import streamlit as st

# Configuração da página focada em dispositivos móveis
st.set_page_config(
    page_title="CalisProg Pro - v2",
    page_icon="💪",
    layout="centered"
)

# --- BANCO DE DADOS EXPANDIDO (Sem repetições e com tags de imagem) ---
PROGRESSION_DATABASE = {
    "Empurrar 1 (Foco: Peitoral Base)": {
        1: {"name": "Flexão de Joelhos", "series": 3, "reps": 10, "img": "knee push-up form"},
        2: {"name": "Flexão Tradicional", "series": 3, "reps": 12, "img": "standard push-up form"},
        3: {"name": "Flexão Declinada (Pés no banco)", "series": 4, "reps": 10, "img": "decline push-up form"},
        4: {"name": "Flexão Archer (Arqueiro)", "series": 4, "reps": 8, "img": "archer push-up"}
    },
    "Empurrar 2 (Foco: Tríceps/Alavanca)": {
        1: {"name": "Tríceps no Banco da Praça", "series": 3, "reps": 10, "img": "bench dips form"},
        2: {"name": "Flexão Diamante", "series": 3, "reps": 10, "img": "diamond push-up"},
        3: {"name": "Flexão Esfinge (Sphinx)", "series": 3, "reps": 8, "img": "sphinx push-up"},
        4: {"name": "Extensão de Tríceps Corpo Inteiro", "series": 4, "reps": 8, "img": "bodyweight triceps extension"}
    },
    "Empurrar 3 (Foco: Ombros)": {
        1: {"name": "Flexão Inclinada (Mãos na barra alta)", "series": 3, "reps": 12, "img": "incline push-up"},
        2: {"name": "Flexão Pike (Quadril Elevado)", "series": 3, "reps": 8, "img": "pike push-up form"},
        3: {"name": "Flexão Pike Elevada (Pés no banco)", "series": 4, "reps": 8, "img": "elevated pike push-up"},
        4: {"name": "Pseudo Planche Push-up", "series": 4, "reps": 6, "img": "pseudo planche pushup"}
    },
    "Empurrar 4 (Foco: Infra/Paralelas)": {
        1: {"name": "Isometria Apoio na Paralela", "series": 3, "reps": 20, "img": "parallel bar dip hold"}, # segundos
        2: {"name": "Fundos na Barra Transversal (Straight Bar Dip)", "series": 3, "reps": 8, "img": "straight bar dip"},
        3: {"name": "Fundos nas Paralelas Tradicional (Dips)", "series": 4, "reps": 8, "img": "chest dips parallel bars"},
        4: {"name": "Paralela com Carga Corporal Inclinada", "series": 4, "reps": 10, "img": "weighted dip calisthenics"}
    },
    "Puxar 1 (Foco: Dorsal Base)": {
        1: {"name": "Remada Australiana (Barra Alta)", "series": 3, "reps": 10, "img": "inverted row form"},
        2: {"name": "Remada Australiana Horizontal (Barra Baixa)", "series": 3, "reps": 12, "img": "low bar inverted row"},
        3: {"name": "Barra Fixa Escapular (Ativação)", "series": 3, "reps": 12, "img": "scapular pull-up"},
        4: {"name": "Barra Fixa Tradicional (Pull-up)", "series": 4, "reps": 6, "img": "pull-up exercise form"}
    },
    "Puxar 2 (Foco: Bíceps/Supinada)": {
        1: {"name": "Remada Australiana Supinada", "series": 3, "reps": 10, "img": "underhand inverted row"},
        2: {"name": "Barra Fixa com Elástico (Band Assisted)", "series": 3, "reps": 8, "img": "band assisted pull up"},
        3: {"name": "Chin-up (Barra Pegada Supinada)", "series": 4, "reps": 6, "img": "chin-up exercise form"},
        4: {"name": "Barra Fixa Supinada com Isometria no topo", "series": 4, "reps": 8, "img": "chin up hold"}
    },
    "Puxar 3 (Foco: Trapézio/Dorsal Alta)": {
        1: {"name": "Remada Australiana Aberta Pronada", "series": 3, "reps": 10, "img": "wide grip inverted row"},
        2: {"name": "Barra Fixa Pegada Aberta (Wide Grip)", "series": 4, "reps": 5, "img": "wide grip pull-up"},
        3: {"name": "Barra Fixa Commando", "series": 4, "reps": 8, "img": "commando pull up"},
        4: {"name": "Barra Fixa Toca-Peito (Chest to Bar)", "series": 4, "reps": 5, "img": "chest to bar pull up"}
    },
    "Puxar 4 (Foco: Isometria/Core Integrado)": {
        1: {"name": "Isometria Suspensa na Barra (Dead Hang)", "series": 3, "reps": 30, "img": "dead hang exercise"}, # segundos
        2: {"name": "Meia Barra Fixa Exocêntrica (Descida Lenta)", "series": 3, "reps": 6, "img": "negative pull-up"},
        3: {"name": "Barra Fixa em L (L-Sit Pull-up)", "series": 3, "reps": 5, "img": "l-sit pull up"},
        4: {"name": "Muscle-up Transição", "series": 4, "reps": 4, "img": "muscle up calisthenics"}
    },
    "Inferiores 1 (Foco: Quadríceps)": {
        1: {"name": "Agachamento Livre Tradicional", "series": 3, "reps": 15, "img": "bodyweight squat form"},
        2: {"name": "Agachamento Sumô", "series": 3, "reps": 15, "img": "sumo squat bodyweight"},
        3: {"name": "Agachamento Búlgaro", "series": 3, "reps": 10, "img": "bulgarian split squat form"},
        4: {"name": "Pistol Squat Assistido (Segurando na barra)", "series": 3, "reps": 8, "img": "assisted pistol squat"}
    },
    "Inferiores 2 (Foco: Posterior/Glúteos)": {
        1: {"name": "Elevação Pélvica Solo", "series": 3, "reps": 15, "img": "glute bridge exercise"},
        2: {"name": "Passada Caminhando (Afundo)", "series": 4, "reps": 12, "img": "walking lunges form"},
        3: {"name": "Elevação Pélvica Unilateral", "series": 3, "reps": 10, "img": "single leg glute bridge"},
        4: {"name": "Nordic Curl Negativo (Descida Controlada)", "series": 3, "reps": 6, "img": "nordic hamstring curl"}
    },
    "Core (Foco: Abdominais)": {
        1: {"name": "Prancha Abdominal Estática", "series": 3, "reps": 30, "img": "plank exercise form"},
        2: {"name": "Abdominal Crunch Solo", "series": 3, "reps": 15, "img": "abdominal crunch"},
        3: {"name": "Elevação de Pernas Deitado (Leg Raise)", "series": 4, "reps": 12, "img": "lying leg raise"},
        4: {"name": "Elevação de Pernas na Barra Fixa (Toes to Bar)", "series": 4, "reps": 8, "img": "toes to bar exercise"}
    }
}

# --- CONTROLE DE SESSÃO DO STREAMLIT ---
if "user_profile" not in st.session_state:
    st.session_state.user_profile = None
if "current_workout_routine" not in st.session_state:
    st.session_state.current_workout_routine = {}
if "selected_day" not in st.session_state:
    st.session_state.selected_day = "Dia 1"

# --- TELA 1: CONFIGURAÇÃO DO ATLETA (ONBOARDING) ---
if st.session_state.user_profile is None:
    st.title("💪 CalisProg Pro - Sem Repetições")
    st.subheader("Monte seu Treino de Calistenia Inteligente")
    
    col1, col2 = st.columns(2)
    with col1:
        sexo = st.selectbox("Sexo:", ["Masculino", "Feminino"])
        peso = st.number_input("Peso (kg):", min_value=30.0, max_value=200.0, value=75.0, step=0.1)
    with col2:
        idade = st.number_input("Idade:", min_value=12, max_value=90, value=25)
        frequencia = st.slider("Frequência semanal (Dias de treino):", 3, 6, 4)
        
    condicionamento = st.select_slider(
        "Seu nível de força real hoje:",
        options=["Iniciante", "Intermediário", "Avançado"]
    )
    
    if st.button("GERAR CRONOGRAMA DE ALAVANCAS", use_container_width=True, type="primary"):
        # Ajusta o nível de início na matriz do banco de dados
        start_lvl = {"Iniciante": 1, "Intermediário": 2, "Avançado": 3}[condicionamento]
        
        if frequencia <= 4:
            division_type = "Full Body"
            routine_structure = {
                "Dia 1": {"type": "Full Body A", "label": "Corpo Todo - Variante A"},
                "Dia 2": {"type": "Descanso", "label": "Descanso Ativo"},
                "Dia 3": {"type": "Full Body B", "label": "Corpo Todo - Variante B"},
                "Dia 4": {"type": "Descanso", "label": "Descanso Ativo"},
                "Dia 5": {"type": "Full Body C", "label": "Corpo Todo - Variante C"}
            }
        else:
            division_type = "Push-Pull"
            routine_structure = {
                "Dia 1": {"type": "Push", "label": "Treino A: Empurrar Completo"},
                "Dia 2": {"type": "Pull", "label": "Treino B: Puxar Completo"},
                "Dia 3": {"type": "Descanso", "label": "Descanso Total"},
                "Dia 4": {"type": "Push", "label": "Treino A: Empurrar Completo"},
                "Dia 5": {"type": "Pull", "label": "Treino B: Puxar Completo"},
                "Dia 6": {"type": "Descanso", "label": "Descanso Total"}
            }

        workout_state = {}
        for day_name, day_info in routine_structure.items():
            if day_info["type"] == "Descanso":
                workout_state[day_name] = {"type": "Descanso", "label": day_info["label"]}
            else:
                exercises_list = []
                
                # Divisão Push: Garante 4 exercícios de empurrar totalmente distintos + Inferiores e Core
                if day_info["type"] == "Push":
                    exercises_list.append({"category": "Empurrar 1 (Foco: Peitoral Base)", "level": start_lvl, "streak": 0})
                    exercises_list.append({"category": "Empurrar 2 (Foco: Tríceps/Alavanca)", "level": start_lvl, "streak": 0})
                    exercises_list.append({"category": "Empurrar 3 (Foco: Ombros)", "level": start_lvl, "streak": 0})
                    exercises_list.append({"category": "Empurrar 4 (Foco: Infra/Paralelas)", "level": start_lvl, "streak": 0})
                
                # Divisão Pull: Garante 4 exercícios de puxar totalmente distintos + Inferiores e Core
                elif day_info["type"] == "Pull":
                    exercises_list.append({"category": "Puxar 1 (Foco: Dorsal Base)", "level": start_lvl, "streak": 0})
                    exercises_list.append({"category": "Puxar 2 (Foco: Bíceps/Supinada)", "level": start_lvl, "streak": 0})
                    exercises_list.append({"category": "Puxar 3 (Foco: Trapézio/Dorsal Alta)", "level": start_lvl, "streak": 0})
                    exercises_list.append({"category": "Puxar 4 (Foco: Isometria/Core Integrado)", "level": start_lvl, "streak": 0})
                
                # Divisão Full Body: Intercala empurrar e puxar sem repetir no mesmo dia
                else:
                    exercises_list.append({"category": "Empurrar 1 (Foco: Peitoral Base)", "level": start_lvl, "streak": 0})
                    exercises_list.append({"category": "Puxar 1 (Foco: Dorsal Base)", "level": start_lvl, "streak": 0})
                    exercises_list.append({"category": "Empurrar 2 (Foco: Tríceps/Alavanca)", "level": start_lvl, "streak": 0})
                    exercises_list.append({"category": "Puxar 2 (Foco: Bíceps/Supinada)", "level": start_lvl, "streak": 0})

                # Adiciona sempre as duas variações distintas de perna e o exercício de Core
                exercises_list.append({"category": "Inferiores 1 (Foco: Quadríceps)", "level": start_lvl, "streak": 0})
                exercises_list.append({"category": "Inferiores 2 (Foco: Posterior/Glúteos)", "level": start_lvl, "streak": 0})
                exercises_list.append({"category": "Core (Foco: Abdominais)", "level": start_lvl, "streak": 0})
                
                # Mapeia as propriedades textuais e imagens do dicionário mestre
                for exe in exercises_list:
                    db_entry = PROGRESSION_DATABASE[exe["category"]][exe["level"]]
                    exe.update({"name": db_entry["name"], "series": db_entry["series"], "reps": db_entry["reps"], "img": db_entry["img"]})
                
                workout_state[day_name] = {"type": "Ativo", "label": day_info["label"], "exercises": exercises_list}

        st.session_state.user_profile = {"frequencia": frequencia, "divisao": division_type, "cond": condicionamento}
        st.session_state.current_workout_routine = workout_state
        st.rerun()

# --- TELA 2: DASHBOARD COM ILUSTRAÇÕES DE MOVIMENTO ---
else:
    st.title("🏃‍♂️ CalisProg Pro Tracker")
    prof = st.session_state.user_profile
    st.caption(f"Estratégia Selecionada: **{prof['divisao']}**")
    
    day_keys = list(st.session_state.current_workout_routine.keys())
    st.session_state.selected_day = st.segmented_control("Rotina da Semana:", options=day_keys, default=st.session_state.selected_day)
    
    current_day_data = st.session_state.current_workout_routine[st.session_state.selected_day]
    st.subheader(current_day_data["label"])
    
    if current_day_data["type"] == "Descanso":
        st.success("🧘 Hoje é dia de descanso. Essencial para recuperar os tendões e articulações dos ombros!")
    else:
        feedbacks = []
        
        # Exibe a lista com os 7 exercícios únicos do dia escolhido
        for idx, exe in enumerate(current_day_data["exercises"]):
            with st.container(border=True):
                st.markdown(f"### **{idx+1}. {exe['name']}**")
                st.write(f"🏷️ Subgrupo: *{exe['category']}*")
                st.info(f"🎯 **Meta:** {exe['series']} séries x {exe['reps']} repetições")
                
                # --- ESPAÇO DEDICADO À ILUSTRAÇÃO VISUAL DO MOVIMENTO ---
                # A tag abaixo simula a chamada dinâmica para renderizar o diagrama/imagem do exercício correspondente
                st.markdown(f"**Ilustração de Execução:**")
                st.write(f"{exe['img']}")
                
                # Indicador visual do progresso da sobrecarga linear
                st.progress(exe["streak"] / 2.0, text=f"Treinos perfeitos em sequência: {exe['streak']}/2")
                
                # Caixa de seleção para auditoria do treino
                achieved = st.checkbox("Bati a meta com forma perfeita", key=f"exe_{st.session_state.selected_day}_{idx}")
                feedbacks.append((idx, achieved))
                
        st.markdown("---")
        
        # --- ALGORITMO DE EVOLUÇÃO ---
        if st.button("💾 ENVIAR RESULTADOS DO DIA", use_container_width=True, type="primary"):
            level_ups = []
            
            for idx, achieved in feedbacks:
                exe = current_day_data["exercises"][idx]
                
                if achieved:
                    exe["streak"] += 1
                    if exe["streak"] >= 2:
                        next_lvl = exe["level"] + 1
                        if next_lvl in PROGRESSION_DATABASE[exe["category"]]:
                            next_db = PROGRESSION_DATABASE[exe["category"]][next_lvl]
                            exe["level"] = next_lvl
                            exe["name"] = next_db["name"]
                            exe["series"] = next_db["series"]
                            exe["reps"] = next_db["reps"]
                            exe["img"] = next_db["img"]
                            exe["streak"] = 0
                            level_ups.append(f"🚀 **LEVEL UP!** {exe['category']} avançou para: *{next_db['name']}*!")
                        else:
                            exe["streak"] = 2
                else:
                    exe["streak"] = 0 # Punição linear (platô/falha)
                    
            if level_ups:
                st.balloons()
                for msg in level_ups:
                    st.success(msg)
            else:
                st.toast("Treino salvo com sucesso!")
            st.rerun()

    if st.button("🔄 Reiniciar Perfil", type="secondary"):
        st.session_state.user_profile = None
        st.session_state.current_workout_routine = {}
        st.rerun()