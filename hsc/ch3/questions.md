# Number Systems and Digital Devices: Practice questions

## Practice questions

### Multiple choice

Click an answer for instant feedback.

**1. How many digits does the hexadecimal system use?**  
a. 8  b. 10  c. 16  d. 2  
Answer: c. 16. 0–9 and A–F: sixteen symbols.

**2. (1011)_2 = ?**  
a. 9  b. 11  c. 13  d. 10  
Answer: b. 11. 8 + 0 + 2 + 1 = 11.

**3. Which is a non-positional number system?**  
a. Binary  b. Decimal  c. Hexadecimal  d. Roman  
Answer: d. Roman. In Roman numerals V means 5 wherever it appears.

**4. What range can an 8-bit 2's complement number hold?**  
a. −128 to 127  b. −127 to 127  c. 0 to 255  d. −255 to 255  
Answer: a. −128 to 127. −2^7 to 2^7−1. There is one zero, so one extra negative number fits.

**5. The 2's complement of 00010100 is**  
a. 11101011  b. 00010101  c. 11101100  d. 10010100  
Answer: c. 11101100. Invert: 11101011, add 1: 11101100. (a) is only the 1's complement.

**6. How many bits does BCD use for each decimal digit?**  
a. 3  b. 4  c. 7  d. 8  
Answer: b. 4. Four bits cover 0000 (0) to 1001 (9).

**7. Standard ASCII is a code of how many bits?**  
a. 7  b. 8  c. 16  d. 32  
Answer: a. 7. 7 bits, 128 characters. Extended ASCII uses 8.

**8. How many bytes does UTF-8 use for the Bangla letter ‘ক’ (U+0995)?**  
a. 1  b. 2  c. 3  d. 4  
Answer: c. 3. Code points U+0800 to U+FFFF take 3 bytes in UTF-8. Try it in the code explorer.

**9. Which of these is a universal gate?**  
a. AND  b. OR  c. NAND  d. XOR  
Answer: c. NAND. NAND (and NOR) alone can build every other gate.

**10. What does an XOR gate output when both inputs are 1?**  
a. 0  b. 1  c. 10  d. undefined  
Answer: a. 0. XOR is 1 only when the inputs differ.

**11. x + xy = ?**  
a. y  b. x  c. xy  d. 1  
Answer: b. x. Absorption: x(1 + y) = x · 1 = x.

**12. How many rows does the truth table of a 4-variable expression have?**  
a. 4  b. 8  c. 12  d. 16  
Answer: d. 16. 2^4 = 16.

**13. (17)_8 in binary is**  
a. 10001  b. 1111  c. 0111  d. 1101  
Answer: b. 1111. 1 = 001, 7 = 111 → 001111 = 1111.

**14. The sum output of a full adder is**  
a. xy + C_in  b. x + y + C_in  c. x⊕y⊕C_in  d. xyC_in  
Answer: c. x⊕y⊕C_in. The sum bit is 1 when an odd number of the three inputs are 1.

**15. What is the modulus of a 4-bit binary counter?**  
a. 4  b. 8  c. 15  d. 16  
Answer: d. 16. It counts 0 to 15, sixteen states, then wraps.

### Creative questions

Board format: (a) knowledge, (b) understanding, (c) application, (d) higher-order thinking. Try first, then open the solution.

> **Question 1.** Rina writes three numbers on the board: (65)_10, (101101)_2 and (2F)_16. (a) What is a radix? (b) In binary 1 + 1 = 10, but in Boolean algebra 1 + 1 = 1. Explain. (c) Convert (2F)_16 to octal and decimal. (d) Subtract the second number from the first using 8-bit 2's complement and check your answer.

**Solution to question 1**

1. (a) The radix (base) is the number of different digits a number system uses: 2 for binary, 16 for hexadecimal.
2. (b) In binary arithmetic + means addition: one plus one is two, written 10. In Boolean algebra + means OR: the output is 1 if at least one input is 1, so 1 OR 1 = 1.
3. (c) 2F = 0010 1111 = 101111. In 3s: 101 111 = (57)_8. Decimal: 2×16 + 15 = 47.
4. (d) 65 = 01000001; 45 = 00101101 → 1's complement 11010010 → 2's complement 11010011. 01000001 + 11010011 = 1 00010100; ignore the carry → 00010100 = 20. Check: 65 − 45 = 20.

> **Question 2.** A circuit has output F = x′y + xy′ + xy. (a) What is a logic gate? (b) Why are NAND and NOR called universal gates? (c) Draw the truth table of F. (d) Simplify F and build it using NAND gates only.

**Solution to question 2**

1. (a) An electronic circuit that performs one Boolean operation on one or more binary inputs and gives one binary output.
2. (b) NOT, AND and OR can each be built from NAND gates alone (or NOR gates alone), and every circuit can be built from NOT, AND and OR.
3. (c) x y | F: 0 0 | 0, 0 1 | 1, 1 0 | 1, 1 1 | 1.
4. (d) F = x′y + x(y′ + y) = x′y + x = x + y. With NANDs: x + y = (x′·y′)′, so feed x into a NAND with both inputs joined (gives x′), do the same for y, and NAND the two outputs. 3 NAND gates.

> **Question 3.** A bank vault has three sensors. The alarm rings when at least two sensors detect movement. (a) What is a flip-flop? (b) Why can't a half adder add multi-bit numbers on its own? (c) Write the truth table and Boolean expression for the alarm. (d) Show that the carry output of a full adder is the same function, and comment.

**Solution to question 3**

1. (a) A circuit with two stable states that stores one bit; a clock or trigger pulse changes its state.
2. (b) A half adder has only two inputs, so it cannot accept the carry coming from the column to its right. Every column except the first needs three inputs.
3. (c) Alarm = 1 for inputs 011, 101, 110, 111; A = xy + yz + zx.
4. (d) C_out = xy + yC_in + xC_in, which is the same expression with z = C_in. A carry is produced exactly when at least two of the three bits are 1, so one full adder's carry circuit can drive the alarm.
