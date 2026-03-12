import requests

input_data = {
  "pregnancies": 2,
  "Glucose": 100,
  "BloodPressure": 120,
  "SkinThickness": 10,
  "Insulin": 100,
  "BMI": 25,
  "DiabetesPedigreeFunction": 0.352,
  "Age": 35
}

url = "http://diabeticprediction.southeastasia.azurecontainer.io:8000/diabetes_prediction"

response = requests.post(url, json=input_data)

print(response.text)