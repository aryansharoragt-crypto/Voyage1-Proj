import random
import math

print("Voyage Proj 1")
print("Mini LLM Project, Lock in Time")

aw1, aw2, aw3 = random.uniform(-1,1), random.uniform(-1,1), random.uniform(-1,1)
bw1, bw2, bw3 = random.uniform(-1,1), random.uniform(-1,1), random.uniform(-1,1)
cw1, cw2, cw3 = random.uniform(-1,1), random.uniform(-1,1), random.uniform(-1,1)
dw1, dw2, dw3 = random.uniform(-1,1), random.uniform(-1,1), random.uniform(-1,1)
ew1, ew2, ew3 = random.uniform(-1,1), random.uniform(-1,1), random.uniform(-1,1)
fw1, fw2, fw3 = random.uniform(-1,1), random.uniform(-1,1), random.uniform(-1,1)
gw1, gw2, gw3 = random.uniform(-1,1), random.uniform(-1,1), random.uniform(-1,1)
hw1, hw2, hw3 = random.uniform(-1,1), random.uniform(-1,1), random.uniform(-1,1)
ab, bb, cb, db, eb, fb, gb, hb = random.uniform(-1,1), random.uniform(-1,1), random.uniform(-1,1), random.uniform(-1,1), random.uniform(-1,1), random.uniform(-1,1), random.uniform(-1,1), random.uniform(-1,1)

m1w1, m1w2, m1w3, m1w4 = random.uniform(-1,1), random.uniform(-1,1), random.uniform(-1,1), random.uniform(-1,1)
m2w1, m2w2, m2w3, m2w4 = random.uniform(-1,1), random.uniform(-1,1), random.uniform(-1,1), random.uniform(-1,1)
m1b, m2b = random.uniform(-1,1), random.uniform(-1,1)

bbw1, bbw2 = random.uniform(-1,1), random.uniform(-1,1)
bbb = random.uniform(-1,1)

weights = [aw1, aw2, aw3, ab, bw1, bw2, bw3, bb, cw1, cw2, cw3, cb, dw1, dw2, dw3, db, ew1, ew2, ew3, eb, fw1, fw2, fw3, fb, gw1, gw2, gw3, gb, hw1, hw2, hw3, hb, m1w1, m1w2, m1w3, m1w4, m2w1, m2w2, m2w3, m2w4, m1b, m2b, bbw1, bbw2, bbb]

input_data = [
    # Aarush Mohanty (KYC Eagles / KYC Phoenix)
    [0.16, 0.17, 0.20],  # 16, 17, 20 -> 39
    [0.17, 0.20, 0.39],  # 17, 20, 39 -> 0
    [0.20, 0.39, 0.00],  # 20, 39, 0 -> 1
    [0.39, 0.00, 0.01],  # 39, 0, 1 -> 1

    # Ayan Hirvania (NWJ Spartans / NWCC Titans)
    [0.05, 0.06, 0.10],  # 5, 6, 10 -> 17
    [0.06, 0.10, 0.17],  # 6, 10, 17 -> 3

    # Chiranth Somashekara (NWT Wildcats / NWCC Warriors / NWCC Knights)
    [0.00, 0.05, 0.02],  # 0, 5, 2 -> 3
    [0.05, 0.02, 0.03],  # 5, 2, 3 -> 1
    [0.02, 0.03, 0.01],  # 2, 3, 1 -> 6
    [0.03, 0.01, 0.06],  # 3, 1, 6 -> 2
    [0.01, 0.06, 0.02],  # 1, 6, 2 -> 10
    [0.06, 0.02, 0.10],  # 6, 2, 10 -> 6
    [0.02, 0.10, 0.06],  # 2, 10, 6 -> 5
    [0.10, 0.06, 0.05],  # 10, 6, 5 -> 7
    [0.06, 0.05, 0.07],  # 6, 5, 7 -> 3
    [0.05, 0.07, 0.03],  # 5, 7, 3 -> 1
    [0.07, 0.03, 0.01],  # 7, 3, 1 -> 0
    [0.03, 0.01, 0.00],  # 3, 1, 0 -> 16

    # Kush Mahajan (KYC Flyers / KYC Falcons / KYC Eagles)
    [0.02, 0.02, 0.01],  # 2, 2, 1 -> 16
    [0.02, 0.01, 0.16],  # 2, 1, 16 -> 9
    [0.01, 0.16, 0.09],  # 1, 16, 9 -> 7
    [0.16, 0.09, 0.07],  # 16, 9, 7 -> 5
    [0.09, 0.07, 0.05],  # 9, 7, 5 -> 2
    [0.07, 0.05, 0.02],  # 7, 5, 2 -> 7
    [0.05, 0.02, 0.07],  # 5, 2, 7 -> 3
    [0.02, 0.07, 0.03],  # 2, 7, 3 -> 3
    [0.07, 0.03, 0.03],  # 7, 3, 3 -> 8
    [0.03, 0.03, 0.08],  # 3, 3, 8 -> 2
    [0.03, 0.08, 0.02],  # 3, 8, 2 -> 38
    [0.08, 0.02, 0.38],  # 8, 2, 38 -> 18
    [0.02, 0.38, 0.18],  # 2, 38, 18 -> 6
    [0.38, 0.18, 0.06],  # 38, 18, 6 -> 2

    # Vihaan Kamthe Shete (EYT Gators / EYN Warriors / STYCC Mavericks / KYC Phoenix)
    [0.37, 0.06, 0.15],  # 37, 6, 15 -> 4
    [0.06, 0.15, 0.04],  # 6, 15, 4 -> 28
    [0.15, 0.04, 0.28],  # 15, 4, 28 -> 10
    [0.04, 0.28, 0.10],  # 4, 28, 10 -> 25
    [0.28, 0.10, 0.25],  # 28, 10, 25 -> 0
    [0.10, 0.25, 0.00],  # 10, 25, 0 -> 35
    [0.25, 0.00, 0.35],  # 25, 0, 35 -> 30
    [0.00, 0.35, 0.30],  # 0, 35, 30 -> 25
    [0.35, 0.30, 0.25],  # 35, 30, 25 -> 25
    [0.30, 0.25, 0.25],  # 30, 25, 25 -> 32
    [0.25, 0.25, 0.32],  # 25, 25, 32 -> 27
    [0.25, 0.32, 0.27],  # 25, 32, 27 -> 14
    [0.32, 0.27, 0.14],  # 32, 27, 14 -> 12
    [0.27, 0.14, 0.12],  # 27, 14, 12 -> 38
    [0.14, 0.12, 0.38],  # 14, 12, 38 -> 3
    [0.12, 0.38, 0.03],  # 12, 38, 3 -> 42
    [0.38, 0.03, 0.42],  # 38, 3, 42 -> 14
    [0.03, 0.42, 0.14],  # 3, 42, 14 -> 16
    [0.42, 0.14, 0.16],  # 42, 14, 16 -> 16
    [0.14, 0.16, 0.16],  # 14, 16, 16 -> 0
    [0.16, 0.16, 0.00],  # 16, 16, 0 -> 22
    [0.16, 0.00, 0.22],  # 16, 0, 22 -> 7
    [0.00, 0.22, 0.07],  # 0, 22, 7 -> 14
    [0.22, 0.07, 0.14],  # 22, 7, 14 -> 5
    [0.07, 0.14, 0.05],  # 7, 14, 5 -> 9
    [0.14, 0.05, 0.09],  # 14, 5, 9 -> 4
]

