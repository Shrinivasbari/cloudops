import numpy as np
from sklearn.ensemble import IsolationForest


class AnomalyDetector:
    def __init__(self):
        rng = np.random.default_rng(42)

        normal_data = rng.normal(
            loc=[7, 23],
            scale=[2, 1.5],
            size=(1000, 2)
        )

        normal_data = np.clip(normal_data, 0, 100)

        self.model = IsolationForest(
            contamination=0.02,
            random_state=42
        )

        self.model.fit(normal_data)

    def predict(self, data):
        results = []

        for cpu, memory in data:
            if cpu >= 25 or memory >= 80:
                results.append("anomaly")
                continue

            prediction = self.model.predict([[cpu, memory]])[0]

            results.append(
                "normal" if prediction == 1 else "anomaly"
            )

        return results


detector = AnomalyDetector()
