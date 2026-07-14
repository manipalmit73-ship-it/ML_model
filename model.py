def predict(number):
    if number % 2 == 0:
        return {
            "prediction": "Even"
        }
    else:
        return {
            "prediction": "Odd"
        }