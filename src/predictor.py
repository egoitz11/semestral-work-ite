import pandas as pd
from sklearn.linear_model import LinearRegression

class TrendPredictor:
    def predict_next_days(self, city, days_to_predict=3):
        if not city.temperatures or len(city.temperatures) < 2:
            city.prediction = []
            return

        df = pd.DataFrame({
            'day': range(1, len(city.temperatures) + 1),
            'temperature': city.temperatures
        })

        # Define X and Y as 2D arrays for sklearn
        X_train = df[['day']] 
        y_train = df['temperature']

        # Create and train the model
        model = LinearRegression()
        model.fit(X_train, y_train)

        # Prepare the days to predict
        last_day = len(city.temperatures)
        future_days = pd.DataFrame({
            'day': range(last_day + 1, last_day + 1 + days_to_predict)
        })

        # Make the predictions and save the city
        predictions = model.predict(future_days)
        city.prediction = [round(temp, 1) for temp in predictions]