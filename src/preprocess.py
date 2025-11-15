import glob
from music21 import converter, instrument, note, chord
import json
import os

def extract_notes():
    notes = []

    for file in glob.glob("dataset/*.mid"):
        print("Processing:", file)
        midi = converter.parse(file)

        try:
            parts = instrument.partitionByInstrument(midi)
            notes_to_parse = parts.parts[0].recurse()
        except:
            notes_to_parse = midi.flat.notes

        for element in notes_to_parse:
            if isinstance(element, note.Note):
                notes.append(str(element.pitch))
            elif isinstance(element, chord.Chord):
                notes.append('.'.join(str(n) for n in element.normalOrder))

    return notes


if not os.path.exists("model"):
    os.makedirs("model")

notes = extract_notes()

with open("model/notes.json", "w") as f:
    json.dump(notes, f)

print("Extraction complete! Total notes:", len(notes))
