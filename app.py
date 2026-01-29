"""
🧮 Calculadora de Capacity Planning - Equipe de Onboarding

Estrutura da equipe:
- CSM: Coordena a jornada do cliente
- Especialistas: Dão treinamentos por área (Folha, Fiscal, Contábil, Gestão Escritório)

Deploy: Streamlit Cloud
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import math


# =============================================================================
# 📊 Configuração da Página
# =============================================================================
st.set_page_config(
    page_title="Capacity Planning - Equipe Onboarding",
    page_icon="🧮",
    layout="wide"
)

st.title("🧮 Capacity Planning - Equipe de Onboarding")
st.markdown("""
**Estrutura:**
- 👔 **CSM**: Coordena a jornada do cliente (alinhamento, acompanhamento)
- 👨‍🏫 **Especialistas**: Dão treinamentos por área (Folha, Fiscal, Contábil, Gestão Escritório)
""")


# =============================================================================
# 📥 Sidebar - Parâmetros Gerais
# =============================================================================
st.sidebar.header("📥 Volume de Clientes")

clientes_entrantes = st.sidebar.number_input(
    "Clientes entrantes/mês",
    min_value=1,
    max_value=500,
    value=86,
    help="Total de novos clientes por mês"
)

ticket_medio = st.sidebar.number_input(
    "💰 Ticket Médio Mensal (R$)",
    min_value=100.0,
    max_value=50000.0,
    value=1500.0,
    step=100.0,
    help="Valor médio que cada cliente paga por mês"
)

st.sidebar.markdown("---")
st.sidebar.header("⏱️ Parâmetros de Tempo")

dias_uteis = st.sidebar.number_input(
    "Dias úteis/mês",
    min_value=15,
    max_value=25,
    value=22
)

taxa_noshow = st.sidebar.slider(
    "Taxa de No-show (%)",
    min_value=0,
    max_value=30,
    value=12
)

calls_por_dia = st.sidebar.number_input(
    "Calls por dia (por pessoa)",
    min_value=1,
    max_value=10,
    value=5
)

duracao_call = st.sidebar.slider(
    "Duração média da call (horas)",
    min_value=0.5,
    max_value=2.0,
    value=1.0,
    step=0.25
)


# =============================================================================
# 📋 Configuração por Especialidade
# =============================================================================
st.markdown("---")
st.subheader("📋 Configuração da Jornada por Especialidade")

st.markdown("""
Configure quantas horas de treinamento cada cliente precisa por área.
O CSM coordena todas as áreas, os especialistas dão os treinamentos.
""")

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.markdown("**👔 CSM**")
    horas_csm = st.number_input(
        "Horas/cliente",
        min_value=0.5,
        max_value=10.0,
        value=2.5,
        step=0.5,
        key="csm",
        help="Alinhamento, kickoff, acompanhamento"
    )
    salario_csm = st.number_input(
        "Salário (R$)",
        min_value=1000.0,
        max_value=15000.0,
        value=4500.0,
        step=100.0,
        key="sal_csm"
    )

with col2:
    st.markdown("**📊 Fiscal**")
    horas_fiscal = st.number_input(
        "Horas/cliente",
        min_value=0.0,
        max_value=20.0,
        value=3.0,
        step=0.5,
        key="fiscal"
    )
    salario_fiscal = st.number_input(
        "Salário (R$)",
        min_value=1000.0,
        max_value=15000.0,
        value=3500.0,
        step=100.0,
        key="sal_fiscal"
    )

with col3:
    st.markdown("**💰 Folha**")
    horas_folha = st.number_input(
        "Horas/cliente",
        min_value=0.0,
        max_value=20.0,
        value=4.0,
        step=0.5,
        key="folha"
    )
    salario_folha = st.number_input(
        "Salário (R$)",
        min_value=1000.0,
        max_value=15000.0,
        value=3500.0,
        step=100.0,
        key="sal_folha"
    )

with col4:
    st.markdown("**📚 Contábil**")
    horas_contabil = st.number_input(
        "Horas/cliente",
        min_value=0.0,
        max_value=20.0,
        value=2.5,
        step=0.5,
        key="contabil"
    )
    salario_contabil = st.number_input(
        "Salário (R$)",
        min_value=1000.0,
        max_value=15000.0,
        value=3500.0,
        step=100.0,
        key="sal_contabil"
    )

with col5:
    st.markdown("**🏢 Gestão Escritório**")
    usar_gestao = st.checkbox("Usar este módulo", value=True, key="usar_gestao", 
                               help="Desmarque se o cliente não tem este produto")
    
    if usar_gestao:
        horas_gestao = st.number_input(
            "Horas/cliente",
            min_value=0.0,
            max_value=20.0,
            value=1.0,
            step=0.5,
            key="gestao"
        )
        salario_gestao = st.number_input(
            "Salário (R$)",
            min_value=1000.0,
            max_value=15000.0,
            value=3500.0,
            step=100.0,
            key="sal_gestao"
        )
    else:
        horas_gestao = 0.0
        salario_gestao = 0.0
        st.info("Módulo desativado")


# =============================================================================
# 🧮 Cálculos
# =============================================================================

# Capacidade por pessoa (calls efetivas por mês)
calls_brutas = calls_por_dia * dias_uteis
calls_efetivas = calls_brutas * (1 - taxa_noshow / 100)
horas_disponiveis = calls_efetivas * duracao_call

# Função para calcular pessoas necessárias
def calcular_pessoas(horas_por_cliente, clientes):
    if horas_por_cliente == 0:
        return 0
    horas_totais = clientes * horas_por_cliente
    pessoas = horas_totais / horas_disponiveis
    return pessoas

# Cálculo por área
areas = {
    'CSM': {'horas': horas_csm, 'salario': salario_csm, 'cor': '#FF6B6B'},
    'Fiscal': {'horas': horas_fiscal, 'salario': salario_fiscal, 'cor': '#4ECDC4'},
    'Folha': {'horas': horas_folha, 'salario': salario_folha, 'cor': '#45B7D1'},
    'Contábil': {'horas': horas_contabil, 'salario': salario_contabil, 'cor': '#96CEB4'},
}

# Adiciona Gestão Escritório apenas se estiver ativo
if usar_gestao and horas_gestao > 0:
    areas['Gestão Escritório'] = {'horas': horas_gestao, 'salario': salario_gestao, 'cor': '#FFEAA7'}

resultados = []
for area, config in areas.items():
    pessoas_calc = calcular_pessoas(config['horas'], clientes_entrantes)
    pessoas_real = math.ceil(pessoas_calc) if pessoas_calc > 0 else 0
    custo = pessoas_real * config['salario']
    
    resultados.append({
        'Área': area,
        'Horas/Cliente': config['horas'],
        'Horas Totais': clientes_entrantes * config['horas'],
        'Pessoas (calc)': pessoas_calc,
        'Pessoas (real)': pessoas_real,
        'Salário Unit.': config['salario'],
        'Custo Mensal': custo,
        'Cor': config['cor']
    })

df_resultados = pd.DataFrame(resultados)

# Totais
total_pessoas = df_resultados['Pessoas (real)'].sum()
total_custo = df_resultados['Custo Mensal'].sum()
total_horas_cliente = df_resultados['Horas/Cliente'].sum()

# Receita e lucro
receita_mensal = clientes_entrantes * ticket_medio
lucro = receita_mensal - total_custo
lucro_pct = (lucro / receita_mensal * 100) if receita_mensal > 0 else 0


# =============================================================================
# 📊 Dashboard Principal
# =============================================================================
st.markdown("---")
st.subheader("📊 Resultado do Dimensionamento")

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.metric(
        label="👥 Total Equipe",
        value=f"{total_pessoas:.0f} pessoas",
        delta=None
    )

with col2:
    st.metric(
        label="💸 Custo Equipe/mês",
        value=f"R$ {total_custo:,.0f}",
        delta=None
    )

with col3:
    st.metric(
        label="💰 Receita Clientes/mês",
        value=f"R$ {receita_mensal:,.0f}",
        delta=f"{clientes_entrantes} clientes × R$ {ticket_medio:,.0f}"
    )

with col4:
    delta_color = "normal" if lucro >= 0 else "inverse"
    st.metric(
        label="📈 Lucro Mensal",
        value=f"R$ {lucro:,.0f}",
        delta=f"{lucro_pct:.1f}%",
        delta_color=delta_color
    )

with col5:
    custo_por_cliente = total_custo / clientes_entrantes if clientes_entrantes > 0 else 0
    st.metric(
        label="💵 Custo/Cliente",
        value=f"R$ {custo_por_cliente:,.0f}",
        delta=f"{total_horas_cliente:.1f}h de jornada"
    )


# =============================================================================
# 📊 Gráficos
# =============================================================================
st.markdown("---")

col_left, col_right = st.columns(2)

with col_left:
    st.subheader("👥 Equipe por Área")
    
    fig_pessoas = px.bar(
        df_resultados,
        x='Área',
        y='Pessoas (real)',
        color='Área',
        color_discrete_map={row['Área']: row['Cor'] for _, row in df_resultados.iterrows()},
        text='Pessoas (real)'
    )
    fig_pessoas.update_traces(textposition='outside')
    fig_pessoas.update_layout(showlegend=False, height=400)
    st.plotly_chart(fig_pessoas, use_container_width=True)

with col_right:
    st.subheader("💰 Custo por Área")
    
    fig_custo = px.pie(
        df_resultados[df_resultados['Custo Mensal'] > 0],
        values='Custo Mensal',
        names='Área',
        color='Área',
        color_discrete_map={row['Área']: row['Cor'] for _, row in df_resultados.iterrows()},
        hole=0.4
    )
    fig_custo.update_layout(height=400)
    st.plotly_chart(fig_custo, use_container_width=True)


# =============================================================================
# 📋 Tabela Detalhada
# =============================================================================
st.markdown("---")
st.subheader("📋 Detalhamento por Área")

df_display = df_resultados[['Área', 'Horas/Cliente', 'Horas Totais', 'Pessoas (calc)', 'Pessoas (real)', 'Salário Unit.', 'Custo Mensal']].copy()

st.dataframe(
    df_display.style.format({
        'Horas/Cliente': '{:.1f}h',
        'Horas Totais': '{:.0f}h',
        'Pessoas (calc)': '{:.2f}',
        'Pessoas (real)': '{:.0f}',
        'Salário Unit.': 'R$ {:,.2f}',
        'Custo Mensal': 'R$ {:,.2f}'
    }),
    use_container_width=True
)

# Linha de total
st.markdown(f"""
| **TOTAL** | **{total_horas_cliente:.1f}h** | **{df_resultados['Horas Totais'].sum():.0f}h** | **{df_resultados['Pessoas (calc)'].sum():.2f}** | **{total_pessoas:.0f}** | - | **R$ {total_custo:,.2f}** |
""")


# =============================================================================
# 📈 Análise de Viabilidade (Receita x Custo)
# =============================================================================
st.markdown("---")
st.subheader("📈 Análise de Viabilidade: Receita x Custo")

col_v1, col_v2 = st.columns(2)

with col_v1:
    # Gráfico de barras comparando receita e custo
    fig_viab = go.Figure()
    
    fig_viab.add_trace(go.Bar(
        name='Receita',
        x=['Mensal'],
        y=[receita_mensal],
        marker_color='#2ECC71',
        text=[f'R$ {receita_mensal:,.0f}'],
        textposition='outside'
    ))
    
    fig_viab.add_trace(go.Bar(
        name='Custo Equipe',
        x=['Mensal'],
        y=[total_custo],
        marker_color='#E74C3C',
        text=[f'R$ {total_custo:,.0f}'],
        textposition='outside'
    ))
    
    fig_viab.update_layout(
        title='Receita vs Custo da Equipe',
        barmode='group',
        height=400
    )
    st.plotly_chart(fig_viab, use_container_width=True)

with col_v2:
    # Gauge de lucro
    fig_gauge = go.Figure(go.Indicator(
        mode="gauge+number+delta",
        value=lucro_pct,
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': "Lucro (%)"},
        number={'suffix': '%'},
        gauge={
            'axis': {'range': [-50, 100]},
            'bar': {'color': "#2ECC71" if lucro_pct >= 0 else "#E74C3C"},
            'steps': [
                {'range': [-50, 0], 'color': "#FADBD8"},
                {'range': [0, 30], 'color': "#FCF3CF"},
                {'range': [30, 100], 'color': "#D5F5E3"}
            ],
            'threshold': {
                'line': {'color': "black", 'width': 4},
                'thickness': 0.75,
                'value': lucro_pct
            }
        }
    ))
    fig_gauge.update_layout(height=400)
    st.plotly_chart(fig_gauge, use_container_width=True)


# =============================================================================
# 📈 Simulação: Ponto de Equilíbrio
# =============================================================================
st.markdown("---")
st.subheader("📈 Simulação: Quantos clientes preciso para pagar a equipe?")

# Calcula ponto de equilíbrio
if ticket_medio > 0:
    clientes_equilibrio = total_custo / ticket_medio
else:
    clientes_equilibrio = 0

# Gera cenários
cenarios = []
for clientes in range(10, 201, 10):
    custo_cenario = 0
    for area, config in areas.items():
        pessoas = math.ceil(calcular_pessoas(config['horas'], clientes))
        custo_cenario += pessoas * config['salario']
    
    receita_cenario = clientes * ticket_medio
    lucro_cenario = receita_cenario - custo_cenario
    
    cenarios.append({
        'Clientes': clientes,
        'Receita': receita_cenario,
        'Custo': custo_cenario,
        'Lucro': lucro_cenario,
        'Lucro %': (lucro_cenario / receita_cenario * 100) if receita_cenario > 0 else 0
    })

df_cenarios = pd.DataFrame(cenarios)

fig_cenarios = go.Figure()

fig_cenarios.add_trace(go.Scatter(
    x=df_cenarios['Clientes'],
    y=df_cenarios['Receita'],
    mode='lines',
    name='Receita',
    line=dict(color='#2ECC71', width=3)
))

fig_cenarios.add_trace(go.Scatter(
    x=df_cenarios['Clientes'],
    y=df_cenarios['Custo'],
    mode='lines',
    name='Custo Equipe',
    line=dict(color='#E74C3C', width=3)
))

# Linha do ponto de equilíbrio
fig_cenarios.add_vline(
    x=clientes_equilibrio,
    line_dash="dash",
    line_color="orange",
    annotation_text=f"Equilíbrio: {clientes_equilibrio:.0f} clientes"
)

# Marca posição atual
fig_cenarios.add_vline(
    x=clientes_entrantes,
    line_dash="dot",
    line_color="blue",
    annotation_text=f"Atual: {clientes_entrantes} clientes"
)

fig_cenarios.update_layout(
    title='Ponto de Equilíbrio: Receita vs Custo',
    xaxis_title='Número de Clientes',
    yaxis_title='Valor (R$)',
    height=400
)

st.plotly_chart(fig_cenarios, use_container_width=True)

st.info(f"""
**📌 Ponto de Equilíbrio:** Com ticket médio de **R$ {ticket_medio:,.2f}**, você precisa de pelo menos 
**{clientes_equilibrio:.0f} clientes** para cobrir o custo da equipe de onboarding.

