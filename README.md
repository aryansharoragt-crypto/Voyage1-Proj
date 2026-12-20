Voyage 1 Project: Mini LLM

A word level neural language model built from scratch in vanilla Python without the use of specialized machine learning algorithms such as PyTorch or Pandas, and built into a Gradio interface.

Live Demo: https://aryansharoragt-crypto.github.io/Voyage1-Proj/

Overview:

This project implements a multi-layer neural network, including 8 worker, 2 manager, and 1 boss neuron for control. It uses simple Python math and random tools and tokenizes a sports (cricket) roster into a 41-word vocab list, tarins manually the first time it is run, saves the weights it learns into brain.json, and then generates text from prompts 3 words or longer. 

Features:

1. Neural Network - Automatic forward pass, error calclation, and backpropagation implemented entirely in Python
2. Saved Weights and Progress - Learned weights are automatically saved in brain.json after an initial 15,000 epoch learning process so later launches load much faster
3. Gradio Frontend - Includes a Gradio UI with adjustable generation length, prompt examples, and a reference for users on which words the AI model is trained on and knows

Project Structure:

index.html - Static frontend for Github Pages that loads brain.json and runs in browser
Proj3.py - Main code, full neural network architecture, Gradio frontend, and training loop
brain.json - Saved weights that are generated after 1 full run of all 15000 epochs
README.md - Project documentation

Running Locally:

1. Browser Frontend
    a. Browsers block fetching brain.json, so we gotta serve the folder over local HTTP
    b. Run python -m.http.server then open http://localhost:8000 in your browser
2. Python + Gradio
    a. Install Gradio and launch the script by running pip install gradio, then python Proj3.py
    b. If brain.json is present it loads right away and opens http://127.0.0.1:7860
    c. If you want to retrain the LLM, delete brain.json and run python Proj3.py

Example Prompts:

1. Aarush Mohanty plays
2. Vihaan hit 42
3. Kush scored 38

AI Help:

I used Gemini for this project to learn how to save my weights in a JSON file because the previous file structure I was using was not supported (.txt files). I also used Gemini to help me debug whenever I could not find missing or invalid arguments, such as when one of my workers weights was being assigned the wrong values causing outputs to always come out jumbled.

Screenshot:
<img width="1618" height="1028" alt="Screenshot 2026-12-19 230204" src="https://github.com/user-attachments/assets/285ac781-faf7-46c2-a6ba-e223875eee22" />


