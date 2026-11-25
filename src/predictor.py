import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor

class TrendPredictor:
    def predict_next_days(self, city, days_to_predict=4):
        # lag_7 needs at least 8 values to build one training row
        if len(city.temperatures) < 8:
            city.prediction = []
            return

        df = pd.DataFrame({'temperature': city.temperatures})

        df['lag_1'] = df['temperature'].shift(1)
        df['lag_2'] = df['temperature'].shift(2)
        df['lag_7'] = df['temperature'].shift(7)

        df = df.dropna()

        X = df[['lag_1', 'lag_2', 'lag_7']]
        y = df['temperature']

        model = RandomForestRegressor(n_estimators=100, random_state=42)
        model.fit(X, y)

        current_temps = list(city.temperatures)
        predictions = []

        for _ in range(days_to_predict):
            next_features = pd.DataFrame([{
                'lag_1': current_temps[-1],
                'lag_2': current_temps[-2],
                'lag_7': current_temps[-7]
            }])

            pred_val = model.predict(next_features)[0]
            rounded_val = round(float(pred_val), 1)
            
            predictions.append(rounded_val)

            current_temps.append(rounded_val)

        city.prediction = predictions

