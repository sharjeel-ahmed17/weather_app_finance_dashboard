# Weather & Finance Dashboard 🌤️📈

<p align="center">
  <img src="weather_img.png" alt="Weather Image" width="200"/>
  <img src="finance_img.png" alt="Finance Image" width="200"/>
  <img src="finance_img2.png" alt="Finance Image 2" width="200"/>
  <img src="finance_img3.png" alt="Finance Image 3" width="200"/>
</p>

A real-time Streamlit dashboard that combines **current weather data** (OpenWeatherMap) and **stock/market data** (Alpha Vantage) in one beautiful, interactive app.

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://sharjeel-ahmed17-hackathon-ai-ds-mini-hacka-app-6flo7o.streamlit.app/)
[![GitHub Repo](https://img.shields.io/badge/GitHub-Repository-blue.svg)](https://github.com/sharjeel-ahmed17/hackathon_ai_ds_mini_hacka)


## 🌟 Features

- **Real-time Data:** Get up-to-the-minute weather and financial information.
- **Interactive Charts:** Visualize data with interactive Plotly charts.
- **Global Reach:** Access weather data for any city worldwide.
- **Secure:** API keys are managed securely using environment variables.
- **Clean UI:** A user-friendly and responsive interface built with Streamlit.

## 🛠️ Tech Stack

- **Python 3.9+**
- **Streamlit:** For the web application framework.
- **Requests:** For making API calls.
- **Pandas & NumPy:** For data manipulation.
- **Plotly:** For creating interactive charts.
- **python-dotenv:** For managing environment variables.

## 🚀 How to Run Locally

### 1. Clone the Repository
```bash
git clone https://github.com/sharjeel-ahmed17/hackathon_ai_ds_mini_hacka.git
cd hackathon_ai_ds_mini_hacka
```

### 2. Set Up the Environment
<details>
  <summary>Using uv</summary>
  
  ```bash
  # Install uv (if you don't have it)
  pip install uv

  # Create virtual environment and install dependencies
  uv venv
  source .venv/bin/activate    # On Windows: .venv\Scripts\activate
  uv sync
  ```
</details>

<details>
  <summary>Using pip</summary>
  
  ```bash
  python -m venv .venv
  source .venv/bin/activate    # On Windows: .venv\Scripts\activate
  pip install -r requirements.txt
  ```
</details>

### 3. Configure API Keys
Copy the example environment file and add your API keys.
```bash
cp .env.example .env
```
Your `.env` file should look like this:
```
OPENWEATHER_API_KEY=your_openweather_api_key_here
ALPHAVANTAGE_API_KEY=your_alphavantage_api_key_here
```
You can obtain your API keys from:
- **OpenWeatherMap:** [https://openweathermap.org/api](https://openweathermap.org/api)
- **Alpha Vantage:** [https://www.alphavantage.co/documentation/](https://www.alphavantage.co/documentation/)'

### 4. Run the App
```bash
streamlit run app.py
```

## 💡 Learning Resources

- **What is an API?**
  - [Video: What is an API? Simply Explained](https://youtu.be/XGa4onZP66Q?si=1J_ZBV0HEoMV4ErV)
  
- **How to Fetch Data from an API?**
  - [Video: How to use an API with Python](https://youtu.be/JVQNywo4AbU?si=u4lk_VgsA6ZdcE5D)
  

## 📁 Project Structure
```
├── app.py               # Main Streamlit app
├── requirements.txt     # Project dependencies
├── .env.example         # Template for environment variables
├── README.md            # This file
├── analysis/            # Scripts for data analysis
│   ├── finance_analysis.py
│   └── weather_analysis.py
├── api_client/          # Modules for fetching data from APIs
│   ├── finance_api.py
│   └── weather_api.py
├── cache/               # Caching utilities
│   └── cache_utils.py
└── etl/                 # ETL scripts for data processing
    ├── finance_etl.py
    └── weather_etl.py
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a pull request or open an issue if you have any suggestions or find a bug.

## 📜 License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.