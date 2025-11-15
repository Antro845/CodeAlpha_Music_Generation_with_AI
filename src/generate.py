import json
import numpy as np
from music21 import instrument, note, chord, stream
from tensorflow.keras.models import load_model
import os

# Load notes
with open("model/notes.json", "r") as f:
    notes = json.load(f)

pitchnames = sorted(set(notes))
note_to_int = dict((note, number) for number, note in enumerate(pitchnames))
int_to_note = dict((number, note) for number, note in enumerate(pitchnames))

model = load_model("model/music_model.h5")

sequence_length = 100
start_index = np.random.randint(0, len(notes) - sequence_length)
pattern = notes[start_index:start_index + sequence_length]
pattern = [note_to_int[n] for n in pattern]

prediction_output = []

for _ in range(300):
    input_seq = np.reshape(pattern, (1, len(pattern), 1))
    input_seq = input_seq / float(len(pitchnames))

    prediction = model.predict(input_seq, verbose=0)
    index = np.argmax(prediction)
    result = int_to_note[index]

    prediction_output.append(result)
    pattern.append(index)
    pattern = pattern[1:]

def create_midi(prediction_output):
    offset = 0
    output_notes = []

    for pattern in prediction_output:
        try:
            # If the pattern is a chord (contains dot notation like "60.64.67")
            if "." in pattern:
                notes_in_chord = [int(n) for n in pattern.split(".")]
                chord_notes = [note.Note(n) for n in notes_in_chord]
                for n in chord_notes:
                    n.storedInstrument = instrument.Piano()
                new_chord = chord.Chord(chord_notes)
                new_chord.offset = offset
                output_notes.append(new_chord)

            # If pattern is a valid note name (example: "C4", "G#3")
            elif pattern.replace("#", "").isalnum() and not pattern.isdigit():
                new_note = note.Note(pattern)
                new_note.storedInstrument = instrument.Piano()
                new_note.offset = offset
                output_notes.append(new_note)

            # If it is a number (MIDI pitch value)
            elif pattern.isdigit():
                midi_num = int(pattern)
                new_note = note.Note(midi_num)
                new_note.storedInstrument = instrument.Piano()
                new_note.offset = offset
                output_notes.append(new_note)

            else:
                print("Skipping invalid pattern:", pattern)

        except Exception as e:
            print("Error parsing:", pattern, "|", e)

        offset += 0.5

    if not os.path.exists("generated_music"):
        os.makedirs("generated_music")

    midi_stream = stream.Stream(output_notes)
    midi_stream.write("midi", fp="generated_music/output.mid")


create_midi(prediction_output)
print("Music generated at generated_music/output.mid")
