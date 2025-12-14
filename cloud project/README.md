# Cloud ML Deployment Project

## Project Overview
This project demonstrates deploying a machine learning model using Docker and Kubernetes.
A house price prediction model is trained and exposed as a REST API using FastAPI, then containerized and prepared for scalable cloud deployment.

---

## Technologies Used
- Python 3.10
- Scikit-learn
- FastAPI
- Docker
- Kubernetes

---

## API Endpoints
- **GET /healthz** – Application health check
- **POST /predict** – Returns predicted house price based on input features

---

## How to Run the Application Locally

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Start the API:
```bash
python -m uvicorn app:app --reload
```

3. Open in browser:
- http://127.0.0.1:8000/docs
- http://127.0.0.1:8000/healthz

---

## Run with Docker

1. Build Docker image:
```bash
docker build -t house-price-api .
```

2. Run Docker container:
```bash
docker run -p 8000:8000 house-price-api
```

---

## Kubernetes Deployment

```bash
kubectl create deployment ml-app --image=<dockerhub-username>/house-price-api
kubectl expose deployment ml-app --type=NodePort --port=8000
```

---

## Author
Mark Sherif
Ahmed Alaa
Youssef Yasser
