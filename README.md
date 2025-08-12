# 📈 StockPrice - Brazilian Stock Analysis

<p align="center">
- <a href="#pt-br"><strong>🇧🇷 Português (Brasil)</strong></a><br>
- <a href="#en-us"><strong>🇺🇸 English (USA)</strong></a><br>
</p>

<a id="pt-br"></a>
# 🇧🇷 Português (Brasil)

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

<a id="en-us"></a>
# 🇺🇸 English (USA)

An interactive web application built with **Streamlit** for visualizing and analyzing **IBOVESPA** stock performance. Explore 15 years of historical data from Yahoo Finance in a simple and intuitive way!

## 🚀 Main Features

### 📊 Interactive Visualization
- **Dynamic line charts** with up to 15 years of historical data
- **Multiple stock selection** for comparison
- **Custom period filtering** with interactive slider
- **Responsive and modern interface**

### 💼 Portfolio Analysis
- **Portfolio simulation** with equal initial investment per stock ($1,000 BRL)
- **Automatic performance calculation** for individual stocks and portfolio
- **Visual indicators** with color coding for gains/losses
- **Consolidated portfolio performance**

### 🔍 User-Friendly Features
- **Smart selection** of popular stocks by default
- **Organized suggestions** by sector (Banks, Commodities, Technology)
- **Fully localized Portuguese interface**
- **Optimized loading** with cache for better performance

## 🖼️ Screenshots

### Home Screen - Popular Stocks
![Home Screen](./public/screenshots/home.png)

*Initial interface showing popular stocks organized by sector*

### Detailed Portfolio Analysis
![Portfolio Analysis](./public/screenshots/portfolio.png)

*Detailed view with chart and individual/portfolio performance analysis*

### Stock Selection
![Stock Selection](./public/screenshots/selection.png)

*Dropdown menu with all available IBOVESPA stocks*

## 🛠️ Installation and Usage

### Prerequisites
- Python 3.7+
- pip (Python package manager)

### Dependencies
```bash
pip install streamlit pandas yfinance numpy
```

### Running the Application
```bash
# Clone or download the repository
cd py-streamlit

# Run the application
streamlit run main.py
```

The application will be available at: `http://localhost:8501`

## 📈 How to Use

1. **Select Stocks**: Use the sidebar menu to choose stocks you want to analyze
2. **Set Period**: Adjust the date slider for your desired interval
3. **Analyze Results**: View the comparative chart and performance metrics
4. **Compare Portfolios**: Try different stock combinations

### 💡 Tips
- Start with 2-5 stocks for better visualization
- Use the full period (15 years) for long-term analysis
- Explore different sectors for diversification

## 📊 Data and Sources

### Database
- **IBOV.csv**: Contains all stocks that compose IBOVESPA
- **Yahoo Finance API**: Real-time historical data via `yfinance` library
- **Period**: Last 15 years of historical data
- **Frequency**: Daily closing data

### Calculation Methodology
- **Individual Performance**: `(Final Price / Initial Price) - 1`
- **Portfolio Performance**: Weighted average of individual performances
- **Simulated Investment**: $1,000 BRL per selected stock

## 🔧 Technical Architecture

### Technologies Used
- **Frontend**: Streamlit (Python)
- **Data**: Yahoo Finance API via yfinance
- **Processing**: Pandas + NumPy
- **Cache**: Streamlit cache decorators for optimization

### Project Structure
```
py-streamlit/
├── main.py          # Main application
├── IBOV.csv         # IBOVESPA database
└── README.md        # This file
```

## 🎯 Use Cases

- **Beginner Investors**: Explore the Brazilian market visually
- **Comparative Analysis**: Compare performance between sectors and companies
- **Financial Education**: Understand historical stock behavior
- **Portfolio Simulation**: Test different investment strategies

## 🤝 Contributions

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Improve documentation
- Optimize code

## 📝 License

This project is available under MIT license. Feel free to use, modify and distribute.

**Developed with ❤️ using Streamlit and Python**