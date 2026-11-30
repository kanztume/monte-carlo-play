import random
import matplotlib.pyplot as plt

N = 300000  # 試行回数
inside_count = 0

in_x, in_y = [], []
out_x, out_y = [], []

for i in range(N):
    # -1.5 から 1.5 の範囲で乱数を生成
    x = random.uniform(-1.5, 1.5)
    y = random.uniform(-1.5, 1.5)

    # ハート型の内部判定式
    if (x**2 + y**2 - 1)**3 - (x**2) * (y**3) <= 0:
        inside_count += 1
        if i % 100 == 0:  # 描画負荷を減らすため間引き
            in_x.append(x)
            in_y.append(y)
    else:
        if i % 100 == 0:
            out_x.append(x)
            out_y.append(y)

# 全体の正方形の面積は 3.0 * 3.0 = 9.0
heart_area = 9.0 * (inside_count / N)
print(f"ハート型の近似面積: {heart_area:.5f}")

# グラフ描画
plt.figure(figsize=(5, 5))
plt.scatter(out_x, out_y, s=2, color="lightgray", label="Outside")
plt.scatter(in_x, in_y, s=2, color="crimson", label="Inside (Heart)")
plt.title(f"Monte Carlo Heart Area: {heart_area:.4f}")
plt.xlim(-1.5, 1.5)
plt.ylim(-1.5, 1.5)
plt.legend(loc="upper right")
plt.show()
