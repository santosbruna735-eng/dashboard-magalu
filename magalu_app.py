import streamlit as st
import pandas as pd
import plotly.express as px

# Dados comparativos

dados = {
    "Critério": [
        "Tempo médio de entrega p/ capitais (h)",
        "Custo médio aluguel (R$/m²)",
        "Mercado consumidor em raio de 500km (milhões)",
        "Infraestrutura (Porto + Aeroporto + Rodovias)"
    ],
    "Recife": [12, 17, 20, 3],
    "Salvador": [15, 23.5, 18, 2]
}

# Criar DataFrame
df = pd.DataFrame(dados)

# Título
st.title("📊 Comparativo Estratégico: Recife x Salvador para Novo CD Magalu")

st.markdown("Esta dashboard apresenta uma análise comparativa entre Recife e Salvador considerando custos imobiliários, tempo de entrega, potencial de consumo e infraestrutura logística.")

# Gráfico de barras comparativo
fig = px.bar(
    df.melt(id_vars=["Critério"], var_name="Cidade", value_name="Valor"),
    x="Critério",
    y="Valor",
    color="Cidade",
    barmode="group",
    title="Comparativo de Indicadores"
)

st.plotly_chart(fig, use_container_width=True)

# Indicadores resumo
col1, col2 = st.columns(2)

with col1:
    st.metric("Tempo Médio Entrega - Recife", "12h")
    st.metric("Custo Médio Imobiliário - Recife", "R$ 17/m²")
    st.metric("Mercado Consumidor - Recife", "20 milhões")
    st.metric("Infraestrutura - Recife", "Porto + Aeroporto + Rodovias")

with col2:
    st.metric("Tempo Médio Entrega - Salvador", "15h")
    st.metric("Custo Médio Imobiliário - Salvador", "R$ 23,5/m²")
    st.metric("Mercado Consumidor - Salvador", "18 milhões")
    st.metric("Infraestrutura - Salvador", "Aeroporto + Rodovias")

# Conclusão
st.markdown("### 🔎 Conclusão")
st.write("Com base nos indicadores comparativos, **Recife apresenta melhor equilíbrio entre custo, tempo de entrega e potencial de consumo**, sendo a escolha mais estratégica para a implantação do novo Centro de Distribuição.")

