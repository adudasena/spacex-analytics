import streamlit as st
import pandas as pd
import requests

# Configuração da página
st.set_page_config(page_title="SpaceX Mission Data", layout="wide")

st.title("🚀 SpaceX Mission Analytics")
st.markdown("Análise de lançamentos reais consumindo a API oficial da SpaceX.")

# Coleta de dados
@st.cache_data # faz o site carregar instantaneamente na próxima vez
def carregar_dados():
    url = "https://api.spacexdata.com/v4/launches"
    response = requests.get(url)
    return pd.DataFrame(response.json())

df = carregar_dados()

# Processamento 
df['ano'] = pd.to_datetime(df['date_utc']).dt.year
sucessos = df['success'].value_counts()

# 3. Visual 
col1, col2 = st.columns(2)

with col1:
    st.subheader("Taxa de Sucesso vs Falha")
    st.bar_chart(sucessos) # Cria um gráfico de barras

with col2:
    st.subheader("Estatísticas Rápidas")
    st.metric("Total de Lançamentos", len(df))
    st.metric("Taxa de Sucesso", f"{(df['success'].mean()*100):.1f}%")

st.divider()
st.subheader("Dados Brutos dos Lançamentos")
st.dataframe(df[['name', 'date_utc', 'success', 'details']], use_container_width=True)