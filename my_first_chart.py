import matplotlib.pyplot as plt

# 한글 깨짐 및 마이너스 기호 깨짐 방지
# (윈도우는 "Malgun Gothic", 맥은 "AppleGothic"을 사용해야함)
plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False

# 원하는 아무 숫자 리스트로 바꿔도 됨 (예: 걸음 수, 기온, 주가 등)
prices = [71000, 70500, 71800, 72400, 71900]

fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(prices)

for i, p in enumerate(prices):
    ax.annotate(f"{p:,}", (i, p), textcoords="offset points", xytext=(0, 8), ha="center")

ax.set_title("내 첫 그래프")
fig.savefig("my_first_chart.png")
