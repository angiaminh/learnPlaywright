import pandas as pd


def read_excel(file_path):
    df = pd.read_excel(file_path)

    # chuyển thành list dict
    data = df.to_dict(orient="records")

    return data