answers = [
    # Aarush Mohanty
    [0.39], [0.00], [0.01], [0.01],
    # Ayan Hirvania
    [0.17], [0.03],
    # Chiranth Somashekara
    [0.03], [0.01], [0.06], [0.02], [0.10], [0.06], [0.05], [0.07], [0.03], [0.01], [0.00], [0.16],
    # Kush Mahajan
    [0.16], [0.09], [0.07], [0.05], [0.02], [0.07], [0.03], [0.03], [0.08], [0.02], [0.38], [0.18], [0.06], [0.02],
    # Vihaan Kamthe Shete
    [0.04], [0.28], [0.10], [0.25], [0.00], [0.35], [0.30], [0.25], [0.25], [0.32], [0.27], [0.14], [0.12], [0.38], [0.03], [0.42], [0.14], [0.16], [0.16], [0.00], [0.22], [0.07], [0.14], [0.05], [0.09], [0.04],
]

def sigmoid(x):
    return 1 / (1 + math.exp(-x))
def testing(x, y, z):
    x, y, z = x/100, y/100, z/100

    w1_v = sigmoid((aw1*x) + (aw2*y) + (aw3*z) + ab)
    w2_v = sigmoid((bw1*x) + (bw2*y) + (bw3*z) + bb)
    w3_v = sigmoid((cw1*x) + (cw2*y) + (cw3*z) + cb)
    w4_v = sigmoid((dw1*x) + (dw2*y) + (dw3*z) + db)
    w5_v = sigmoid((ew1*x) + (ew2*y) + (ew3*z) + eb)
    w6_v = sigmoid((fw1*x) + (fw2*y) + (fw3*z) + fb)
    w7_v = sigmoid((gw1*x) + (gw2*y) + (gw3*z) + gb)
    w8_v = sigmoid((hw1*x) + (hw2*y) + (hw3*z) + hb)
    
    m1_v = sigmoid((m1w1*w1_v) + (m1w2*w2_v) + (m1w3*w3_v) + (m1w4*w4_v) + m1b)
    m2_v = sigmoid((m2w1*w5_v) + (m2w2*w6_v) + (m2w3*w7_v) + (m2w4*w8_v) + m2b)
    
    return sigmoid((bbw1*m1_v) + (bbw2*m2_v) + bbb)

epochs = 10000
learning_rate = 0.5

