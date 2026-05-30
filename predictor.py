import requests

def predict_health(glucose, haemoglobin, cholesterol):

    # External API Call
    try:
        response = requests.get(
            "https://dummyjson.com/products/1"
        )

        if response.status_code == 200:
            api_status = "API Connected"

        else:
            api_status = "API Failed"

    except:
        api_status = "API Error"

    # Prediction Logic
    if glucose > 140:
        prediction = "High Diabetes Risk"

    elif haemoglobin < 12:
        prediction = "Possible Anemia"

    elif cholesterol > 240:
        prediction = "High Heart Disease Risk"

    else:
        prediction = "Healthy"

    return f"{prediction} | {api_status}"