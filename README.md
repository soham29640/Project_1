# Diabetic Prediction ML Azure Deployment

This project serves a trained diabetes prediction model using FastAPI and Docker, and can be deployed to Azure.

## Run locally

### 1) Clone and move into the project
```bash
git clone <your-repo-url>
cd Diabetic_Prediction_ml_azure_deployment
```

### 2) Create and activate virtual environment (optional but recommended)
```bash
python -m venv .venv
source .venv/bin/activate   # Linux/macOS
```

### 3) Install dependencies
```bash
pip install -r requirements.txt
```

### 4) Start the API
```bash
uvicorn src.main:app --host 0.0.0.0 --port 8000
```

### 5) Test the endpoint
Use this URL:
- `http://localhost:8000/diabetes_prediction`

Example request body (POST JSON):
```json
{
  "pregnancies": 6,
  "Glucose": 148,
  "BloodPressure": 72,
  "SkinThickness": 35,
  "Insulin": 0,
  "BMI": 33.6,
  "DiabetesPedigreeFunction": 0.627,
  "Age": 50
}
```

## Run with Docker

```bash
docker compose up --build
```

Then call:
- `http://localhost:8000/diabetes_prediction`

## Deploy and run on Azure

### Azure prerequisites
- Azure subscription
- Azure CLI installed and logged in (`az login`)
- Docker installed
- A resource group
- Azure Container Registry (ACR)
- Azure Container Instance (ACI) or Azure Web App for Containers

### Option A: Deploy to Azure Container Instance (quickest)

1. Create resource group:
```bash
az group create --name <resource-group> --location southeastasia
```

2. Create ACR:
```bash
az acr create --resource-group <resource-group> --name <acr-name> --sku Basic
```

3. Login to ACR:
```bash
az acr login --name <acr-name>
```

4. Build and push image:
```bash
docker build -t <acr-name>.azurecr.io/diabetic-api:latest .
docker push <acr-name>.azurecr.io/diabetic-api:latest
```

5. Deploy to ACI:
```bash
az container create \
  --resource-group <resource-group> \
  --name diabeticprediction \
  --image <acr-name>.azurecr.io/diabetic-api:latest \
  --registry-login-server <acr-name>.azurecr.io \
  --registry-username <acr-username> \
  --registry-password <acr-password> \
  --dns-name-label diabeticprediction \
  --ports 8000
```

6. Access API:
- `http://diabeticprediction.southeastasia.azurecontainer.io:8000/diabetes_prediction`

## What you have to do in Azure (Checklist)
- Create resource group
- Create Azure Container Registry (ACR)
- Build and push Docker image to ACR
- Create Azure Container Instance (or Web App for Containers)
- Expose port `8000`
- Use the public container URL + `/diabetes_prediction` for API calls
