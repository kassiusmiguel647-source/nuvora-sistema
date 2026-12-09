import streamlit as st
import pandas as pd
import os
import time
from datetime import datetime, timedelta

st.set_page_config(page_title="Nuvora | Enterprise ERP", page_icon="⬛", layout="wide")

# --- DESIGN SYSTEM PREMIUM (Nuvora) ---
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&family=JetBrains+Mono:wght@400&display=swap');
    .stApp { background: radial-gradient(circle at top right, #12161D, #090B10); font-family: 'Inter', sans-serif; }
    h1, h2, h3, h4 { font-family: 'Inter', sans-serif; color: #FFFFFF; letter-spacing: -0.03em; font-weight: 500; }
    p, span, label, .stMarkdown { color: #8A939F !important; font-weight: 300; }
    
    .stTextInput>div>div>input, .stNumberInput>div>div>input, .stSelectbox>div>div>div, .stDateInput>div>div>input {
        background-color: #0B0E14 !important; color: #FFFFFF !important; border: 1px solid #1E252F !important; border-radius: 8px !important;
    }
    .stButton>button {
        background-color: #FFFFFF !important; color: #090B10 !important; border-radius: 8px !important; border: none !important;
        font-weight: 600 !important; transition: all 0.3s ease !important; width: 100%;
    }
    .stButton>button:hover { background-color: #E2E8F0 !important; transform: translateY(-1px) !important; box-shadow: 0 4px 12px rgba(255,255,255,0.1) !important; }
    
    [data-testid="stSidebar"] { background-color: #0B0E14 !important; border-right: 1px solid #1E252F; }
    
    div[data-testid="metric-container"] { background-color: #0B0E14 !important; border: 1px solid #1E252F !important; padding: 20px !important; border-radius: 12px !important; }
    div[data-testid="metric-container"] label { color: #8A939F !important; text-transform: uppercase; font-size: 13px !important; letter-spacing: 0.05em; }
    div[data-testid="metric-container"] div { color: #FFFFFF !important; font-family: 'JetBrains Mono', monospace !important; font-size: 28px !important; }

    #MainMenu {visibility: hidden;} footer {visibility: hidden;} header {background: transparent !important;}
    
    [data-testid="collapsedControl"] {
        display: block !important; visibility: visible !important; color: #FFFFFF !important; background-color: #1E252F !important;
        border-radius: 50% !important; border: 1px solid #3A4555 !important; left: 10px !important; top: 10px !important; z-index: 999999 !important;
    }
    [data-testid="collapsedControl"]:hover { background-color: #FFFFFF !important; color: #0E1117 !important; }
    </style>
""", unsafe_allow_html=True)

# --- BANCO DE DADOS ---
ARQ_PRODUTOS = "nuvora_produtos_erp.csv"
ARQ_MOVIMENTACOES = "nuvora_movimentacoes_erp.csv"
ARQ_INVENTARIO = "nuvora_inventario_erp.csv"

@st.cache_data(ttl=0) 
def carregar_produtos():
    if os.path.exists(ARQ_PRODUTOS) and os.path.getsize(ARQ_PRODUTOS) > 0:
        return pd.read_csv(ARQ_PRODUTOS)
    return pd.DataFrame(columns=["ID", "SKU", "Produto", "Categoria", "Preco_Compra", "Preco_Venda", "Estoque_Atual", "Estoque_Minimo", "Lead_Time_Dias", "Lote", "Validade", "Ultima_Venda"])

@st.cache_data(ttl=0)
def carregar_movimentacoes():
    if os.path.exists(ARQ_MOVIMENTACOES) and os.path.getsize(ARQ_MOVIMENTACOES) > 0:
        return pd.read_csv(ARQ_MOVIMENTACOES)
    return pd.DataFrame(columns=["Data", "ID_Produto", "Produto", "Tipo", "Quantidade", "Valor_Unitario", "Total", "Observacao"])

@st.cache_data(ttl=0)
def carregar_inventario():
    if os.path.exists(ARQ_INVENTARIO) and os.path.getsize(ARQ_INVENTARIO) > 0:
        return pd.read_csv(ARQ_INVENTARIO)
    return pd.DataFrame(columns=["Data", "ID_Produto", "Produto", "Qtd_Sistema", "Qtd_Contada", "Diferenca"])

def salvar_dados(df_prod, df_mov, df_inv):
    df_prod.to_csv(ARQ_PRODUTOS, index=False)
    df_mov.to_csv(ARQ_MOVIMENTACOES, index=False)
    df_inv.to_csv(ARQ_INVENTARIO, index=False)
    st.cache_data.clear()

df_prod = carregar_produtos()
df_mov = carregar_movimentacoes()
df_inv = carregar_inventario()

# --- LOGIN ---
if 'logado' not in st.session_state: st.session_state['logado'] = False

if not st.session_state['logado']:
    st.write("<br><br><br><br>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns([1, 1.2, 1])
    with col2:
        st.markdown("""<div style="background-color: #0B0E14; border: 1px solid #1E252F; padding: 40px; border-radius: 16px;">
                       <h1 style="margin-bottom: 0;">Nuvora<span style="color:#8A939F;">.</span></h1>
                       <p style="margin-top: 5px; font-size: 14px;">Enterprise Resource Planning.</p></div><br>""", unsafe_allow_html=True)
        usuario = st.text_input("Usuário", placeholder="admin")
        senha = st.text_input("Senha", type="password", placeholder="••••••••")
        if st.button("Acessar Sistema"):
            if usuario == "admin" and senha == "nuvora123":
                st.session_state['logado'] = True
                st.rerun()
            else: st.error("Credenciais inválidas.")

else:
    with st.sidebar:
        st.markdown("<h2 style='margin-bottom:0;'>Nuvora<span style='color:#8A939F;'>.</span></h2>", unsafe_allow_html=True)
        st.markdown("<p style='font-size:12px;'>Módulo Corporativo</p>", unsafe_allow_html=True)
        st.divider()
        menu = st.radio("Navegação", ["Dashboard Executivo", "Catálogo & Curva ABC", "Movimentações", "Inventário Cíclico", "Histórico"])
        st.divider()
        if st.button("Sair do Sistema"):
            st.session_state['logado'] = False
            st.rerun()

    # --- PÁGINA 1: DASHBOARD EXECUTIVO ---
    if menu == "Dashboard Executivo":
        st.title("Dashboard Executivo")
        
        if not df_prod.empty:
            df_prod['Preco_Compra'] = pd.to_numeric(df_prod['Preco_Compra'], errors='coerce').fillna(0)
            df_prod['Preco_Venda'] = pd.to_numeric(df_prod['Preco_Venda'], errors='coerce').fillna(0)
            df_prod['Estoque_Atual'] = pd.to_numeric(df_prod['Estoque_Atual'], errors='coerce').fillna(0)
            
            valor_estoque_custo = (df_prod['Preco_Compra'] * df_prod['Estoque_Atual']).sum()
            valor_estoque_venda = (df_prod['Preco_Venda'] * df_prod['Estoque_Atual']).sum()
            
            if valor_estoque_custo > 0:
                margem_geral = ((valor_estoque_venda - valor_estoque_custo) / valor_estoque_custo) * 100
            else:
                margem_geral = 0
            
            alertas_compra = 0
            for idx, row in df_prod.iterrows():
                vendas_prod = df_mov[(df_mov['ID_Produto'] == row['ID']) & (df_mov['Tipo'] == 'Venda')]
                if not vendas_prod.empty:
                    qtd_vendida = vendas_prod['Quantidade'].sum()
                    dias_ativo = (datetime.now() - pd.to_datetime(vendas_prod['Data'], format="%d/%m/%Y %H:%M").min()).days
                    media_diaria = qtd_vendida / max(dias_ativo, 1)
                    ponto_pedido = (media_diaria * row['Lead_Time_Dias']) + row['Estoque_Minimo']
                    if row['Estoque_Atual'] <= ponto_pedido:
                        alertas_compra += 1
                else:
                    if row['Estoque_Atual'] <= row['Estoque_Minimo']:
                        alertas_compra += 1
            
            alertas_validade = 0
            hoje = datetime.now().date()
            for idx, row in df_prod.iterrows():
                if pd.notna(row['Validade']) and row['Validade'] != "":
                    try:
                        dt_val = datetime.strptime(row['Validade'], "%Y-%m-%d").date()
                        if (dt_val - hoje).days <= 30:
                            alertas_validade += 1
                    except: pass

            if not df_mov.empty:
                faturamento = df_mov[df_mov['Tipo'] == 'Venda']['Total'].sum()
                perdas_valor = df_mov[df_mov['Tipo'] == 'Perda']['Total'].sum()
            else:
                faturamento = 0
                perdas_valor = 0
                
            percentual_perda = (perdas_valor / faturamento) * 100 if faturamento > 0 else 0
        else:
            valor_estoque_custo = valor_estoque_venda = alertas_compra = alertas_validade = faturamento = perdas_valor = percentual_perda = margem_geral = 0

        col1, col2, col3, col4 = st.columns(4)
        
        col1.metric("Capital em Estoque", f"R$ {valor_estoque_custo:.2f}", f"Margem de {margem_geral:.1f}%")
        col2.metric("Faturamento (Vendas)", f"R$ {faturamento:.2f}")
        
        if alertas_compra > 0:
            percentual_alerta = (alertas_compra / len(df_prod)) * 100 if len(df_prod) > 0 else 0
            col3.markdown(f"""<div style="background-color: #2D1A1A; border: 1px solid #E53E3E; padding: 20px; border-radius: 12px;">
                              <p style="color: #E53E3E !important; font-size: 13px; text-transform: uppercase; margin: 0;">Comprar Urgente</p>
                              <h2 style="color: #E53E3E; margin: 0; font-size: 28px;">{alertas_compra} Itens</h2>
                              <p style="color: #E53E3E !important; font-size: 12px; margin: 0;">{percentual_alerta:.1f}% do catálogo</p>
                              </div>""", unsafe_allow_html=True)
        else:
            col3.metric("Ponto de Pedido", "Tudo OK 🟢", "Estoque saudável")
            
        if alertas_validade > 0:
            col4.markdown(f"""<div style="background-color: #2D1A1A; border: 1px solid #DD6B20; padding: 20px; border-radius: 12px;">
                              <p style="color: #DD6B20 !important; font-size: 13px; text-transform: uppercase; margin: 0;">Vence em 30 dias</p>
                              <h2 style="color: #DD6B20; margin: 0; font-size: 28px;">{alertas_validade} Lotes</h2>
                              </div>""", unsafe_allow_html=True)
        else:
            col4.metric("Validade", "Tudo OK 🟢", "Sem riscos")

        st.write("<br>", unsafe_allow_html=True)
        
        col5, col6, col7 = st.columns(3)
        col5.metric("Prejuízo com Perdas", f"R$ {perdas_valor:.2f}", f"{percentual_perda:.1f}% do faturamento", delta_color="inverse")
        
        if not df_mov.empty:
            df_vendas = df_mov[df_mov['Tipo'] == 'Venda']
            if not df_vendas.empty:
                top_vendas = df_vendas.groupby('Produto')['Total'].sum().nlargest(3)
                with col6:
                    st.write("**Top 3 Produtos (R$)**")
                    st.dataframe(top_vendas, use_container_width=True)

    # --- PÁGINA 2: CATÁLOGO & CURVA ABC ---
    elif menu == "Catálogo & Curva ABC":
        st.title("Catálogo de Produtos")
        
        tab1, tab2 = st.tabs(["Cadastrar Novo", "Análise Curva ABC"])
        
        with tab1:
            with st.form("form_produto"):
                col1, col2, col3 = st.columns(3)
                with col1:
                    nome = st.text_input("Nome do Produto")
                    sku = st.text_input("Código de Barras / SKU")
                    categoria = st.text_input("Categoria (Ex: Bebidas, Roupas)")
                with col2:
                    preco_compra = st.number_input("Preço de Compra (R$)", min_value=0.0, format="%.2f")
                    preco_venda = st.number_input("Preço de Venda (R$)", min_value=0.0, format="%.2f")
                with col3:
                    lead_time = st.number_input("Dias para o fornecedor entregar", min_value=1, value=5)
                    lote = st.text_input("Lote (Opcional)")
                    validade = st.date_input("Data de Validade (Opcional)", value=None)
                
                min_estoque = st.number_input("Estoque Mínimo de Segurança", min_value=1, step=1)
                
                if st.form_submit_button("Cadastrar Produto"):
                    if nome:
                        novo_id = len(df_prod) + 1
                        val_str = validade.strftime("%Y-%m-%d") if validade else ""
                        novo = pd.DataFrame([{"ID": novo_id, "SKU": sku, "Produto": nome, "Categoria": categoria, "Preco_Compra": preco_compra, "Preco_Venda": preco_venda, "Estoque_Atual": 0, "Estoque_Minimo": min_estoque, "Lead_Time_Dias": lead_time, "Lote": lote, "Validade": val_str, "Ultima_Venda": ""}])
                        df_prod = pd.concat([df_prod, novo], ignore_index=True)
                        salvar_dados(df_prod, df_mov, df_inv)
                        st.success("Produto cadastrado!")
                        st.rerun()

        with tab2:
            st.subheader("Análise Curva ABC (Os mais vendidos)")
            if not df_mov.empty:
                vendas = df_mov[df_mov['Tipo'] == 'Venda'].groupby('Produto')['Total'].sum().reset_index()
                vendas = vendas.sort_values(by='Total', ascending=False)
                
                if not vendas.empty:
                    total_fat = vendas['Total'].sum()
                    vendas['% Faturamento'] = (vendas['Total'] / total_fat) * 100
                    vendas['% Acumulado'] = vendas['% Faturamento'].cumsum()
                    
                    def classificar(row):
                        if row['% Acumulado'] <= 80: return 'A (Alto Giro)'
                        elif row['% Acumulado'] <= 95: return 'B (Médio Giro)'
                        else: return 'C (Baixo Giro)'
                    
                    vendas['Classe'] = vendas.apply(classificar, axis=1)
                    st.dataframe(vendas, use_container_width=True)
                    st.bar_chart(vendas.set_index('Produto')['Total'])
                else:
                    st.info("Nenhuma venda registrada ainda.")
            else:
                st.info("Nenhuma venda registrada.")

    # --- PÁGINA 3: MOVIMENTAÇÕES ---
    elif menu == "Movimentações":
        st.title("Movimentar Estoque")
        
        tab_compra, tab_venda, tab_perda = st.tabs(["🛒 Comprar (Entrada)", "💰 Vender (Saída)", "⚠️ Registrar Perda"])
        
        if df_prod.empty:
            st.warning("Cadastre um produto primeiro.")
        else:
            with tab_compra:
                with st.form("form_compra"):
                    opcoes = [f"{row['ID']} - {row['Produto']}" for index, row in df_prod.iterrows()]
                    prod_sel = st.selectbox("Produto", opcoes, key="c_prod")
                    col1, col2 = st.columns(2)
                    qtd = col1.number_input("Quantidade", min_value=1, step=1, key="c_qtd")
                    val_unit = col2.number_input("Valor Pago (cada)", min_value=0.0, format="%.2f", key="c_val")
                    obs = st.text_input("Fornecedor / NF", key="c_obs")
                    
                    if st.form_submit_button("Confirmar Compra"):
                        id_prod = int(prod_sel.split(" - ")[0])
                        idx = df_prod[df_prod['ID'] == id_prod].index[0]
                        df_prod.loc[idx, 'Estoque_Atual'] += qtd
                        df_prod.loc[idx, 'Preco_Compra'] = val_unit
                        
                        nova_mov = pd.DataFrame([{"Data": datetime.now().strftime("%d/%m/%Y %H:%M"), "ID_Produto": id_prod, "Produto": df_prod.loc[idx, 'Produto'], "Tipo": "Entrada", "Quantidade": qtd, "Valor_Unitario": val_unit, "Total": qtd*val_unit, "Observacao": obs}])
                        df_mov = pd.concat([df_mov, nova_mov], ignore_index=True)
                        salvar_dados(df_prod, df_mov, df_inv)
                        st.success("Compra registrada!")
                        time.sleep(1); st.rerun()

            with tab_venda:
                with st.form("form_venda"):
                    opcoes = [f"{row['ID']} - {row['Produto']}" for index, row in df_prod.iterrows()]
                    prod_sel = st.selectbox("Produto", opcoes, key="v_prod")
                    
                    id_prod = int(prod_sel.split(" - ")[0])
                    idx = df_prod[df_prod['ID'] == id_prod].index[0]
                    st.info(f"Estoque atual: {df_prod.loc[idx, 'Estoque_Atual']} un.")
                    
                    col1, col2 = st.columns(2)
                    qtd = col1.number_input("Quantidade", min_value=1, step=1, key="v_qtd")
                    val_unit = col2.number_input("Valor da Venda (cada)", value=float(df_prod.loc[idx, 'Preco_Venda']), min_value=0.0, format="%.2f", key="v_val")
                    obs = st.text_input("Nome do Cliente", key="v_obs")
                    
                    if st.form_submit_button("Confirmar Venda"):
                        if qtd > df_prod.loc[idx, 'Estoque_Atual']:
                            st.error("Estoque insuficiente!")
                        else:
                            df_prod.loc[idx, 'Estoque_Atual'] -= qtd
                            df_prod.loc[idx, 'Ultima_Venda'] = datetime.now().strftime("%Y-%m-%d")
                            
                            nova_mov = pd.DataFrame([{"Data": datetime.now().strftime("%d/%m/%Y %H:%M"), "ID_Produto": id_prod, "Produto": df_prod.loc[idx, 'Produto'], "Tipo": "Venda", "Quantidade": qtd, "Valor_Unitario": val_unit, "Total": qtd*val_unit, "Observacao": obs}])
                            df_mov = pd.concat([df_mov, nova_mov], ignore_index=True)
                            salvar_dados(df_prod, df_mov, df_inv)
                            st.success(f"Venda de R$ {qtd*val_unit:.2f} registrada!")
                            time.sleep(1); st.rerun()

            with tab_perda:
                with st.form("form_perda"):
                    opcoes = [f"{row['ID']} - {row['Produto']}" for index, row in df_prod.iterrows()]
                    prod_sel = st.selectbox("Produto", opcoes, key="p_prod")
                    col1, col2 = st.columns(2)
                    qtd = col1.number_input("Quantidade Perdida", min_value=1, step=1, key="p_qtd")
                    val_unit = col2.number_input("Valor de Custo (cada)", min_value=0.0, format="%.2f", key="p_val")
                    obs = st.text_input("Motivo", placeholder="Quebrou, venceu, etc.", key="p_obs")
                    
                    if st.form_submit_button("Confirmar Perda"):
                        id_prod = int(prod_sel.split(" - ")[0])
                        idx = df_prod[df_prod['ID'] == id_prod].index[0]
                        if qtd > df_prod.loc[idx, 'Estoque_Atual']:
                            st.error("Estoque insuficiente!")
                        else:
                            df_prod.loc[idx, 'Estoque_Atual'] -= qtd
                            nova_mov = pd.DataFrame([{"Data": datetime.now().strftime("%d/%m/%Y %H:%M"), "ID_Produto": id_prod, "Produto": df_prod.loc[idx, 'Produto'], "Tipo": "Perda", "Quantidade": qtd, "Valor_Unitario": val_unit, "Total": qtd*val_unit, "Observacao": obs}])
                            df_mov = pd.concat([df_mov, nova_mov], ignore_index=True)
                            salvar_dados(df_prod, df_mov, df_inv)
                            st.warning("Perda registrada.")
                            time.sleep(1); st.rerun()

    # --- PÁGINA 4: INVENTÁRIO CÍCLICO ---
    elif menu == "Inventário Cíclico":
        st.title("Inventário Cíclico (Conferência)")
        st.markdown("<p style='color: #8A939F;'>Conte os produtos na prateleira e veja se o sistema está correto.</p>", unsafe_allow_html=True)
        
        if df_prod.empty:
            st.warning("Nenhum produto cadastrado.")
        else:
            with st.form("form_inventario"):
                opcoes = [f"{row['ID']} - {row['Produto']}" for index, row in df_prod.iterrows()]
                prod_sel = st.selectbox("Produto para contar", opcoes)
                
                id_prod = int(prod_sel.split(" - ")[0])
                idx = df_prod[df_prod['ID'] == id_prod].index[0]
                nome_prod = df_prod.loc[idx, 'Produto']
                qtd_sistema = df_prod.loc[idx, 'Estoque_Atual']
                
                st.info(f"O sistema diz que tem **{qtd_sistema}** unidades.")
                qtd_contada = st.number_input("Quantidade real contada na prateleira:", min_value=0, step=1)
                
                if st.form_submit_button("Finalizar Contagem"):
                    diferenca = qtd_contada - qtd_sistema
                    if diferenca != 0:
                        df_prod.loc[idx, 'Estoque_Atual'] = qtd_contada
                        
                        nova_inv = pd.DataFrame([{"Data": datetime.now().strftime("%d/%m/%Y %H:%M"), "ID_Produto": id_prod, "Produto": nome_prod, "Qtd_Sistema": qtd_sistema, "Qtd_Contada": qtd_contada, "Diferenca": diferenca}])
                        df_inv = pd.concat([df_inv, nova_inv], ignore_index=True)
                        salvar_dados(df_prod, df_mov, df_inv)
                        
                        if diferenca < 0:
                            st.error(f"Quebra de estoque! Faltavam {abs(diferenca)} unidades. Estoque ajustado.")
                        else:
                            st.success(f"Sobra de {diferenca} unidades. Estoque ajustado.")
                    else:
                        st.success("Perfeito! O sistema está 100% correto.")
                    time.sleep(2); st.rerun()

            if not df_inv.empty:
                st.divider()
                st.subheader("Histórico de Divergências")
                st.dataframe(df_inv.iloc[::-1], use_container_width=True)

    # --- PÁGINA 5: HISTÓRICO GERAL ---
    elif menu == "Histórico":
        st.title("Histórico de Movimentações")
        
        if not df_mov.empty:
            st.subheader("Produtos Encalhados (Sem venda há mais de 60 dias)")
            hoje = datetime.now().date()
            parados = []
            for idx, row in df_prod.iterrows():
                if row['Ultima_Venda'] == "" or pd.isna(row['Ultima_Venda']):
                    parados.append(f"{row['Produto']} (Nunca vendido)")
                else:
                    try:
                        dt_uv = datetime.strptime(row['Ultima_Venda'], "%Y-%m-%d").date()
                        dias = (hoje - dt_uv).days
                        if dias > 60:
                            parados.append(f"{row['Produto']} (Parado há {dias} dias)")
                    except: pass
            
            if parados:
                for p in parados:
                    st.warning(p)
            else:
                st.success("Nenhum produto encalhado. Ótimo giro!")
            
            st.divider()
            st.subheader("Extrato Completo")
            df_exibir = df_mov.iloc[::-1]
            st.dataframe(df_exibir, use_container_width=True)
        else:
            st.info("Nenhuma movimentação registrada.")