import streamlit as st

st.set_page_config(
    page_title="MISSÃO DOCA | Treinamento Logístico",
    page_icon="🚚",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------- IDENTIDADE VISUAL ----------
NAVY = "#10243A"
NAVY_2 = "#173653"
ORANGE = "#F2A33A"
LIGHT = "#F4F7FA"
GREEN = "#198754"
RED = "#C74646"

st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
html, body, [class*="css"] {{ font-family: 'Inter', sans-serif; }}
.stApp {{ background: {LIGHT}; }}
.block-container {{ max-width: 1100px; padding-top: 1.3rem; padding-bottom: 3rem; }}
.hero {{
 background: linear-gradient(115deg, {NAVY}, {NAVY_2});
 color: white; padding: 28px 30px; border-radius: 18px; margin-bottom: 18px;
 border-bottom: 5px solid {ORANGE};
}}
.hero small {{ color: #D8E4EF; letter-spacing: 2px; font-weight: 700; }}
.hero h1 {{ color: white; margin: 8px 0 5px 0; font-size: 2.25rem; }}
.hero p {{ color: #E5EDF5; margin: 0; }}
.metric {{
 background: white; border: 1px solid #E1E7ED; border-radius: 14px;
 padding: 14px 16px; min-height: 88px;
}}
.metric .label {{ color: #637386; font-size: .78rem; font-weight: 700; text-transform: uppercase; }}
.metric .value {{ color: {NAVY}; font-size: 1.55rem; font-weight: 800; margin-top: 4px; }}
.panel {{
 background: white; border: 1px solid #E1E7ED; border-radius: 16px;
 padding: 20px; margin: 12px 0;
}}
.phase {{ color: {ORANGE}; font-weight: 800; text-transform: uppercase; letter-spacing: 1.3px; font-size: .8rem; }}
.stButton > button {{
 border-radius: 10px; font-weight: 700; min-height: 2.8rem;
 border: 1px solid {NAVY}; 
}}
.stButton > button[kind="primary"] {{
 background: {NAVY}; color: white; border: 1px solid {NAVY};
}}
div[data-testid="stRadio"] label {{ 
 background: #F8FAFC; border: 1px solid #E1E7ED; border-radius: 10px;
 padding: 10px 12px; margin-bottom: 7px;
}}
.footer {{ text-align:center; color:#738294; font-size:.78rem; padding-top:25px; }}
@media (max-width: 640px) {{
 .hero {{ padding: 22px 18px; }}
 .hero h1 {{ font-size: 1.75rem; }}
}}
</style>
""", unsafe_allow_html=True)

QUESTIONS = [
    {
        "phase": "01 • RECEBIMENTO",
        "title": "O caminhão acabou de chegar ao centro de distribuição. Qual é a primeira atitude?",
        "context": "Chegaram 20 caixas. Antes de encaminhá-las, a equipe precisa garantir que a entrega corresponde ao que foi solicitado.",
        "options": [
            "Levar as caixas diretamente para a doca de saída.",
            "Conferir documentos, quantidades, identificação e condições das caixas.",
            "Misturar as caixas para liberar espaço rapidamente."
        ],
        "answer": 1,
        "explanation": "No recebimento, a equipe confere documentos, quantidades, identificação e possíveis avarias. Essa etapa evita que erros entrem no fluxo da operação.",
        "tip": "Dica operacional: divergências e avarias devem ser registradas e tratadas antes de liberar a mercadoria."
    },
    {
        "phase": "02 • SEPARAÇÃO",
        "title": "As caixas precisam ser separadas para três destinos. Como organizar?",
        "context": "Há mercadorias para São Paulo, Campinas e Santos. A equipe precisa preparar os pedidos sem misturar os destinos.",
        "options": [
            "Separar por pedido, destino ou rota, conferindo as etiquetas.",
            "Colocar todas as caixas juntas e decidir depois.",
            "Separar apenas pelo tamanho das caixas."
        ],
        "answer": 0,
        "explanation": "A separação (picking) reúne os itens corretos de cada pedido ou destino. A identificação clara reduz trocas, retrabalho e erros de expedição.",
        "tip": "Dica operacional: use etiquetas legíveis e áreas identificadas para cada destino."
    },
    {
        "phase": "03 • CONSOLIDAÇÃO",
        "title": "Várias caixas pequenas têm o mesmo destino. O que fazer?",
        "context": "Os pedidos já foram separados. Agora é necessário agrupar as mercadorias compatíveis para facilitar o transporte.",
        "options": [
            "Enviar cada caixa em um veículo diferente.",
            "Deixar as caixas espalhadas até o caminhão chegar.",
            "Agrupar os volumes compatíveis por destino ou rota, formando uma unidade de carga."
        ],
        "answer": 2,
        "explanation": "Consolidar é agrupar mercadorias compatíveis, normalmente por destino, rota ou pedido, para facilitar a movimentação e aproveitar melhor a capacidade do transporte.",
        "tip": "Dica operacional: antes de consolidar, confira compatibilidade, identificação, peso e requisitos de manuseio."
    },
    {
        "phase": "04 • DIRECIONAMENTO À DOCA",
        "title": "O caminhão tem destino Campinas. Para qual doca ele deve ser direcionado?",
        "context": "O centro de distribuição está trabalhando com esta programação: Doca 1 — São Paulo; Doca 2 — Campinas; Doca 3 — Santos.",
        "options": [
            "Doca 1.",
            "Doca 3.",
            "Doca 2."
        ],
        "answer": 2,
        "explanation": "A doca é definida conforme a programação da operação, destino, rota e disponibilidade. Direcionar corretamente evita cruzamentos e movimentações desnecessárias.",
        "tip": "Dica operacional: a sinalização e a programação das docas precisam estar atualizadas."
    },
    {
        "phase": "05 • CARREGAMENTO",
        "title": "O veículo está posicionado na doca. Como realizar o carregamento?",
        "context": "Os volumes estão separados e conferidos. A equipe precisa acomodá-los no veículo com segurança.",
        "options": [
            "Carregar rapidamente, sem verificar a distribuição do peso.",
            "Conferir a carga, distribuir o peso e acomodar os volumes de forma estável e segura.",
            "Colocar primeiro qualquer caixa que estiver mais perto."
        ],
        "answer": 1,
        "explanation": "O carregamento deve respeitar a sequência de entrega, os limites do veículo, a distribuição de peso, a estabilidade e as condições de segurança.",
        "tip": "Dica operacional: não ultrapasse limites de peso e não bloqueie portas ou acessos de segurança."
    },
    {
        "phase": "06 • CONFERÊNCIA E EXPEDIÇÃO",
        "title": "O caminhão está carregado. O que precisa acontecer antes da saída?",
        "context": "A última etapa garante que a carga certa siga para o destino correto e que a saída esteja autorizada.",
        "options": [
            "Liberar o veículo imediatamente.",
            "Retirar algumas caixas para abrir espaço, sem atualizar os documentos.",
            "Fazer a conferência final, verificar documentos e autorizar a saída."
        ],
        "answer": 2,
        "explanation": "Na expedição, a equipe confirma volumes, destinos, documentação e condições de liberação. Só então o veículo é autorizado a sair.",
        "tip": "Dica operacional: a conferência final fecha o processo e ajuda a garantir rastreabilidade."
    }
]

def init_state():
    defaults = {
        "player_name": "",
        "started": False,
        "question_index": 0,
        "score": 0,
        "answers": [],
        "selected": None,
        "checked": False,
        "finished": False
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value

def restart():
    for key in ["player_name", "started", "question_index", "score", "answers",
                "selected", "checked", "finished"]:
        if key in st.session_state:
            del st.session_state[key]
    init_state()

init_state()

# ---------- CABEÇALHO ----------
st.markdown("""
<div class="hero">
  <small>SIMULADOR DE OPERAÇÕES • SENAI</small>
  <h1>🚚 MISSÃO DOCA</h1>
  <p>Consolidação de docas e carregamento • Treinamento interativo de logística</p>
</div>
""", unsafe_allow_html=True)

# Painel lateral: orientação para apresentação na TV
with st.sidebar:
    st.markdown("## MISSÃO DOCA")
    st.write("Simulador individual de recebimento, separação, consolidação e expedição.")
    st.markdown("---")
    st.markdown("**Como usar na sala**")
    st.write("1. Projete a página na TV.")
    st.write("2. Compartilhe o QR Code com a turma.")
    st.write("3. Cada aluno informa seu nome no próprio celular.")
    st.write("4. Cada participante responde às seis fases.")
    st.caption("A pontuação fica nesta sessão de navegador. Para reunir resultados de todos os alunos, será necessário adicionar um banco de dados ou formulário.")

# ---------- TELA INICIAL ----------
if not st.session_state.started and not st.session_state.finished:
    left, right = st.columns([1.35, 1])
    with left:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.markdown('<div class="phase">CENTRO DE DISTRIBUIÇÃO • DESAFIO INDIVIDUAL</div>', unsafe_allow_html=True)
        st.subheader("Sua missão começa aqui.")
        st.write("Você vai assumir o papel de profissional de logística e tomar decisões em seis etapas de uma operação de expedição.")
        st.markdown("**Você vai praticar:**")
        st.write("✓ Recebimento e conferência")
        st.write("✓ Separação de pedidos")
        st.write("✓ Consolidação de cargas")
        st.write("✓ Direcionamento para docas")
        st.write("✓ Carregamento seguro")
        st.write("✓ Conferência final e expedição")
        st.markdown('</div>', unsafe_allow_html=True)
    with right:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.subheader("Identificação do participante")
        name = st.text_input("Digite seu nome", placeholder="Ex.: Ana Souza", max_chars=40)
        st.info("São 6 situações. Cada resposta correta vale 10 pontos. Pontuação máxima: 60.")
        if st.button("INICIAR MISSÃO  →", type="primary", use_container_width=True):
            if not name.strip():
                st.warning("Digite seu nome para começar.")
            else:
                st.session_state.player_name = name.strip()
                st.session_state.started = True
                st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

# ---------- JOGO ----------
elif st.session_state.started and not st.session_state.finished:
    idx = st.session_state.question_index
    q = QUESTIONS[idx]
    progress = (idx) / len(QUESTIONS)
    a, b, c = st.columns(3)
    with a:
        st.markdown(f'<div class="metric"><div class="label">Participante</div><div class="value" style="font-size:1.1rem">{st.session_state.player_name}</div></div>', unsafe_allow_html=True)
    with b:
        st.markdown(f'<div class="metric"><div class="label">Pontuação</div><div class="value">{st.session_state.score}/60</div></div>', unsafe_allow_html=True)
    with c:
        st.markdown(f'<div class="metric"><div class="label">Etapa</div><div class="value">{idx+1}/6</div></div>', unsafe_allow_html=True)

    st.progress(progress, text=f"Progresso da missão: {idx} de 6 etapas concluídas")
    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.markdown(f'<div class="phase">{q["phase"]}</div>', unsafe_allow_html=True)
    st.subheader(q["title"])
    st.write(q["context"])
    st.markdown("**Selecione a melhor decisão:**")

    if not st.session_state.checked:
        choice = st.radio(
            "Alternativas",
            q["options"],
            index=None,
            key=f"choice_{idx}",
            label_visibility="collapsed"
        )
        if st.button("CONFIRMAR RESPOSTA", type="primary", use_container_width=True):
            if choice is None:
                st.warning("Selecione uma alternativa antes de confirmar.")
            else:
                selected_index = q["options"].index(choice)
                correct = selected_index == q["answer"]
                st.session_state.selected = selected_index
                st.session_state.checked = True
                st.session_state.answers.append({
                    "phase": q["phase"],
                    "correct": correct,
                    "selected": selected_index
                })
                if correct:
                    st.session_state.score += 10
                st.rerun()
    else:
        selected = st.session_state.selected
        for i, option in enumerate(q["options"]):
            if i == q["answer"]:
                st.success("✓ " + option)
            elif i == selected:
                st.error("✕ " + option)
            else:
                st.write("• " + option)

        if selected == q["answer"]:
            st.success("Resposta correta! Você ganhou 10 pontos.")
        else:
            st.warning("Resposta incorreta. Veja a explicação para aprender com a situação.")
        st.markdown("**Por que essa é a decisão correta?**")
        st.write(q["explanation"])
        st.info(q["tip"])

        button_label = "VER RESULTADO FINAL" if idx == len(QUESTIONS)-1 else "PRÓXIMA ETAPA  →"
        if st.button(button_label, type="primary", use_container_width=True):
            if idx == len(QUESTIONS)-1:
                st.session_state.finished = True
            else:
                st.session_state.question_index += 1
                st.session_state.selected = None
                st.session_state.checked = False
            st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

# ---------- RESULTADO ----------
elif st.session_state.finished:
    score = st.session_state.score
    correct_count = score // 10
    st.balloons()
    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.markdown('<div class="phase">RELATÓRIO DE DESEMPENHO • MISSÃO CONCLUÍDA</div>', unsafe_allow_html=True)
    st.title(f"Parabéns, {st.session_state.player_name}!")
    st.metric("Sua pontuação", f"{score} / 60")
    st.progress(score / 60)
    if score == 60:
        st.success("Desempenho excelente! Você acertou todas as decisões.")
    elif score >= 40:
        st.success("Muito bem! Você demonstrou boa compreensão do fluxo logístico.")
    elif score >= 20:
        st.warning("Você está aprendendo. Revise as explicações e tente novamente.")
    else:
        st.info("Continue praticando! Refaça a missão para fixar cada etapa.")

    st.subheader("Resumo das etapas")
    for answer in st.session_state.answers:
        if answer["correct"]:
            st.write(f"✅ {answer['phase']} — resposta correta")
        else:
            st.write(f"❌ {answer['phase']} — precisa revisar")
    st.markdown("---")
    st.markdown("**O que você praticou:** recebimento, separação, consolidação, direcionamento de docas, carregamento e expedição.")
    if st.button("JOGAR NOVAMENTE", type="primary", use_container_width=True):
        restart()
        st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<div class="footer">MISSÃO DOCA • Material didático para treinamento em logística • SENAI</div>', unsafe_allow_html=True)
