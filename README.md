\# 🌐 Smart Network Traffic Analyzer (Enterprise Version)



An enterprise-grade network monitoring and anomaly detection dashboard built using Streamlit, SQLite, and Machine Learning.



This project simulates enterprise network traffic, detects anomalies using AI, and visualizes critical network KPIs in an interactive dashboard.



\## 🚀 Features



\- 🔐 Secure Authentication (Hashed Passwords using bcrypt)

\- 👥 Role-Based Access (Admin / Analyst)

\- 📊 Real Time KPI Dashboard

\- 🚦 Traffic Classification (Normal / Suspicious)

\- 🧠 AI-Based Anomaly Detection (Isolation Forest)

\- 🗄 SQLite Database Integration

\- 📈 Interactive Visualizations (Plotly)

\- 🏗 Modular Clean Architecture







\## 🏢 Enterprise Architecture



smart\_network\_analyzer/

│

├── app.py # Main Streamlit App

├── database.py # Database connection \& schema

├── auth.py # Authentication logic

├── backend.py # Traffic simulation \& ML logic

├── requirements.txt

└── network.db # Auto-created SQLite database




---



\## 🧠 Technologies Used



\- Python

\- Streamlit

\- SQLite

\- Pandas

\- NumPy

\- Plotly

\- Scikit-learn (Isolation Forest)

\- bcrypt (Password Hashing)







\## 📊 Key Network KPIs Monitored



\- Bandwidth Usage

\- Latency

\- Packet Loss

\- Throughput

\- AI-Based Anomaly Detection







\## 🔍 Machine Learning Model



Isolation Forest is used to detect abnormal traffic patterns by analyzing:



\- Bandwidth spikes

\- Latency surges

\- Packet loss irregularities

\- Throughput deviations



This simulates real-world enterprise network anomaly detection systems.




