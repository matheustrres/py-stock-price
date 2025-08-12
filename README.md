# 📈 StockPrice - Análise de Ações Brasileiras

Uma aplicação web interativa desenvolvida em **Streamlit** para visualização e análise de performance de ações do **IBOVESPA**. Explore 15 anos de dados históricos do Yahoo Finance de forma simples e intuitiva!

## 🚀 Funcionalidades Principais

### 📊 Visualização Interativa
- **Gráficos de linha dinâmicos** com dados históricos de até 15 anos
- **Seleção múltipla de ações** para comparação
- **Filtro de período** personalizável com slider interativo
- **Interface responsiva** e moderna

### 💼 Análise de Portfolio
- **Simulação de carteira** com investimento inicial igual para cada ação (R$ 1.000)
- **Cálculo automático de performance** individual e da carteira
- **Indicadores visuais** com cores para ganhos/perdas
- **Performance consolidada** da carteira selecionada

### 🔍 Facilidades de Uso
- **Seleção inteligente** de ações populares por padrão
- **Sugestões organizadas** por setor (Bancos, Commodities, Tecnologia)
- **Interface em português** totalmente localizada
- **Carregamento otimizado** com cache para melhor performance

## 🖼️ Capturas de Tela

### Tela Inicial - Ações Populares
![Tela Inicial](./public/screenshots/home.png)

*Interface inicial mostrando ações populares organizadas por setor*

### Análise Detalhada de Portfolio
![Análise de Portfolio](./public/screenshots/portfolio.png)

*Visualização detalhada com gráfico e análise de performance individual e da carteira*

### Seleção de Ações
![Seleção de Ações](./public/screenshots/selection.png)

*Menu dropdown com todas as ações disponíveis do IBOVESPA*

## 🛠️ Instalação e Uso

### Pré-requisitos
- Python 3.7+
- pip (gerenciador de pacotes Python)

### Dependências
```bash
pip install streamlit pandas yfinance numpy
```

### Executando a Aplicação
```bash
# Clone ou baixe o repositório
cd py-streamlit

# Execute a aplicação
streamlit run main.py
```

A aplicação estará disponível em: `http://localhost:8501`

## 📈 Como Usar

1. **Selecione as Ações**: Use o menu lateral para escolher as ações que deseja analisar
2. **Defina o Período**: Ajuste o slider de datas para o intervalo desejado
3. **Analise os Resultados**: Visualize o gráfico comparativo e as métricas de performance
4. **Compare Portfolios**: Experimente diferentes combinações de ações

### 💡 Dicas
- Comece com 2-5 ações para melhor visualização
- Use o período completo (15 anos) para análises de longo prazo
- Explore diferentes setores para diversificação

## 📊 Dados e Fontes

### Base de Dados
- **IBOV.csv**: Contém todas as ações que compõem o IBOVESPA
- **Yahoo Finance API**: Dados históricos em tempo real via biblioteca `yfinance`
- **Período**: Últimos 15 anos de dados históricos
- **Frequência**: Dados diários de fechamento

### Metodologia de Cálculo
- **Performance Individual**: `(Preço Final / Preço Inicial) - 1`
- **Performance da Carteira**: Média ponderada das performances individuais
- **Investimento Simulado**: R$ 1.000 por ação selecionada

## 🔧 Arquitetura Técnica

### Tecnologias Utilizadas
- **Frontend**: Streamlit (Python)
- **Dados**: Yahoo Finance API via yfinance
- **Processamento**: Pandas + NumPy
- **Cache**: Streamlit cache decorators para otimização

### Estrutura do Projeto
```
py-streamlit/
├── main.py          # Aplicação principal
├── IBOV.csv         # Base de dados do IBOVESPA
└── README.md        # Este arquivo
```

## 🎯 Casos de Uso

- **Investidores Iniciantes**: Explore o mercado brasileiro de forma visual
- **Análise Comparativa**: Compare performance entre setores e empresas
- **Educação Financeira**: Entenda o comportamento histórico das ações
- **Simulação de Portfolio**: Teste diferentes estratégias de investimento

## 🤝 Contribuições

Contribuições são bem-vindas! Sinta-se à vontade para:
- Reportar bugs
- Sugerir novas funcionalidades
- Melhorar a documentação
- Otimizar o código

## 📝 Licença

Este projeto é disponibilizado sob licença MIT. Sinta-se livre para usar, modificar e distribuir.

---

**Desenvolvido com ❤️ usando Streamlit e Python**