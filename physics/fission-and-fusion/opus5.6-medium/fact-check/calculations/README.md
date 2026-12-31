# Calculations: Fission and fusion

Written for the fact-check.

- `calc.py`: mass per particle for each atom, the energy from fusing hydrogen and from splitting uranium, the two costs in the liquid drop picture, a fuel pellet's energy, whether iron can still gain energy, and the height of the "two costs added together" curve. Run: `python3 calc.py <ame.txt>`, where `ame.txt` is the table of measured masses (AME2020) in the film's own source archive. Standard library only. Result: iron-56 is lightest per particle, hydrogen to helium gives 0.71%, uranium 173 million electron volts at the split and 199 after the pieces settle, fusion gives about 7.7 to 7.9 times more per pound. All agree with the film. The last lines show the one picture problem: the sum curve is drawn 6.9 units too low, below both of its parts.
- `calc-output.txt`: the output. Its first lines compare ten entries of the table with standard values.

The file path was fixed in the original and is now an argument, and a failed attempt to load a second copy of the mass table was removed. Nothing else changed.
