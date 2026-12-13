# Criação de dashboard com streamlit

# Criação de Dashboard com Streamlit
import streamlit as st
import pandas as pd
import plotly.express as px

from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

st.set_page_config(
    page_title="S&M Business Analytics",
    page_icon="📊",
    layout="wide"
)

# =====================================
# PERSONALIZAÇÃO CSS
# =====================================

st.markdown("""
<style>

    /* Título principal */
    h1 {
        color: #00BFFF !important;
    }

    /* Fundo dos indicadores */
    [data-testid="stMetric"] {
        background-color: #1E293B;
        padding: 20px;
        border-radius: 12px;
    }

    /* Valores dos indicadores */
    [data-testid="stMetricValue"] {
        color: #38BDF8 !important;
        font-size: 32px;
        font-weight: bold;
    }

    /* Títulos dos indicadores */
    [data-testid="stMetricLabel"] {
        color: #FFFFFF !important;
    }

</style>
""", unsafe_allow_html=True)

# =====================================
# PALETA DE CORES DOS GRÁFICOS
# =====================================

cores = [
    "#0068C9",
    "#FF4B4B",
    "#29B09D",
    "#FACA2B",
    "#803DF5",
    "#FF8700"
]

# =====================================
# BARRA LATERAL
# =====================================

st.sidebar.title("UNISENAI")

st.sidebar.subheader("Pós-graduação")

st.sidebar.write("Data Science e Big Data na Indústria")

st.sidebar.divider()

st.sidebar.subheader("Disciplina")

st.sidebar.write("Python para Data Science")

st.sidebar.write("Aluno: Rafael Araujo Abreu")

st.sidebar.write("Data: 12/12/2026")

st.sidebar.divider()

st.sidebar.subheader("Tecnologias utilizadas")

st.sidebar.markdown("""
- Python
- Pandas
- Plotly
- Streamlit
- Scikit-learn
""")

# =====================================
# ÁREA PRINCIPAL
# =====================================

st.title("S&M Business Analytics")

st.subheader("Dashboard de análise de máquinas industriais")

st.markdown("""
Esta aplicação tem como objetivo realizar a análise de dados
operacionais de máquinas industriais, utilizando técnicas de
visualização de dados e aprendizado de máquina com o algoritmo K-Means.
""")

# =====================================
# CARREGAMENTO DA BASE DE DADOS
# =====================================

st.sidebar.divider()

st.sidebar.subheader("Configurações da análise")

arquivo = st.sidebar.file_uploader(
    "Selecione a base de dados",
    type=["csv", "json"]
)

