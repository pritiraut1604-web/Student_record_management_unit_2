# Observations

- Lists allow the program to maintain a changeable collection of profiles.
- Dictionaries make profile fields readable through keys instead of positional indexes.
- Sets provide unique department and subject values.
- Strings are used for names and other text fields.
- Date-of-birth components are grouped as a tuple when entered; JSON persistence stores them as a list.
- Duplicate roll numbers are rejected.
- Input validation prevents marks and attendance outside the allowed range.
- Records persist locally between program runs through `students.json`.
