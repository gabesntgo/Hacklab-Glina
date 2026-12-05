# Hacklab-Glina

# 💜 lina_finance

**Tradução financeira clara, determinística e 100% auditável em menos de 30 segundos.**  
Projeto desenvolvido para o **Hacklab Glina 2026**.

---

## 🎯 O Desafio

Todos os meses, investidores recebem extratos em PDF repletos de jargões técnicos: número de cotas, valor da cota em dólar, variação cambial e extensas tabelas de movimentações. Para quem não possui formação financeira, olhar para esses documentos gera uma dúvida imediata:

> *"Afinal, eu ganhei ou perdi dinheiro neste mês?"*

O desafio proposto pelo **Hacklab Glina 2026** foi transformar 12 meses de dados de extratos fictícios em um resumo mensal que qualquer pessoa entenda em **até 30 segundos** — deixando explícito o que foi mérito do fundo, o que foi oscilação do dólar, o que foi apenas aporte próprio e quanto foi pago em tarifas.

---

## 💡 A Solução

O **Lina Finance** é um dashboard interativo guiado pela **Lina**, nossa assistente de tradução financeira. Ao selecionar o perfil do investidor e o mês desejado, a plataforma responde às três perguntas essenciais do mês em linguagem natural e direta:

1. **Variação Patrimonial:** Quanto o patrimônio fechou no mês e qual foi a diferença absoluta em relação ao fechamento anterior.
2. **Decomposição Real do Resultado:** Separação exata entre o **efeito do ativo** (variação da cota) e o **efeito do câmbio** (oscilação do dólar), já descontadas as tarifas.
3. **Aportes vs. Ganhos e Taxas:** Distinção transparente entre o dinheiro novo aportado pelo investidor (que aumenta o saldo, mas não é lucro) e o valor exato cobrado em tarifas.

### 🛡️ Diferencial Técnico: Zero Alucinação & Rastreabilidade Total
Em aplicações financeiras, erros de cálculo ou textos inventados destroem a confiança do usuário. Por isso, **os textos explicativos do Lina Finance não utilizam IA generativa para calcular ou redigir números**:

- **Motor Baseado em Regras:** Todas as frases do bloco *"Lina explica"* são montadas de forma determinística a partir do cruzamento matemático das bases de dados.
- **Citação de Fonte por Frase:** Cada afirmação exibe etiquetas rastreáveis apontando exatamente para a linha ou posição de origem no extrato (ex.: `posições · início e fim do mês`, `efeito do ativo`, `efeito do câmbio` ou o ID específico da movimentação, como `INV01-2025-05-A`).
- **Conferência Auditável:** Ao lado da explicação, o usuário visualiza as movimentações filtradas do mês que sustentam cada frase exibida.

---

## 🗂️ Estrutura dos Dados

Todos os cálculos e explicações exibidos na interface são alimentados e validados a partir de três arquivos estruturados:

| Arquivo | Descrição |
| :--- | :--- |
| `movimentos.csv` | Registro linha a linha de aportes, resgates e tarifas (com ID, data, tipo, cotas, preço, câmbio e valor em R$). |
| `posicoes.csv` | Fotografia das cotas, preço da cota e taxa de câmbio na abertura e no fechamento de cada um dos 12 meses. |
| `gabarito_mensal.xlsx` | Planilha de conferência utilizada para validar a exatidão dos totais calculados pelo programa. |

---

## 🎨 Protótipo Interativo

Explore a interface e o fluxo completo do dashboard no Figma:  
🔗 **[Acessar Protótipo no Figma — Lina Finance](https://www.figma.com/proto/jxXZXT7b15RZSxCrKk9r7U/Lina-Finance-%C2%B7-Prot%C3%B3tipo-do-dashboard--Hacklab-Glina-2026-?node-id=5-215&t=o6I7jBw4Wfxd8piE-1&scaling=min-zoom&content-scaling=fixed&page-id=0%3A1&starting-point-node-id=3%3A2)**

---

## 🚀 Como Executar o Projeto



```bash
# 1. Clone este repositório
git clone [https://github.com/gabesntgo/Hacklab-Glina.git](https://github.com/gabesntgo/Hacklab-Glina.git)

# 2. Acesse a pasta do projeto
cd Hacklab-Glina

# 3. (Opcional) Crie e ative um ambiente virtual
python -m venv .venv
# No Windows:
.venv\Scripts\activate
# No Linux/macOS:
source .venv/bin/activate

# 4. Instale as dependências
pip install -r requirements.txt

# 5. Execute o dashboard Streamlit
streamlit run app.py