Atualmente com **{clientes_entrantes} clientes**, seu lucro é de **R$ {lucro:,.2f}** ({lucro_pct:.1f}%).
""")


# =============================================================================
# 🧠 Notas de Estudo
# =============================================================================
with st.expander("🧠 Notas de Estudo - Como funciona o cálculo"):
    gestao_texto = f"🏢Gestão Escritório ({horas_gestao}h)" if usar_gestao else "🏢Gestão Escritório (não contratado)"
    
    st.markdown(f"""
    ### Estrutura da Equipe de Onboarding
    
    ```
    Cliente Novo
         │
         ▼
    ┌─────────────────────────────────────────────────────────┐
    │                      👔 CSM                              │
    │         Coordena a jornada ({horas_csm}h/cliente)        │
    │                                                          │
    │    ┌──────────┬──────────┬──────────┬──────────┐        │
    │    │          │          │          │          │        │
    │    ▼          ▼          ▼          ▼          ▼        │
    │ 📊Fiscal  💰Folha  📚Contábil  {gestao_texto}          │
    │   {horas_fiscal}h       {horas_folha}h       {horas_contabil}h                                        │
    └─────────────────────────────────────────────────────────┘
    ```
    
    ### Fórmulas
    
    | Métrica | Fórmula | Resultado |
    |---------|---------|-----------|
    | Calls efetivas/mês | {calls_por_dia} × {dias_uteis} × (1 - {taxa_noshow}%) | **{calls_efetivas:.0f}** |
    | Horas disponíveis/pessoa | {calls_efetivas:.0f} × {duracao_call}h = **{horas_disponiveis:.0f}h** |
    | Pessoas por área | (Clientes × Horas/cliente) ÷ Horas disponíveis |
    | Ponto de equilíbrio | Custo Total ÷ Ticket Médio |
    
    ### Análise de Viabilidade
    
    - **Receita mensal**: {clientes_entrantes} clientes × R$ {ticket_medio:,.2f} = **R$ {receita_mensal:,.2f}**
    - **Custo equipe**: **R$ {total_custo:,.2f}**
    - **Lucro**: R$ {receita_mensal:,.2f} - R$ {total_custo:,.2f} = **R$ {lucro:,.2f}** ({lucro_pct:.1f}%)
    - **Custo por cliente**: R$ {total_custo:,.2f} ÷ {clientes_entrantes} = **R$ {custo_por_cliente:,.2f}**
    """)


# =============================================================================
# Footer
# =============================================================================
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: gray;'>
    🧮 Calculadora de Capacity Planning | Desenvolvido com Streamlit
</div>
""", unsafe_allow_html=True)
