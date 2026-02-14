import streamlit as st
import pandas as pd
from PIL import Image

ARQUIVO = "receitas.csv"

# Carregar ou criar arquivo
try:
    df = pd.read_csv(ARQUIVO)
except FileNotFoundError:
    df = pd.DataFrame(columns=["Titulo", "Codigo", "Descricao", "Potencia", "Tempo", "Posicoes"])
    df.to_csv(ARQUIVO, index=False)

# ---------------- LOGO + TÍTULO ----------------
# Mostra logo no canto superior
logo = Image.open("logo.png")  # coloque o arquivo logo.png na mesma pasta do app.py
st.image(logo, width=200)

st.title("📋Receitas Máquina de Indução")
st.write("Cadastre, consulte, edite, exclua ou duplique receitas de parâmetros.")

# ---------------- CSS PARA COR DE FUNDO ----------------
st.markdown(
    """
    <style>
    body {
        background-color: #f0f8ff; /* azul claro */
    }
    </style>
    """,
    unsafe_allow_html=True
)

# ---------------- CADASTRAR RECEITA ----------------
st.header("Cadastrar nova receita")

titulo = st.text_input("Título da Receita")
codigo = st.text_input("Código da Peça")
descricao = st.text_area("Descrição da Receita")
potencia = st.text_input("Potência")
tempo = st.text_input("Tempo")
posicoes = st.text_area("Posições (separe por vírgula)")

if st.button("Salvar Receita"):
    nova = pd.DataFrame([[titulo, codigo, descricao, potencia, tempo, posicoes]],
                        columns=df.columns)
    df = pd.concat([df, nova], ignore_index=True)
    df.to_csv(ARQUIVO, index=False)
    st.success("Receita cadastrada com sucesso!")
    st.rerun()

# ---------------- CONSULTAR / EDITAR / EXCLUIR / DUPLICAR ----------------
st.header("Consultar, editar, excluir ou duplicar receitas")

busca = st.text_input("Pesquisar por título ou código")
if busca:
    resultados = df[df["Titulo"].str.contains(busca, case=False) | df["Codigo"].str.contains(busca, case=False)]
    st.dataframe(resultados)

    if not resultados.empty:
        indice = st.number_input("Escolha o índice da receita encontrada",
                                 min_value=int(resultados.index.min()),
                                 max_value=int(resultados.index.max()),
                                 step=1)

        st.subheader("Editar Receita")
        titulo_edit = st.text_input("Título (edição)", df.loc[indice, "Titulo"])
        codigo_edit = st.text_input("Código (edição)", df.loc[indice, "Codigo"])
        descricao_edit = st.text_area("Descrição (edição)", df.loc[indice, "Descricao"])
        potencia_edit = st.text_input("Potência (edição)", df.loc[indice, "Potencia"])
        tempo_edit = st.text_input("Tempo (edição)", df.loc[indice, "Tempo"])
        posicoes_edit = st.text_area("Posições (edição)", df.loc[indice, "Posicoes"])

        if st.button("Salvar edição"):
            df.loc[indice] = [titulo_edit, codigo_edit, descricao_edit, potencia_edit, tempo_edit, posicoes_edit]
            df.to_csv(ARQUIVO, index=False)
            st.success("Receita atualizada com sucesso!")
            st.rerun()

        if st.button("Excluir Receita"):
            df = df.drop(indice).reset_index(drop=True)
            df.to_csv(ARQUIVO, index=False)
            st.warning("Receita excluída!")
            st.rerun()

        if st.button("Duplicar Receita"):
            duplicada = df.loc[indice].copy()
            duplicada["Titulo"] = str(duplicada["Titulo"]) + " (cópia)"
            df = pd.concat([df, pd.DataFrame([duplicada])], ignore_index=True)
            df.to_csv(ARQUIVO, index=False)
            st.success("Receita duplicada com sucesso!")
            st.rerun()
else:
    st.dataframe(df)