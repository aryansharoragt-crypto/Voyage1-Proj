import random
import math
import json
import os
import gradio as gr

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

def sigmoid(x):
    return 1 / (1 + math.exp(-x))

training_text = (
    "Aarush Mohanty plays for KYC Eagles and KYC Phoenix. "
    "Ayan Hirvania plays for NWJ Spartans and NWCC Titans. "
    "Chiranth Somashekara plays for NWT Wildcats and NWCC Warriors. "
    "Kush Mahajan plays for KYC Flyers and KYC Falcons. "
    "Vihaan Kamthe Shete plays for EYT Gators and STYCC Mavericks. "
    "Aarush scored 39 runs for KYC Eagles. "
    "Vihaan hit 42 runs for STYCC Mavericks. "
    "Kush scored 38 runs for KYC Falcons. "
    "Chiranth scored 16 runs for NWCC Knights. "
    "Ayan hit 17 runs for NWJ Spartans."
)

words = training_text.split()
vocab = sorted(list(set(words)))
vocab_size = len(vocab)

print(f"Total words: {len(words)}. Unique words: {vocab_size}.")

SAVE_FILE = "brain.json" 

if os.path.exists(SAVE_FILE):
    with open(SAVE_FILE, "r") as f:
        saved = json.load(f)

    vocab = saved["vocab"]
    vocab_size = len(vocab)
    (
        aw1, aw2, aw3, ab,
        bw1, bw2, bw3, bb,
        cw1, cw2, cw3, cb,
        dw1, dw2, dw3, db,
        ew1, ew2, ew3, eb,
        fw1, fw2, fw3, fb,
        gw1, gw2, gw3, gb,
        hw1, hw2, hw3, hb,
        m1w1, m1w2, m1w3, m1w4,
        m2w1, m2w2, m2w3, m2w4,
        m1b, m2b,
        bbw1, bbw2, bbb
        
    ) = saved["weights"]


    print("\nLoaded saved brain from brain.json! Skipping training.")
else:
    input_data = []
    answers = []

    for i in range(len(words)-3):
        w1 = vocab.index(words[i]) / vocab_size
        w2 = vocab.index(words[i+1]) / vocab_size
        w3 = vocab.index(words[i+2]) / vocab_size
        target = vocab.index(words[i+3]) / vocab_size

        input_data.append([w1, w2, w3])
        answers.append([target])

    epochs = 15000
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

    weights = [
        aw1, aw2, aw3, ab, bw1, bw2, bw3, bb, cw1, cw2, cw3, cb,
        dw1, dw2, dw3, db, ew1, ew2, ew3, eb, fw1, fw2, fw3, fb,
        gw1, gw2, gw3, gb, hw1, hw2, hw3, hb,
        m1w1, m1w2, m1w3, m1w4, m2w1, m2w2, m2w3, m2w4, m1b, m2b,
        bbw1, bbw2, bbb
    ]

    max_w = 0
    min_w = 500
    for i in range(len(weights)-1):
        if 0-abs(weights[i]) < 0-abs(max_w):
            max_w = weights[i]
        if abs(weights[i]) < abs(min_w):
            min_w = weights[i]

    print(f"\nMax Weight: {max_w}")
    print(f"Min Weight: {min_w}")

    with open(SAVE_FILE, 'w') as f:
        json.dump({"vocab" : vocab, "weights" : weights}, f, indent = 2)

    print("Saved trained brain to brain.json")

def testing(word1, word2, word3):
    x = (vocab.index(word1) / vocab_size) if word1 in vocab else 0.0
    y = (vocab.index(word2) / vocab_size) if word2 in vocab else 0.0
    z = (vocab.index(word3) / vocab_size) if word3 in vocab else 0.0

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
    
    guess = sigmoid((bbw1*m1_v) + (bbw2*m2_v) + bbb)
    predicted_index = round((guess + random.uniform(-0.04, 0.04))* vocab_size)
    predicted_index = max(0, min(vocab_size - 1, predicted_index))
    if vocab[predicted_index] == word3:
        predicted_index = (predicted_index+1) % vocab_size
    return vocab[predicted_index]

def generate_text(prompt, word_count):
    generated_words = prompt.strip().split()
    if len(generated_words) < 3:
        return "Please enter at least 3 knows words, like Aarush Mohanty plays"

    for step in range(int(word_count)):
        next_word = testing(generated_words[-3], generated_words[-2], generated_words[-1])
        generated_words.append(next_word)

    return " ".join(generated_words)

demo = gr.Interface(
    fn = generate_text,
    inputs=[
        gr.Textbox(label="Starting Prompt (3+ words only rn)", placeholder = "Aarush Mohanty plays"),
        gr.Slider(minimum=1, maximum=25, value=10, step=1, label="Amount of words generated")
    ],
    outputs = gr.Textbox(label="Output"),
    title = "Voyage 1 Proj: Mini LLM",
    description = f"Trained on {len(words)} words {vocab_size} unique inputs using python.",
    article = f"Known words: ({vocab_size} words)\n`" + "` . `".join(sorted(vocab)) + "`",
    examples = [
        ["Aarush Mohanty Plays", 10],
        ["Vihaan hit 42", 8],
        ["Kush scored 38", 8]
    ]
)

demo.launch()



        



