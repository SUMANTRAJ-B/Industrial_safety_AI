import pandas as pd
import random

rows = []

# NORMAL
for _ in range(150):
    rows.append([
        random.randint(550, 840),
        1,
        round(random.uniform(28.0, 29.0), 1),
        round(random.uniform(76.0, 78.0), 1),
        random.randint(700, 880),
        "NORMAL"
    ])

# CAUTION
for _ in range(150):
    if random.random() < 0.5:
        gas = random.randint(850, 1200)
        dust = random.randint(700, 880)
    else:
        gas = random.randint(550, 840)
        dust = random.randint(900, 1800)

    rows.append([
        gas,
        1,
        round(random.uniform(28.0, 29.0), 1),
        round(random.uniform(74.0, 78.0), 1),
        dust,
        "CAUTION"
    ])

# DANGER
for _ in range(150):

    mode = random.choice(["gas","dust","flame"])

    if mode == "gas":
        rows.append([
            random.randint(1201, 1600),
            1,
            round(random.uniform(28.0, 29.0), 1),
            round(random.uniform(74.0, 78.0), 1),
            random.randint(700, 880),
            "DANGER"
        ])

    elif mode == "dust":
        rows.append([
            random.randint(550, 840),
            1,
            round(random.uniform(28.0, 29.0), 1),
            round(random.uniform(74.0, 78.0), 1),
            random.randint(1801, 4095),
            "DANGER"
        ])

    else:
        rows.append([
            random.randint(550, 840),
            0,
            round(random.uniform(28.0, 29.0), 1),
            round(random.uniform(74.0, 78.0), 1),
            random.randint(700, 880),
            "DANGER"
        ])

df = pd.DataFrame(
    rows,
    columns=[
        "gas",
        "flame",
        "temp",
        "humidity",
        "dust",
        "status"
    ]
)

df.to_csv("dataset_v2.csv", index=False)

print("dataset_v2.csv created")