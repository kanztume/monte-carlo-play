import random
import math
import matplotlib

N = 100000
in_x, in_y = [], []
out_x, out_y = [], []
inside = 0
pi_history = []

for i in range(1, N+1):
  x = random.random()
  y = random.random()
  is_in = (x * x + y * y <= 1.0)
  if is_in:
    inside += 1

  if i % 100 == 0:
    pi_history.append(4.0 * inside / i)
    if is_in:
      in_x.append(x)
      in_y.append(y)
    else:
      out_x.append(x)
      out_y.append(y)

pi = 4.0 * inside / N
print(f"モンテカルロ法の面積: {pi}")

#表示設定
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))

#円の面積のモンテカルロ法近似
ax1.scatter(in_x, in_y, s=3, color="crimson", label="Inside")
ax1.scatter(out_x, out_y, s=3, color="royalblue", label="Outside")
ax1.set_aspect("equal")  # 正方形の縦横比を1:1に整える
ax1.set_title("Monte Carlo Darts")
ax1.legend()

#扇形の弧の線を描画
arc_x = [k / 200 for k in range(201)]
arc_y = [math.sqrt(1.0 - x*x) for x in arc_x]
ax1.plot(arc_x, arc_y, color="black", linewidth=2, linestyle="--", label="Boundary")

#円周率の収束グラフ
ax2.plot(pi_history, color="crimson", label="Pi est")
ax2.axhline(3.14159265, color="black", linestyle="--", label="True Pi")
ax2.set_ylim(3.0, 3.3)   # 3.14付近を見やすく拡大
ax2.set_title(f"Convergence (Pi = {pi:.5f})")
ax2.legend()

plt.tight_layout()  # 2つのグラフが重ならないように自動調整
plt.show()
