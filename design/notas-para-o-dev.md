# Notas de integração: protótipo × código

1. Percentual do mês: usei resultado do mês ÷ saldo inicial. O LEIA-ME avisa que não se infere rentabilidade pela variação simples do saldo quando há fluxos. Precisamos fixar a convenção no README.
2. Contas do extrato: efeito do ativo = qtd inicial × (preço final − preço inicial) × câmbio inicial; efeito cambial = qtd inicial × preço final × (câmbio final − câmbio inicial); resultado líquido = efeito ativo + efeito cambial − tarifas; saldo final = saldo inicial + aportes − resgates + resultado líquido.
3. `resultados_mensais.csv` é referência. O app deve calcular e comparar (tolerância de R$ 0,01) para o selo "números batem".
4. INV02 não tem movimentos: precisa de estado vazio.
5. Janeiro não tem mês anterior: usar a linha de abertura de 01/01 de `posicoes.csv`.
6. A tarifa é paga liquidando cotas: afeta "Valor (R$)" da tabela de origem e o patrimônio em US$.
7. Usei os nomes reais de coluna dos CSVs. Avisar antes de renomear.
8. Congelar o contrato de dados, principalmente `ids_movimentacoes` (linha de origem de cada frase).
9. Texto da Lina: gerado por regras, cada frase com os IDs dos movimentos. Sem IA generativa.
10. Streamlit: cascata de 7 barras e clique até a linha de origem podem ser simplificados (gráfico nativo + tabela ao lado).
11. README: declarar o uso de IA.
