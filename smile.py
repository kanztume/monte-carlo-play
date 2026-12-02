import random
import matplotlib.pyplot as plt

N = 200000  # 試行回数

# パーツごとの座標リスト
face_x, face_y = [], []    # 顔の黄色い部分
parts_x, parts_y = [], []  # 目と口の黒い部分
bg_x, bg_y = [], []        # 外側の背景

for i in range(N):
    # -1.2 から 1.2 の正方形にランダムに点を打つ
    x = random.uniform(-1.2, 1.2)
    y = random.uniform(-1.2, 1.2)

    # 1. 顔の輪郭（中心(0,0)、半径1.0の円）
    in_face = (x**2 + y**2 <= 1.0)

    # 2. 左目・右目（それぞれ中心(-0.35, 0.3)と(0.35, 0.3)、半径0.12の円）
    in_left_eye = ((x + 0.35)**2 + (y - 0.3)**2 <= 0.12**2)
    in_right_eye = ((x - 0.35)**2 + (y - 0.3)**2 <= 0.12**2)

    # 3. 口（二次関数 y = 0.8 * x^2 - 0.45 の幅0.12のカーブ、横幅 -0.5 <= x <= 0.5）
    mouth_center_y = 0.8 * (x**2) - 0.45
    in_mouth = (-0.5 <= x <= 0.5) and (abs(y - mouth_center_y) <= 0.06)

    # 描画負荷を減らすため10回に1回だけ記録（20,000点描画）
    if i % 10 == 0:
        if in_face:
            if in_left_eye or in_right_eye or in_mouth:
                parts_x.append(x)
                parts_y.append(y)
            else:
                face_x.append(x)
                face_y.append(y)
        else:
            bg_x.append(x)
            bg_y.append(y)

# グラフ描画
plt.figure(figsize=(5, 5))
plt.scatter(bg_x, bg_y, s=2, color="whitesmoke")
plt.scatter(face_x, face_y, s=3, color="gold")
plt.scatter(parts_x, parts_y, s=3, color="black")

plt.title("Monte Carlo Smile :)")
plt.xlim(-1.2, 1.2)
plt.ylim(-1.2, 1.2)
plt.axis("off")  # 枠線と目盛りを消してイラスト風にする
plt.show()
