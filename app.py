import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px # biblioteca pro gráfico bonitão do desafio médio

# --- CONFIGURAÇÃO DA PÁGINA ---
# Isso aqui tem que ser a primeira coisa, senão o Streamlit dá erro
st.set_page_config(page_title="Meu Primeiro Dashboard", layout="wide")

# --- LÓGICA DE DADOS ---
# Usei o cache_data pro app não ficar carregando tudo do zero toda vez que eu clicar em algo
@st.cache_data
def carregar_meus_dados(arquivo):
    # Desafio Difícil: se eu subir um arquivo, ele usa. Se não, usa os dados fixos abaixo.
    if arquivo is not None:
        df = pd.read_csv(arquivo)
    else:
        # Dados de exemplo que o professor passou
        dados = {
            "nome": ["Ana", "Bruno", "Carlos", "Daniela", "Eduardo"],
            "idade": [23, 35, 29, 31, 40],
            "cidade": ["SP", "RJ", "SP", "MG", "RJ"],
            "salario": [3000, 5000, 4000, 3500, 4500]
        }
        df = pd.DataFrame(dados)
    
    # Criando a categoria de salário pra usar no filtro (Desafio Fácil)
    df["categoria_salario"] = df["salario"].apply(
        lambda x: "Alto" if x > 4500 else "Baixo" if x < 3500 else "Médio"
    )
    return df

# --- INTERFACE (SIDEBAR) ---
st.sidebar.header("⚙️ Opções de Filtro")

# Botão de upload pro desafio vermelho
arquivo_novo = st.sidebar.file_uploader("Subir base de dados (CSV)", type=["csv"])
df = carregar_meus_dados(arquivo_novo)

# Filtro de cidades
cidades_selecionadas = st.sidebar.multiselect(
    "Filtrar por Cidade:",
    options=df["cidade"].unique(),
    default=df["cidade"].unique()
)

# Filtro de categorias (Desafio Azul/Fácil)
categorias_selecionadas = st.sidebar.multiselect(
    "Filtrar por Categoria:",
    options=df["categoria_salario"].unique(),
    default=df["categoria_salario"].unique()
)

# Aplicando os filtros no dataframe principal
df_filtrado = df[
    (df["cidade"].isin(cidades_selecionadas)) & 
    (df["categoria_salario"].isin(categorias_selecionadas))
]

# --- PARTE VISUAL (MAIN) ---
st.title("📊 Análise de Dados de Funcionários")
st.markdown("Estudo prático de Streamlit + Python")

# Exibindo métricas rápidas (KPIs)
col1, col2, col3 = st.columns(3)
col1.metric("Funcionários", len(df_filtrado))
col2.metric("Média Salarial", f"R$ {df_filtrado['salario'].mean():.2f}")
col3.metric("Maior Salário", f"R$ {df_filtrado['salario'].max():.2f}")

st.divider()

# Gráfico do Plotly (Desafio Médio/Amarelo)
# Ficou bem melhor que o gráfico padrão, dá pra ver os detalhes ao passar o mouse
st.subheader("Gráfico de Salários por Categoria")
figura = px.bar(
    df_filtrado, 
    x="nome", 
    y="salario", 
    color="categoria_salario",
    hover_data=["cidade", "idade"],
    barmode="group",
    template="plotly_dark" # deixei no modo escuro pra ficar mais moderno
)
st.plotly_chart(figura, use_container_width=True)

# Tabela com os dados filtrados
st.subheader("Visualização da Tabela")
st.dataframe(df_filtrado, use_container_width=True)

# Botão de download (última seção da aula)
csv_data = df_filtrado.to_csv(index=False).encode('utf-8')
st.download_button("📥 Baixar dados filtrados", data=csv_data, file_name="dados_dashboard.csv")