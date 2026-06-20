from pathlib import Path

BASE_DIR = (
    Path(__file__)
    .resolve()
    .parent
)

files = [

    "main.py",

    "output.csv",

]

for file in files:

    path = BASE_DIR / file

    print(
        file,
        path.exists()
    )