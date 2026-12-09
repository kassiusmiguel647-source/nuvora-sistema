# Nuvora - Soluções Empresariais 🚀

A **Nuvora** é uma empresa de tecnologia focada em resolver os problemas reais de pequenos e médios comércios. 

Este repositório contém o código-fonte da nossa primeira solução: um **Sistema de Gestão de Estoque (ERP)**. O objetivo do software é acabar com a desorganização do inventário, evitar que o lojista fique sem mercadoria e impedir que ele perca dinheiro com produtos vencidos ou furtados.

## 📸 O Sistema na Prática

### 1. Controle de Acesso
![Login](fotos/login.png)
Tela de login para restringir o acesso ao sistema apenas para administradores e funcionários autorizados, garantindo a segurança dos dados do negócio.

### 2. Dashboard Executivo (Visão Inicial)
![Dashboard Zerado](fotos/dashboard.png)
O painel de controle inicial do sistema. Exibe o capital total investido no estoque, o faturamento acumulado e o status de alertas de validade e nível de estoque.

### 3. Cadastro de Produtos
![Catálogo Vazio](fotos/catalogo.png)
Formulário para registrar novos itens no inventário. Solicita dados essenciais para a gestão, como SKU (código de barras), preço de custo, preço de venda, lote e estoque mínimo de segurança.

### 4. Cadastro Preenchido
![Catálogo Preenchido](fotos/catalogo-utilizando.png)
Exemplo de cadastro realizado. O sistema permite definir o tempo de entrega do fornecedor (Lead Time) e a margem de segurança mínima para que os alertas de reposição de estoque funcionem.

### 5. Compra de Estoque (Entrada)
![Comprar Estoque](fotos/movimentacoes-estoque.png)
Tela para registrar a chegada de mercadorias. Ao lançar a quantidade comprada e o valor pago, o sistema atualiza o estoque e recalcula o custo médio do produto.

### 6. Venda de Produto (Saída)
![Venda Registrada](fotos/venda-registrada.png)
Tela de registro de vendas. O sistema impede a venda caso não haja quantidade suficiente no estoque. Ao confirmar, o valor total é calculado e a quantidade é subtraída do inventário.

### 7. Registro de Perdas e Avarias
![Registrando Perda](fotos/registrando-perda.png)
Módulo para registrar produtos que quebraram, venceram ou foram furtados. O sistema dá baixa no estoque e calcula o prejuízo financeiro com base no preço de custo do item.

### 8. Histórico de Movimentações
![Histórico](fotos/historico.png)
Registro completo de todas as entradas, saídas e perdas. A tela também identifica automaticamente os produtos que estão encalhados (sem venda há mais de 60 dias), ajudando o gestor a tomar decisões para não deixar dinheiro parado na prateleira.

### 9. Inventário Cíclico (Contagem)
![Inventário e Divergências](fotos/inventario-ciclico.png)
Ferramenta para conferência física do estoque. O sistema compara a quantidade real contada na prateleira com a quantidade registrada no sistema e calcula a diferença (quebra de estoque).

### 10. Alerta de Divergência
![Quebra de Estoque](fotos/quebra-de-estoque.png)
Aviso gerado quando a contagem física não bate com o sistema. O estoque é corrigido automaticamente e a divergência fica registrada no histórico de auditoria.

### 11. Dashboard Executivo (Em Operação)
![Resumo Financeiro](fotos/apos-compras-vendas-perdas.png)
Painel após as movimentações. Exibe o faturamento, a margem de lucro sobre o capital investido, o valor perdido com avarias, os 3 produtos mais vendidos e um alerta vermelho indicando quais itens precisam ser comprados com urgência.

---
## 🛠️ Stack Tecnológico (Nuvora)
*   **Python:** Regras de negócio e cálculos de estoque.
*   **Streamlit:** Construção da interface web e navegação entre as telas.
*   **Pandas:** Leitura e manipulação dos dados salvos em arquivos CSV (banco de dados local).
*   **CSS:** Estilização da interface (Dark Mode) e personalização dos componentes visuais.

## 💻 Como testar a solução
1. Clone este repositório.
2. Instale as bibliotecas necessárias: `pip install streamlit pandas`
3. Rode a aplicação: `streamlit run app.py`

---
*Desenvolvido pela Nuvora. Transformando problemas complexos em soluções simples.*