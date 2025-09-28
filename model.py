import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder


def modelTrain():
    df = pd.read_csv('heartDisease.csv')

    encoder = LabelEncoder()
    df['ChestPainType'] = encoder.fit_transform(df['ChestPainType'])

    selected_columns = ['Age', 'Cholesterol', 'RestingBP', 'MaxHR', 'ChestPainType']
    X = df[selected_columns]
    y = df['HeartDisease']

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    model = RandomForestClassifier(n_estimators=500, random_state=42)
    model.fit(X_train, y_train)

    return model, selected_columns, encoder


def predictor(input_list, model, selected_columns, encoder):
    input_list[-1] = encoder.transform([input_list[-1]])[0]

    input_df = pd.DataFrame([input_list], columns=selected_columns)
    pred = model.predict(input_df)
    return pred[0]