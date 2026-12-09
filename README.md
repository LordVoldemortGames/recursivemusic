# recursivemusic
An engine to generate melodies and rythms based on randomness and recursive programming


## Ideas
- calculation based on user-given or random numbers
- seed-based randomness
- calculation of melodie:
  - one starting note
  - note calls series of other notes
  - these notes also call other notes
  - Example:
    - Definition: c = e c g; e = g c e; g = c g e
    - Start: g->(c->(e->(...) c->(...) g->(...)) e->(...) g->(...))
  - user input for notes and their definition
  - user decides maximum depth
- calculation of the rythm
  - generation by splitting notes in a fixed pattern (e.g. 75/25 | full note -> dotted half + quarter; quarter --> pointed eightht + sixteenths)
  - user inputs splitting value (e.g. 75/25; 33/33/33; 50/50)
  - user inputs smallest possible note length
  - user inputs probability for a note to split
  - all notes are split until probability or maximum deptht is reached
 - output of the generated music as midi data