if arquivo is not None:

    # =====================================
    # LEITURA DO ARQUIVO
    # =====================================

    try:

        if arquivo.name.lower().endswith(".csv"):

            df = pd.read_csv(arquivo)

        elif arquivo.name.lower().endswith(".json"):

            df = pd.read_json(arquivo)

    except Exception as erro:

        st.error(f"Erro ao carregar o arquivo: {erro}")

        st.stop()

    # =====================================
    # VALIDAÇÃO DA BASE DE DADOS
    # =====================================

    colunas_necessarias = [
        "maquina",
        "turno",
        "producao_unidades",
        "vibracao_mm_s",
        "corrente_a",
        "temperatura_c",
        "status"
    ]

    if not set(colunas_necessarias).issubset(df.columns):

        st.error("A base não possui as colunas necessárias.")

        st.write("Colunas esperadas:", colunas_necessarias)

        st.stop()

    if df.empty:

        st.error("A base de dados está vazia.")

        st.stop()

    colunas_numericas = [
        "producao_unidades",
        "vibracao_mm_s",
        "corrente_a",
        "temperatura_c"
    ]

    for coluna in colunas_numericas:

        df[coluna] = pd.to_numeric(
            df[coluna],
            errors="coerce"
        )

    # Verificar valores ausentes

    if df[colunas_necessarias].isnull().any().any():

        st.error("A base possui valores ausentes ou inválidos.")

        st.stop()

    # Preservar a base original

    df_original = df.copy()


    # =====================================
    # INFORMAÇÕES DO ARQUIVO
    # =====================================

    st.sidebar.success("Base carregada com sucesso!")

    st.sidebar.write(f"Arquivo: {arquivo.name}")

    st.sidebar.write(f"Registros: {len(df)}")

    st.sidebar.write(f"Colunas: {len(df.columns)}")

    st.sidebar.divider()

    X = df[["producao_unidades",
            "vibracao_mm_s",
            "corrente_a",
            "temperatura_c"]]

    quantidade_distinta = len(X.drop_duplicates())

    max_clusters = min(6, quantidade_distinta)

    if max_clusters < 2:

        st.error("Não existem dados distintos suficientes para o K-Means.")

        st.stop()

    k = st.sidebar.slider(
        "Número de clusters",
        min_value=2,
        max_value=max_clusters,
        value=min(3, max_clusters)
    )

    # df_mes = df[df["mes"] == mes]

    # =====================================
    # INDICADORES NA PARTE SUPERIOR
    # =====================================

    col1, col2, col3, col4, col5, col6 = st.columns(6)

    defeituosas = df[df["status"] == "Defeituosa"]["maquina"].nunique()


    col1.metric(
        "Quantidade total de máquinas",
        df["maquina"].nunique()
    )

    col2.metric(
        "Quantidade máquinas defeituosas",
        defeituosas 
    )

    col3.metric(
        "Percentual máquinas defeituosas",
        f"{(defeituosas / df['maquina'].nunique()) * 100:.2f}%"
    )

    col4.metric(
        "corrente média",
        f"{df['corrente_a'].mean():.2f}"
    )

    col5.metric(
        "vibracao_mm_s média",
        f"{df['vibracao_mm_s'].mean():.2f}"
    )

    col6.metric(
            "Temperatura média",
            df["temperatura_c"].mean()
    )

    # =====================================
    # MACHINE LEARNING - K-MEANS
    # =====================================

    st.divider()

    st.subheader("Agrupamento com K-Means")

    st.caption(
        "O agrupamento considera todos os registros "
        "da base de dados carregada."
    )

    # Selecionar atributos

    X = df[[ "producao_unidades",
            "vibracao_mm_s",
            "corrente_a",
            "temperatura_c"]]

    # Normalizar os dados

    scaler = StandardScaler()

    X_normalizado = scaler.fit_transform(X)

    # =====================================
    # MÉTODO DO COTOVELO
    # =====================================

    inercias = []

    limite_cotovelo = min(10, quantidade_distinta)

    for i in range(1, limite_cotovelo + 1):

        modelo_cotovelo = KMeans(
            n_clusters=i,
            random_state=42,
            n_init=10
        )

        modelo_cotovelo.fit(X_normalizado)

        inercias.append(modelo_cotovelo.inertia_)

    # Criar DataFrame do método do cotovelo

    df_cotovelo = pd.DataFrame({
        "clusters": range(1, limite_cotovelo + 1),
        "inercia": inercias
    })

    # Gerar gráfico do cotovelo

    fig_cotovelo = px.line(
        df_cotovelo,
        x="clusters",
        y="inercia",
        markers=True,
        color_discrete_sequence=cores,
        template="plotly_white",
        title="Método do cotovelo",
        labels={
            "clusters": "Número de clusters",
            "inercia": "Inércia"
        }
    )

    # Destacar o número de clusters selecionado

    fig_cotovelo.add_vline(
        x=k,
        line_dash="dash",
        line_color="red",
        annotation_text=f"K = {k}"
    )

    fig_cotovelo.update_xaxes(dtick=1)

    fig_cotovelo.update_layout(
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font_color="#31333F"
    )

    # =====================================
    # TREINAR O MODELO K-MEANS
    # =====================================

    modelo = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )

    # Identificar os clusters

    df["cluster"] = modelo.fit_predict(X_normalizado)

    df["cluster"] = df["cluster"].astype(str)

    # =====================================
    # GRÁFICO DE DISPERSÃO
    # =====================================

    fig = px.scatter(
    df,
    x="vibracao_mm_s",
    y="corrente_a",
    color="cluster",
    hover_data=["maquina", "status", "cluster"],
    color_discrete_sequence=cores,
    template="plotly_white",
    title=f"Agrupamento vibração e corrente - K = {k}",
    labels={
        "vibracao_mm_s": "Vibração (mm/s)",
        "corrente_a": "Corrente (A)",
        "cluster": "Cluster"
        }
    )

    fig.update_layout(
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font_color="#31333F"
    )

    fig.update_traces(
        marker=dict(size=8, opacity=0.7)
    )

    # Exibir gráficos lado a lado

    col3, col4 = st.columns(2)

    col3.plotly_chart(
        fig_cotovelo,
        theme=None
    )

    col4.plotly_chart(
        fig,
        theme=None
    )

    st.divider()
    
    st.subheader("Dashboard")

    # Distribuição das máquinas por status - Pizza 1

    status = df.groupby(
        "status",
        as_index=False
    )["maquina"].nunique()

    status.rename(
        columns={"maquina": "quantidade_maquinas"},
        inplace=True
    )

    fig_status_pizza = px.pie(
        status,
        names="status",
        values="quantidade_maquinas",
        color="status",
        color_discrete_sequence=cores,
        template="plotly_white",
        title="Distribuição das máquinas por status"
    )

    fig_status_pizza.update_traces(
        textinfo="label+percent+value"
    )

    fig_status_pizza.update_layout(
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font_color="#31333F"
    )

    # Produção total por turno - Barras 2

    Prod_por_turno_barras = df.groupby(
        "turno",
        as_index=False
    )["producao_unidades"].sum()

    fig_barras1 = px.bar(
        Prod_por_turno_barras,
        x="turno",
        y="producao_unidades",
        text_auto=True,
        color_discrete_sequence=["#0068C9"],
        template="plotly_white",
        title="Produção total por turno",
        labels={
            "turno": "Turno",
            "producao_unidades": "Produção (unidades)"
        }
    )

    fig_barras1.update_layout(
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font_color="#31333F",
        showlegend=False
    )

    fig_barras1.update_traces(
        textposition="outside"
    )

    # Quantidade de máquinas por turno e status - Barras agrupadas 3

    Qtd_maq_por_turno_status = df.groupby(
        ["turno", "status"],
        as_index=False
    )["maquina"].nunique()

    fig_barras2 = px.bar(
        Qtd_maq_por_turno_status,
        x="turno",
        y="maquina",
        color="status",
        barmode="group",
        text_auto=True,
        color_discrete_sequence=cores,
        template="plotly_white",
        title="Quantidade de máquinas por turno e status",
        labels={
            "turno": "Turno",
            "maquina": "Quantidade de máquinas",
            "status": "Status"
        }
    )

    fig_barras2.update_layout(
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font_color="#31333F"
    )

    fig_barras2.update_traces(
        textposition="outside"
    )

    # Relação entre vibração e temperatura por status - Dispersão 4

    fig_dispersao = px.scatter(
        df,
        x="vibracao_mm_s",
        y="temperatura_c",
        color="status",
        hover_data=["maquina", "status"],
        color_discrete_sequence=cores,
        template="plotly_white",
        title="Relação entre vibração e temperatura por status",
        labels={
            "vibracao_mm_s": "Vibração (mm/s)",
            "temperatura_c": "Temperatura (°C)",
            "status": "Status",
            "maquina": "Máquina"
        }
    )

    fig_dispersao.update_layout(
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font_color="#31333F"
    )

    fig_dispersao.update_traces(
        marker=dict(
            size=8,
            opacity=0.7
        )
    )

    # Relação entre vibração e temperatura por cluster - Dispersão 5

    fig_dispersao_cluster = px.scatter(
        df,
        x="vibracao_mm_s",
        y="temperatura_c",
        color="cluster",
        hover_data=["maquina", "status", "cluster"],
        color_discrete_sequence=cores,
        template="plotly_white",
        title="Relação entre vibração e temperatura por cluster",
        labels={
            "vibracao_mm_s": "Vibração (mm/s)",
            "temperatura_c": "Temperatura (°C)",
            "cluster": "Cluster",
            "maquina": "Máquina",
            "status": "Status"
        }
    )

    fig_dispersao_cluster.update_layout(
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font_color="#31333F"
    )

    fig_dispersao_cluster.update_traces(
        marker=dict(
            size=8,
            opacity=0.7
        )
    )

    # Quantidade de máquinas por cluster e status

    quantidade_maquinas_por_cluster = df.groupby(
        ["cluster", "status"],
        as_index=False
    ).agg(
        quantidade_maquinas=("maquina", "nunique")
    )

    fig_barras3 = px.bar(
        quantidade_maquinas_por_cluster,
        x="cluster",
        y="quantidade_maquinas",
        color="status",
        barmode="group",
        text_auto=True,
        color_discrete_map={
            "Defeituosa": "#FF4B4B",
            "Não defeituosa": "#29B09D"
        },
        template="plotly_white",
        title="Quantidade de máquinas por cluster e status",
        labels={
            "cluster": "Cluster",
            "quantidade_maquinas": "Quantidade de máquinas",
            "status": "Status da máquina"
        }
    )

    fig_barras3.update_layout(
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font_color="#31333F",
        xaxis_title="Cluster",
        yaxis_title="Quantidade de máquinas",
        legend_title="Status"
    )

    fig_barras3.update_traces(
        textposition="outside"
    )


    fig_barras3.update_traces(textposition="outside")

    col1, col2, col3, = st.columns(3)

    col1.plotly_chart(
        fig_status_pizza,
        theme=None,
        key="maquinas_por_status"
    )

    col2.plotly_chart(
        fig_barras1,
        theme=None,
        key="producao_por_turno"
    )

    col3.plotly_chart(
        fig_barras2,
        theme=None,
        key="qtd_maquinas_por_turno_status"
    )

    col4, col5, col6 = st.columns(3)

    col4.plotly_chart(
        fig_dispersao,
        theme=None,
        key="vibracao_temperatura_status"
    )

    col5.plotly_chart(
    fig_dispersao_cluster,
    theme=None,
    key="grafico_dispersao_cluster"
)

    col6.plotly_chart(
        fig_barras3,
        theme=None,
        key="qtd_maquinas_por_cluster_status"   
    )

    # =====================================
    # MÉDIAS DAS CARACTERÍSTICAS POR CLUSTER
    # =====================================

    st.divider()

    st.subheader("Características operacionais por cluster")

    media_clusters = df.groupby("cluster")[
        [
            "producao_unidades",
            "vibracao_mm_s",
            "corrente_a",
            "temperatura_c"
        ]
    ].mean().round(2).reset_index()

    media_clusters.rename(
        columns={
            "cluster": "Cluster",
            "producao_unidades": "Produção média",
            "vibracao_mm_s": "Vibração média (mm/s)",
            "corrente_a": "Corrente média (A)",
            "temperatura_c": "Temperatura média (°C)"
        },
        inplace=True
    )

    st.dataframe(
        media_clusters,
        use_container_width=True,
        hide_index=True
    )

    # =====================================
    # EXIBIR BASE DE DADOS
    # =====================================

    st.divider()

    with st.expander("Visualizar base de dados original"):

        st.dataframe(df_original)

    with st.expander("Visualizar resultados do agrupamento"):

        st.dataframe(df)

    # =====================================
    # EXPORTAR RESULTADOS DO K-MEANS
    # =====================================

    st.download_button(
        label="Baixar resultados do agrupamento",
        data=df.to_csv(index=False).encode("utf-8"),
        file_name="vendas_agrupadas.csv",
        mime="text/csv"
    )

else:

    st.info(
        "Selecione uma base de vendas CSV ou JSON "
        "na barra lateral para iniciar a análise."
    )


# =====================================
# RODAPÉ
# =====================================

st.divider()

st.caption(
    "Python para Data Science | UNISENAI | 2026"
)