import matplotlib.pyplot as plt

months = ["1월", "2월", "3월", "4월", "5월", "6월",
          "7월", "8월", "9월", "10월", "11월", "12월"]
temperatures = [2.1, 4.3, 9.8, 15.6, 20.2, 24.7,
                27.9, 28.4, 23.1, 16.5, 9.3, 3.2]

plt.figure(figsize=(10, 5))
plt.plot(months, temperatures, marker="o", color="steelblue", linewidth=2)
plt.title("서울 월별 평균 기온 (2024)")
plt.xlabel("월")
plt.ylabel("기온 (°C)")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()
