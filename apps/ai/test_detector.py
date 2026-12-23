import numpy as np
from apps.ai.anomaly_detector import detector

test_data = np.array([
    [35, 45],
    [38, 48],
    [99, 98],
    [30, 40]
])

results = detector.predict(test_data)

for reading, result in zip(test_data, results):
    print(
        f"CPU: {reading[0]}%, "
        f"Memory: {reading[1]}% -> {result}"
    )