for i in range(epochs):
    for j in range(len(input_data)):
        asf = random.randint(0, len(input_data)-1)
        x_a, x_b, x_c = input_data[asf]
        a = answers[asf][0]

        w1_v = sigmoid((aw1*x_a) + (aw2*x_b) + (aw3*x_c) + ab)
        w2_v = sigmoid((bw1*x_a) + (bw2*x_b) + (bw3*x_c) + bb)
        w3_v = sigmoid((cw1*x_a) + (cw2*x_b) + (cw3*x_c) + cb)
        w4_v = sigmoid((dw1*x_a) + (dw2*x_b) + (dw3*x_c) + db)
        w5_v = sigmoid((ew1*x_a) + (ew2*x_b) + (ew3*x_c) + eb)
        w6_v = sigmoid((fw1*x_a) + (fw2*x_b) + (fw3*x_c) + fb)
        w7_v = sigmoid((gw1*x_a) + (gw2*x_b) + (gw3*x_c) + gb)
        w8_v = sigmoid((hw1*x_a) + (hw2*x_b) + (hw3*x_c) + hb)

        m1_v = sigmoid((m1w1*w1_v) + (m1w2*w2_v) + (m1w3*w3_v) + (m1w4*w4_v) + m1b)
        m2_v = sigmoid((m2w1*w5_v) + (m2w2*w6_v) + (m2w3*w7_v) + (m2w4*w8_v) + m2b)

        guess = sigmoid((bbw1*m1_v) + (bbw2*m2_v) + bbb)

        error = a-guess
        blame = error * guess * (1-guess)

        bbw1 += learning_rate * blame * m1_v
        bbw2 += learning_rate * blame * m2_v
        bbb += learning_rate * blame

        m1_blame = blame * bbw1 * m1_v * (1-m1_v)
        m2_blame = blame * bbw2 * m2_v * (1-m2_v)

        m1w1 += learning_rate * m1_blame * w1_v
        m1w2 += learning_rate * m1_blame * w2_v
        m1w3 += learning_rate * m1_blame * w3_v
        m1w4 += learning_rate * m1_blame * w4_v
        m1b += learning_rate * m1_blame

        m2w1 += learning_rate * m2_blame * w5_v
        m2w2 += learning_rate * m2_blame * w6_v
        m2w3 += learning_rate * m2_blame * w7_v
        m2w4 += learning_rate * m2_blame * w8_v
        m2b += learning_rate * m2_blame

        w1_blame = m1_blame * m1w1 * w1_v * (1-w1_v)
        w2_blame = m1_blame * m1w2 * w2_v * (1-w2_v)
        w3_blame = m1_blame * m1w3 * w3_v * (1-w3_v)
        w4_blame = m1_blame * m1w4 * w4_v * (1-w4_v)
        w5_blame = m2_blame * m2w1 * w5_v * (1-w5_v)
        w6_blame = m2_blame * m2w2 * w6_v * (1-w6_v)
        w7_blame = m2_blame * m2w3 * w7_v * (1-w7_v)
        w8_blame = m2_blame * m2w4 * w8_v * (1-w8_v)

        aw1 += learning_rate * w1_blame * x_a
        aw2 += learning_rate * w1_blame * x_b
        aw3 += learning_rate * w1_blame * x_c
        ab += learning_rate * w1_blame

        bw1 += learning_rate * w2_blame * x_a
        bw2 += learning_rate * w2_blame * x_b
        bw3 += learning_rate * w2_blame * x_c
        bb += learning_rate * w2_blame

        cw1 += learning_rate * w3_blame * x_a
        cw2 += learning_rate * w3_blame * x_b
        cw3 += learning_rate * w3_blame * x_c
        cb += learning_rate * w3_blame

        dw1 += learning_rate * w4_blame * x_a
        dw2 += learning_rate * w4_blame * x_b
        dw3 += learning_rate * w4_blame * x_c
        db += learning_rate * w4_blame

        ew1 += learning_rate * w5_blame * x_a
        ew2 += learning_rate * w5_blame * x_b
        ew3 += learning_rate * w5_blame * x_c
        eb += learning_rate * w5_blame

        fw1 += learning_rate * w6_blame * x_a
        fw2 += learning_rate * w6_blame * x_b
        fw3 += learning_rate * w6_blame * x_c
        fb += learning_rate * w6_blame

        gw1 += learning_rate * w7_blame * x_a
        gw2 += learning_rate * w7_blame * x_b
        gw3 += learning_rate * w7_blame * x_c
        gb += learning_rate * w7_blame

        hw1 += learning_rate * w8_blame * x_a
        hw2 += learning_rate * w8_blame * x_b
        hw3 += learning_rate * w8_blame * x_c
        hb += learning_rate * w8_blame
    learning_rate *= .99999

print("\nTraining Complete")

max = 0
min = 500
for i in range(len(weights)-1):
    if 0-abs(weights[i]) < 0-abs(max):
        max = weights[i]
    if abs(weights[i]) < abs(min):
        min = weights[i]

print(f"\nMax Weight: {max}")
print(f"Min Weight: {min}")


while True:
    try:
        stat1 = float(input("\nEnter match 1 runs: "))
        stat2 = float(input("Enter match 2 runs: "))
        stat3 = float(input("Enter match 3 runs: "))
        result = testing(stat1, stat2, stat3)
        print(result*100)
    except ValueError:
        print("Please enter valid numbers.")
    except KeyboardInterrupt:
        print("\nExiting...")
        break   



        



