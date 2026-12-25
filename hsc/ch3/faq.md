# Number Systems and Digital Devices: Student FAQ

## Questions students often ask

**Why do computers use binary and not decimal?**  
A circuit can tell two voltage levels apart (low/high, off/on) much more reliably and cheaply than ten. Two states also match true/false logic, so the same circuits can calculate and decide.

**Why do we read the remainders from bottom to top?**  
The first remainder is the units digit, the LSB. Each later division finds the next place to the left, so the last remainder is the MSB and is written first.

**When should I stop converting a fraction?**  
When the fraction part becomes 0, or after the number of digits the question asks for. If it does not say, 4–6 digits is usual; write “approximately”.

**Is 1 + 1 equal to 10 or to 1?**  
Both, in different subjects. In binary arithmetic it is addition, so 1 + 1 = 10. In Boolean algebra + is OR, so 1 + 1 = 1. Look at what the question is about.

**Why does 2's complement have one more negative number than positive?**  
Zero uses one of the patterns that start with 0. So 0 to 127 use the 128 patterns beginning with 0, and −1 to −128 use the 128 patterns beginning with 1.

**What is the difference between 1's and 2's complement?**  
1's complement only inverts the bits and still has two zeros. 2's complement inverts and adds 1, which gives a single zero and lets a plain adder do subtraction.

**Why do we need Unicode if ASCII exists?**  
ASCII has only 128 characters, enough for English but not for Bangla, Arabic, Chinese or emoji. Unicode gives every character in every script its own code.

**How do I remember the gate truth tables?**  
AND: “all must be 1”. OR: “any one is enough”. XOR: “different gives 1”. NAND, NOR and XNOR are the same tables with every output flipped.

**What is the difference between a half adder and a full adder?**  
A half adder adds 2 bits and has no carry input. A full adder adds 3 bits, the two digits and the carry from the previous column, so full adders can be chained to add numbers of any length.
