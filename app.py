from flask import Flask, render_template, request
from model import predictor, modelTrain
import os

app = Flask(__name__)

# Load model (absolute path if needed for Render)
model, selected_columns, encoder = modelTrain()

@app.route('/', methods=['GET', 'POST'])
def prediction():
    ans = None
    if request.method == 'POST':
        age_str = request.form.get('age')
        cholesterol_str = request.form.get('cholesterol')
        resting_bp_str = request.form.get('bp')
        max_hr_str = request.form.get('hr')
        chestpain = request.form.get('cp')

        if not all([age_str, cholesterol_str, resting_bp_str, max_hr_str, chestpain]):
            ans = "Please fill all the fields."
        else:
            try:
                age = int(age_str)
                cholesterol = int(cholesterol_str)
                resting_bp = int(resting_bp_str)
                max_hr = int(max_hr_str)

                inputVal = [age, cholesterol, resting_bp, max_hr, chestpain]

                pred = predictor(inputVal, model, selected_columns, encoder)

                if pred == 0:
                    ans = "LOW"
                else:
                    ans = "HIGH"

            except Exception as e:
                ans = f"Error: {e}"

    return render_template('index.html', ans=ans)

# Render-ready host & port
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
