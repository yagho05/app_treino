import streamlit as st

# Configuração da página focada em dispositivos móveis
st.set_page_config(
    page_title="CalisProg - Pro v1",
    page_icon="💪",
    layout="centered"
)

# --- BANCO DE DADOS DE PROGRESSÃO (ÁRVORES POR PADRÃO DE MOVIMENTO) ---
PROGRESSION_DATABASE = {
    "Empurrar (Superior)": {
        1: {"name": "Flexão de Joelhos", "series": 3, "reps": 8},
        2: {"name": "Flexão Tradicional", "series": 3, "reps": 10},
        3: {"name": "Flexão Diamante", "series": 3, "reps": 12},
        4: {"name": "Flexão Declinada (Pés no banco)", "series": 4, "reps": 10},
        5: {"name": "Fundos nas Paralelas (Dips)", "series": 4, "reps": 8},
        6: {"name": "Flexão Pike (Foco em Ombros)", "series": 4, "reps": 8}
    },
    "Puxar (Superior)": {
        1: {"name": "Remada Australiana (Barra Baixa)", "series": 3, "reps": 8},
        2: {"name": "Remada Australiana Pegada Supinada", "series": 3, "reps": 10},
        3: {"name": "Barra Fixa Escapular", "series": 3, "reps": 12},
        4: {"name": "Barra Fixa com Elástico (Band)", "series": 4, "reps": 6},
        5: {"name": "Barra Fixa Tradicional (Pull-up)", "series": 4, "reps": 6},
        6: {"name": "Chin-up (Barra Supinada)", "series": 4, "reps": 8}
    },
    "Inferiores (Pernas)": {
        1: {"name": "Agachamento Livre", "series": 3, "reps": 12},
        2: {"name": "Agachamento Sumô", "series": 3, "reps": 15},
        3: {"name": "Agachamento Búlgaro", "series": 3, "reps": 8},
        4: {"name": "Passada Caminhando (Afundo)", "series": 4, "reps": 12},
        5: {"name": "Nordic Curl Drop (Posterior)", "series": 3, "reps": 6},
        6: {"name": "Pistol Squat (Unilateral)", "series": 3, "reps": 6}
    },
    "Core (Abômen/Lombar)": {
        1: {"name": "Prancha Abdominal", "series": 3, "reps": 30}, # reps aqui simulam segundos
        2: {"name": "Abdominal Supra Tradicional", "series": 3, "reps": 15},
        3: {"name": "Abdominal Canivete (V-Ups)", "series": 3, "reps": 12},
        4: {"name": "Elevação de Pernas deitado (Leg Raise)", "series": 4, "reps": 10},
        5: {"name": "Prancha Lateral Dinâmica", "series": 3, "reps": 12},
        6: {"name": "Elevação de Pernas na Barra (Toes to Bar)", "series": 4, "reps": 8}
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
    st.title("💪 CalisProg Pro")
    st.subheader("Configuração Inteligente de Rotina")
    
    col1, col2 = st.columns(2)
    with col1:
        sexo = st.selectbox("Sexo:", ["Masculino", "Feminino"])
        peso = st.number_input("Peso (kg):", min_value=30.0, max_value=200.0, value=75.0, step=0.1)
    with col2:
        idade = st.number_input("Idade:", min_value=12, max_value=90, value=25)
        frequencia = st.slider("Frequência semanal (Dias):", 3, 6, 4)
        
    condicionamento = st.select_slider(
        "Condicionamento atual na calistenia:",
        options=["Iniciante", "Intermediário", "Avançado"]
    )
    
    if st.button("MONTAR PERIODIZAÇÃO COMPLETA", use_container_width=True, type="primary"):
        start_lvl = {"Iniciante": 1, "Intermediário": 3, "Avançado": 5}[condicionamento]
        
        # Determina a divisão de treino ideal baseada nos dias escolhidos
        # 3 ou 4 dias -> Full Body com descanso intervalado
        # 5 ou 6 dias -> Push / Pull isolando estímulos superiores com pernas/core acoplados
        if frequencia <= 4:
            division_type = "Full Body"
            routine_structure = {
                "Dia 1": {"type": "Full Body", "label": "Corpo Todo - Foco Força"},
                "Dia 2": {"type": "Descanso", "label": "Descanso Ativo / Recuperação"},
                "Dia 3": {"type": "Full Body", "label": "Corpo Todo - Foco Volume"},
                "Dia 4": {"type": "Descanso", "label": "Descanso Ativo / Recuperação"},
                "Dia 5": {"type": "Full Body", "label": "Corpo Todo - Foco Técnico"}
            }
        else:
            division_type = "Push-Pull"
            routine_structure = {
                "Dia 1": {"type": "Push", "label": "Treino A: Empurrar (Sup) + Pernas + Core"},
                "Dia 2": {"type": "Pull", "label": "Treino B: Puxar (Sup) + Pernas + Core"},
                "Dia 3": {"type": "Descanso", "label": "Descanso Total"},
                "Dia 4": {"type": "Push", "label": "Treino A: Empurrar (Sup) + Pernas + Core"},
                "Dia 5": {"type": "Pull", "label": "Treino B: Puxar (Sup) + Pernas + Core"},
                "Dia 6": {"type": "Descanso", "label": "Descanso Total"}
            }

        # Inicializa o progresso para cada padrão de movimento individualmente
        # Para bater a meta de 4 exercícios de superiores por treino, criamos variações/focos (Primário e Secundário)
        workout_state = {}
        for day_name, day_info in routine_structure.items():
            if day_info["type"] == "Descanso":
                workout_state[day_name] = {"type": "Descanso", "label": day_info["label"]}
            else:
                exercises_list = []
                
                # Regra de distribuição solicitada: 4 Superiores, 2 Inferiores, 1 Core
                if day_info["type"] == "Full Body":
                    exercises_list.append({"category": "Empurrar (Superior)", "slot": "Primário", "level": start_lvl, "streak": 0})
                    exercises_list.append({"category": "Empurrar (Superior)", "slot": "Secundário", "level": max(1, start_lvl-1), "streak": 0})
                    exercises_list.append({"category": "Puxar (Superior)", "slot": "Primário", "level": start_lvl, "streak": 0})
                    exercises_list.append({"category": "Puxar (Superior)", "slot": "Secundário", "level": max(1, start_lvl-1), "streak": 0})
                elif day_info["type"] == "Push":
                    # 4 exercícios de empurrar diferentes para bater o volume superior solicitado
                    for i in range(1, 5):
                        lvl_adjust = max(1, start_lvl - (i % 2))
                        exercises_list.append({"category": "Empurrar (Superior)", "slot": f"Variação {i}", "level": lvl_adjust, "streak": 0})
                elif day_info["type"] == "Pull":
                    # 4 exercícios de puxar diferentes
                    for i in range(1, 5):
                        lvl_adjust = max(1, start_lvl - (i % 2))
                        exercises_list.append({"category": "Puxar (Superior)", "slot": f"Variação {i}", "level": lvl_adjust, "streak": 0})
                
                # Inclusão fixa de 2 de inferiores e 1 de core em qualquer dia de treino ativo
                exercises_list.append({"category": "Inferiores (Pernas)", "slot": "Foco Quadríceps", "level": start_lvl, "streak": 0})
                exercises_list.append({"category": "Inferiores (Pernas)", "slot": "Foco Posterior/Glicogênio", "level": max(1, start_lvl-1), "streak": 0})
                exercises_list.append({"category": "Core (Abômen/Lombar)", "slot": "Estabilização", "level": start_lvl, "streak": 0})
                
                # Injeta os nomes iniciais vindos da base de dados
                for exe in exercises_list:
                    db_entry = PROGRESSION_DATABASE[exe["category"]][exe["level"]]
                    exe.update({"name": db_entry["name"], "series": db_entry["series"], "reps": db_entry["reps"]})
                
                workout_state[day_name] = {"type": "Ativo", "label": day_info["label"], "exercises": exercises_list}

        st.session_state.user_profile = {"frequencia": frequencia, "divisao": division_type, "cond": condicionamento}
        st.session_state.current_workout_routine = workout_state
        st.rerun()

# --- TELA 2: VISUALIZAÇÃO E EXECUÇÃO DA ROTINA DIÁRIA ---
else:
    st.title("🔀 CalisProg Pro")
    prof = st.session_state.user_profile
    st.caption(f"Estratégia: **{prof['divisao']}** ({prof['frequencia']} dias/sem) | Nível base: {prof['cond']}")
    
    # Navegação entre os dias da semana (Abas Estilo Aplicativo)
    day_keys = list(st.session_state.current_workout_routine.keys())
    st.session_state.selected_day = st.segmented_control("Selecione o Dia:", options=day_keys, default=st.session_state.selected_day)
    
    current_day_data = st.session_state.current_workout_routine[st.session_state.selected_day]
    
    st.subheader(current_day_data["label"])
    
    if current_day_data["type"] == "Descanso":
        st.success("🧘 Dia focado em regeneração muscular e adaptação dos tendões. Vá caminhar ou faça alongamentos leves!")
    else:
        st.write("Complete a meta de repetições por **2 sessões seguidas do mesmo dia** para avançar linearmente.")
        
        feedbacks = []
        # Exibe todos os 7 exercícios calculados para o dia
        for idx, exe in enumerate(current_day_data["exercises"]):
            with st.container(border=True):
                st.markdown(f"**{idx+1}. {exe['name']}**")
                st.caption(f"Grupo: {exe['category']} ({exe['slot']}) | Nível atual: {exe['level']}")
                st.info(f"🎯 Meta: **{exe['series']} séries x {exe['reps']} repetições**")
                
                # Barra de progresso do Streak individual
                st.progress(exe["streak"] / 2.0, text=f"Consistência da Sobrecarga: {exe['streak']}/2")
                
                # Checkbox de validação
                achieved = st.checkbox("Concluí todas as repetições planejadas", key=f"exe_{st.session_state.selected_day}_{idx}")
                feedbacks.append((idx, achieved))
        
        st.markdown("---")
        
        # --- EXECUÇÃO DO ALGORITMO DE SOBRECARGA LINEAR ---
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
                            exe["streak"] = 0
                            level_ups.append(f"🔥 **EVOLUÇÃO:** {exe['slot']} de {exe['category']} subiu para *{next_db['name']}*!")
                        else:
                            exe["streak"] = 2
                else:
                    exe["streak"] = 0 # Punição por quebra de platô linear
                    
            if level_ups:
                st.balloons()
                for msg in level_ups:
                    st.success(msg)
            else:
                st.toast("Resultados salvos! Mantenha a constância no próximo ciclo.")
            st.rerun()

    if st.button("🔄 Reiniciar e Alterar Estrutura", type="secondary"):
        st.session_state.user_profile = None
        st.session_state.current_workout_routine = {}
        st.rerun()