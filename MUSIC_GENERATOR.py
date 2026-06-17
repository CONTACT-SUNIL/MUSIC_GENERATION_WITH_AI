from music21 import converter, instrument, note, chord, stream
import random
import os

notes = []

for file in os.listdir("midi_songs"):

    if file.endswith(".mid"):

        midi = converter.parse("midi_songs/" + file)

        print("Reading:", file)

        parts = instrument.partitionByInstrument(midi)

        if parts:
            notes_to_parse = parts.parts[0].recurse()
        else:
            notes_to_parse = midi.flat.notes

        for element in notes_to_parse:

            if isinstance(element, note.Note):
                notes.append(str(element.pitch))

            elif isinstance(element, chord.Chord):
                notes.append(
                    '.'.join(str(n) for n in element.normalOrder)
                )

generated_notes = []

for i in range(50):

    generated_notes.append(
        random.choice(notes)
    )

melody = stream.Stream()

for pattern in generated_notes:

    if '.' in pattern:

        notes_in_chord = pattern.split('.')

        chord_notes = []

        for current_note in notes_in_chord:

            new_note = note.Note(int(current_note))

            chord_notes.append(new_note)

        new_chord = chord.Chord(chord_notes)

        melody.append(new_chord)

else:
    try:
        new_note = note.Note(pattern)
        melody.append(new_note)
    except:
        pass

melody.write('midi', fp='generated_music.mid')

print("Music generated successfully!")