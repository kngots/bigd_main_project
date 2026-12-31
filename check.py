import pandas as pd

# 1. dtype 없이 읽었을 때 (앞자리 0이 사라지고 숫자로 찍히는 것 확인용)
df_wrong = pd.read_csv("watchlist.csv")
print(df_wrong["code"].tolist())

# 2. 기존
watchlist_df = pd.read_csv("watchlist.csv", dtype={"code": str})
print(watchlist_df["code"].tolist())
print(dict(zip(watchlist_df["code"], watchlist_df["name"])))
