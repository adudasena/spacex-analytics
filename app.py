import streamlit as st
import pandas as pd
import requests

# Configuração da página
st.set_page_config(page_title="SpaceX Data", layout="wide")

st.title("🚀 SpaceX Analytics")
st.markdown("Launch analysis using the SpaceX API.")

# Coleta de dados
@st.cache_data # Faz o cache dos dados para carregar rápido
def get_data():
    url = "https://api.spacexdata.com/v4/launches"
    response = requests.get(url)
    return pd.DataFrame(response.json())

df = get_data()

# Processamento de Dados
# Extrai o ano para os cálculos
df['year'] = pd.to_datetime(df['date_utc']).dt.year

# Formata a data (Padrão Ano-Mês-Dia)
df['date'] = pd.to_datetime(df['date_utc']).dt.strftime('%Y-%m-%d')

# Conta sucessos e falhas
status_count = df['success'].value_counts()

# Interface Visual
col1, col2 = st.columns(2)

with col1:
    st.subheader("Success vs Failure")
    st.bar_chart(status_count) # Gráfico de barras simples

with col2:
    st.subheader("Statistics")
    st.metric("Total Launches", len(df))
    
    # Calcula a taxa de sucesso (0 a 100)
    success_rate = df['success'].mean() * 100
    st.metric("Success Rate", f"{success_rate:.1f}%")

st.divider()

st.subheader("Mission List")
# Exibe a tabela com nomes simples nas colunas
st.dataframe(
    df[['name', 'date', 'success', 'details']], 
    use_container_width=True
)