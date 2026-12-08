import streamlit as st
from datetime import datetime
import os
import pandas as pd

st.set_page_config(page_title="Calculadora TMB e GET")

st.markdown("""
<style>
.block-container {
    max-width: 720px;
    padding-top: 3rem;
}

.topo-app {
    border-bottom: 2px solid currentColor;
    padding-bottom: 14px;
    margin-bottom: 32px;
}
.topo-app h1 {
    font-family: Georgia, "Times New Roman", serif;
    font-size: 2.1rem;
    margin: 0;
}
.topo-app p {
    opacity: 0.7;
    margin: 6px 0 0 0;
}

div.stButton {
    width: 100%;
}
div.stButton > button {
    width: 100%;
    background-color: #4da6ff !important;
    color: #111111 !important;
    border: none !important;
    border-radius: 25px !important;
    padding: 0.7rem 1.5rem;
    font-weight: 700;
}
div.stButton > button:hover {
    background-color: #1a8cff !important;
    color: #ffffff !important;
}

.resultado {
    border: 1px solid rgba(128, 128, 128, 0.45);
    border-radius: 4px;
    padding: 6px 24px 10px 24px;
    margin: 28px 0;
}
.resultado h3 {
    font-family: Georgia, serif;
    margin: 16px 0 8px 0;
}
.resultado .linha {
    display: flex;
    justify-content: space-between;
    padding: 10px 0;
    border-bottom: 1px solid rgba(128, 128, 128, 0.25);
}
.resultado .linha:last-child {
    border-bottom: none;
}
.resultado .valor {
    font-weight: 700;
}
.resultado .titulo-lista {
    margin: 22px 0 4px 0;
    font-size: 0.78rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    opacity: 0.75;
}

.rodape {
    margin-top: 48px;
    padding-top: 14px;
    font-size: 0.8rem;
    opacity: 0.65;
    border-top: 1px solid rgba(128, 128, 128, 0.25);
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="topo-app">
    <h1>Calculadora de Gasto Calórico</h1>
    <p>Estime sua taxa metabólica basal e seu gasto energético diário.</p>
</div>
""", unsafe_allow_html=True)

with st.expander("Como funciona o cálculo? (Entenda TMB e GET)"):
    st.write("**TMB (Taxa Metabólica Basal):** Quantidade mínima de calorias que o corpo gasta em repouso para manter funções vitais.")
    st.write("**GET (Gasto Energético Total):** Estimativa do gasto calórico total no dia, somando a TMB trabalho e exercícios.")
    st.write("**Fórmula utilizada:** Equação de Mifflin-St Jeor.")
    st.write("**Aviso:** Ferramenta apenas informativa, não substitui acompanhamento com nutricionista ou médico.")

# entradas do formulario
nome = st.text_input("Seu nome", placeholder="Digite seu nome...")
sexo = st.selectbox("Sexo biológico", ["Masculino", "Feminino"])
idade = st.number_input("Idade (anos)", min_value=12, max_value=100, value=25)
peso = st.number_input("Peso atual (kg)", min_value=30.0, max_value=250.0, value=70.0, step=0.5)
altura = st.number_input("Altura (cm)", min_value=100, max_value=230, value=170)

atividade = st.selectbox(
    "Nível de atividade física semanal",
    [
        "Sedentário (pouco ou nenhum exercício)",
        "Levemente ativo (1 a 3 dias na semana)",
        "Moderadamente ativo (3 a 5 dias na semana)",
        "Muito ativo (6 a 7 dias na semana)"
    ]
)

if st.button("Calcular minhas calorias", type="primary"):
    if nome.strip() == "":
        st.warning("Por favor, digite seu nome antes de calcular.")
    else:
        nome_limpo = nome.strip().replace(";", " ")

        # calculo TMB (Mifflin-St Jeor)
        if sexo == "Masculino":
            tmb = (10 * peso) + (6.25 * altura) - (5 * idade) + 5
        else:
            tmb = (10 * peso) + (6.25 * altura) - (5 * idade) - 161

        if "Sedentário" in atividade:
            fator = 1.2
        elif "Levemente" in atividade:
            fator = 1.375
        elif "Moderadamente" in atividade:
            fator = 1.55
        elif "Muito ativo" in atividade:
            fator = 1.725

        get = tmb * fator

        st.markdown(f"""
        <div class="resultado">
            <h3>Resultado de {nome_limpo}</h3>
            <div class="linha"><span>Taxa Metabólica Basal (TMB)</span><span class="valor">{round(tmb)} kcal/dia</span></div>
            <div class="linha"><span>Gasto Energético Total (GET)</span><span class="valor">{round(get)} kcal/dia</span></div>
            <div class="titulo-lista">Estimativa de consumo diário por objetivo</div>
            <div class="linha"><span>Emagrecer (déficit calórico)</span><span class="valor">{round(get - 300)} kcal/dia</span></div>
            <div class="linha"><span>Manter o peso atual</span><span class="valor">{round(get)} kcal/dia</span></div>
            <div class="linha"><span>Ganhar massa (superávit calórico)</span><span class="valor">{round(get + 300)} kcal/dia</span></div>
        </div>
        """, unsafe_allow_html=True)

        # registra o acesso no csv
        data_hora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        linha = f"{nome_limpo};{data_hora};{round(tmb)};{round(get)}\n"

        with open("acessos.csv", "a", encoding="utf-8") as arquivo:
            arquivo.write(linha)

        st.success("Cálculo salvo no histórico abaixo!")

st.write("---")
st.subheader("Histórico de acessos")

if os.path.exists("acessos.csv"):
    colunas = ["Nome", "Data e hora", "TMB (kcal)", "GET (kcal)"]
    tabela = pd.read_csv("acessos.csv", sep=";", header=None, names=colunas)
    st.dataframe(tabela, use_container_width=True)
else:
    st.info("Nenhum cálculo realizado ainda.")

st.markdown("""
<div class="rodape">
    Atividade Extensionista - UNINTER / João Victor Moreira
</div>
""", unsafe_allow_html=True)
