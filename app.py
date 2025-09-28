from flask import Flask, render_template, request
from model import predictor, modelTrain

app = Flask(__name__)

model, selected_columns, encoder = modelTrain()

@app.route('/', methods=['GET', 'POST'])
def prediction():
    ans = None
    if request.method == 'POST':
        print("POST request received")
        print(request.form) 
        
        age_str = request.form.get('age')
        cholesterol_str = request.form.get('cholesterol')
        resting_bp_str = request.form.get('bp')
        max_hr_str = request.form.get('hr')
        chestpain = request.form.get('cp')

        if not all([age_str, cholesterol_str, resting_bp_str, max_hr_str, chestpain]):
            ans = "Please fill all the fields."
            print(ans)
        else:
            try:
                age = int(age_str)
                cholesterol = int(cholesterol_str)
                resting_bp = int(resting_bp_str)
                max_hr = int(max_hr_str)

                inputVal = [age, cholesterol, resting_bp, max_hr, chestpain]
                print("Input values:", inputVal)

                pred = predictor(inputVal, model, selected_columns, encoder)
                print("Prediction result:", pred)

                if pred == 0:
                    ans = "LOW"
                else:
                    ans = "HIGH"

                print("Answer:", ans)
                
            except Exception as e:
                ans = f"Error: {e}"
                print(ans)
                
    return render_template('index.html', ans=ans)


if __name__ == '__main__':
    app.run(debug=True)