import random
import math
import matplotlib

N = 100000
S = "二次関数 y = x^2"
in_x, in_y = [], []
out_x, out_y = [], []
inside = 0

for i in range(1, N+1):
  x = random.random()
  y = random.random()
  is_in = (x*x <= y)
  if is_in:
    inside += 1

  if i % 100 == 0:
    if is_in:
      in_x.append(x)
      in_y.append(y)
    else:
      out_x.append(x)
      out_y.append(y)

ans = inside / N 
#結果を表示
print(f"{S} の図形をモンテカルロ法で近似した面積: {ans}")

fig, ax1 = plt.subplots(1, 1, figsize=(5, 5))

#図形の面積をモンテカルロ法で近似したグラフ
ax1.scatter(in_x, in_y, s=3, color="crimson", label="Inside")
ax1.scatter(out_x, out_y, s=3, color="royalblue", label="Outside")
ax1.set_aspect("equal")  # 正方形の縦横比を1:1に整える
ax1.set_title("Monte Carlo Darts")
ax1.legend()

#図形を描画
arc_x = [k / 200 for k in range(201)]
arc_y = [x*x for x in arc_x]
ax1.plot(arc_x, arc_y, color="black", linewidth=2, linestyle="--", label="Boundary")

plt.show()
