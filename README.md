🎵 CodeAlpha – Task 3: Music Generation with AI

📌 Overview

This project is developed as part of CodeAlpha Artificial Intelligence Internship – Task 3.

The objective is to build an AI model capable of generating new music sequences by learning from existing MIDI data.


Using music21 for MIDI preprocessing and LSTM (Recurrent Neural Networks) for deep learning, this system processes real MIDI files, learns musical patterns, and generates fresh melodies saved as a .mid file.

🎯 Task Objectives (As Given by CodeAlpha)

✔ Collect MIDI music data (classical, jazz, film score, etc.)

✔ Preprocess MIDI into note sequences using music21

✔ Build a deep learning model using LSTM

✔ Train the model on these sequences

✔ Generate new music

✔ Convert predictions into MIDI format

This project covers all required components and successfully generates musical output.

📂 Project Structure

Music_Generation_with_AI/

│

├── dataset/                # MIDI files for training

├── generated_music/        # Final output.mid saved here

├── model/                  # Trained model + notes.json

│

├── src/

│   ├── preprocess.py       # Converts MIDI → note sequences

│   ├── train.py            # LSTM training script

│   └── generate.py         # Generates new MIDI music

│

├── requirements.txt        # Dependencies

└── README.md               # Task documentation

🛠 Technologies Used

1. Python

2. TensorFlow / Keras

3. NumPy

4. music21

5. LSTM Neural Networks

6. MIDI Format Processing

🚀 How to Run the Project

1️⃣ Install Requirements

pip install -r requirements.txt

2️⃣ Add MIDI Files

Place your .mid files into:

dataset/

3️⃣ Preprocess the Data

Extract notes/chords:

python src/preprocess.py

4️⃣ Train the Model

python src/train.py


A model file will be saved at:

model/music_model.h5

5️⃣ Generate New Music

python src/generate.py


The output MIDI file will be saved at:

generated_music/output.mid

🎶 Output

The trained model generates a unique melody based on the patterns learned from your dataset.

The output file can be played using:

1. MuseScore

2. VLC

3. Windows Media Player

4. Any DAW (FL Studio, Ableton, LMMS, etc.)

📌 Internship Task Summary

This project fulfills all requirements for CodeAlpha Task 3 – Music Generation with AI, demonstrating skills in:

1. Deep learning with sequential data

2. Symbolic music processing

3. MIDI file parsing

4. Neural music generation

5. Implementing LSTM networks

⭐ Final Notes

This project completes Task 3 of the CodeAlpha AI Internship.

You can customize the dataset, improve the LSTM layers, or extend the system with more advanced architectures (Transformers, MusicGAN, etc.) to generate richer music.

🤝 Contributing

Contributions are welcome!

Feel free to fork this repo and submit a pull request.

📬 Contact

Maintainer: M. ANTRO PRATHIK SAM

GitHub: https://github.com/Antro845

If you found this helpful, feel free to ⭐ star the repository!
