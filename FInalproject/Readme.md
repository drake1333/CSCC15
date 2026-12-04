Files. Put the program in the same folder as the script and name it source.txt. The filename is fixed in the code. Run it with python <yourfile>.py.

Program format. There is one instruction per line, with an optional label: before it. The commands are LEFT, RIGHT, WRITE s, IF s GOTO label, GOTO label and HALT. They must be uppercase. Blank lines are ignored, and comments are not supported.

Starting the program.

Choose the step limit: 1 for a custom positive whole number, or 2 for the default of 10,000.
Enter the tape as text with no spaces. Press Enter for an empty tape.

Menu. Type 1 for Step, 2 for Run, 3 for Reset or 4 for Exit. Step runs one instruction and shows the configuration. Run goes until HALTED, ERROR or LIMIT REACHED and shows the final configuration. Reset restores the original input, head 0, step count 0 and status Ready.

Reading the display. It shows the status, total steps, head index and cell indices. The tape window shows all cells, and a ↑ in the head marker row sits under the head cell. The last line is the next instruction. Every tape cell is shown, so changes to nonblank cells are never hidden.

Known limitations.

In Step mode, LIMIT REACHED and the fall-off-the-end ERROR appear on the next Step, not right after the instruction that causes them. Run mode and the final results are correct.
Tape characters and WRITE/IF symbols are limited to letters, digits and _.
Only the first validation error is reported.
The filename source.txt is fixed.