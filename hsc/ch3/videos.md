# Number Systems and Digital Devices: lesson video scripts

Each topic on the web page starts with a short interactive video. These are the words of every scene, so the lesson can also be told in class without a screen. Questions marked **Your turn** stop the video until the student answers.

## 1. Number systems: counting in bundles

1. Imagine a grandmother selling eggs. She puts every **ten** eggs into one box, so she never has to count them one by one again.
2. Three boxes and five loose eggs is **35**. The 3 counts boxes, the 5 counts single eggs. Where a digit stands tells you what it counts.
3. That is a **positional** system. In 555 the same digit 5 means five hundred, fifty and five, only because of its place.
4. Roman numbers are **non-positional**: V is always five, wherever you put it. That makes big sums very hard, so computers do not use them.
5. A computer is like a house full of light switches. A switch is only **off or on**, so the computer counts with just two digits, 0 and 1. That is **binary**, base 2.
6. The **base** is how many digits a system has. Binary 2, octal 8, decimal 10, hexadecimal 16. Hexadecimal borrows the letters A to F for ten to fifteen.
   - **Your turn:** How many different digits does hexadecimal use? (6 / 10 / 16). Answer: **16**. 0 to 9 is ten digits, and A to F adds six more.

## 2. Conversions: from decimal to binary and back

1. Let us write **13** in binary. Think of 13 sweets shared between two children. Each time, note what is **left over**.
2. 13 shared by 2 is 6 each, 1 left over. Then share 6: 3 each, 0 left. Keep going until nothing is left to share.
3. Now read the leftovers from the **bottom up**: 1, 1, 0, 1. So 13 in binary is **1101**.
4. To go back, give each place its value: 8, 4, 2, 1, doubling each time from the right. Add the values under every 1: 8 + 4 + 1 = 13.
5. Octal and hex are shortcuts. Cut the bits into groups: **3 bits** make one octal digit, **4 bits** make one hex digit. 1101 is D in hex.
   - **Your turn:** Groups of how many bits make one octal digit? (2 / 3 / 4). Answer: **3**. 8 = 2 × 2 × 2, so three bits cover 000 to 111, that is 0 to 7.

## 3. Binary addition: carrying just like at school

1. At school you learnt that 9 + 1 is **10**: you write 0 and carry 1. Binary is the same, except it runs out of digits after 1.
2. So in binary, **1 + 1 = 10**. Write 0, carry 1. And if a carry also comes in, 1 + 1 + 1 = 11: write 1, carry 1.
3. Let us add 6 and 7: **0110 + 0111**. Start from the right. 0 + 1 = 1.
4. Next column: 1 + 1 = 10, write 0 and carry 1 to the left. Next: 1 + 1 + the carried 1 = 11, write 1 and carry 1.
5. Last column: 0 + 0 + carry 1 = 1. The answer is **1101**, which is 13. And 6 + 7 is 13, so it checks out.
   - **Your turn:** What is 1 + 1 + 1 in binary? (10 / 11 / 111). Answer: **11**. Three is 2 + 1, so it is written 11: write 1, carry 1.

## 4. Negative numbers and 2's complement

1. Think of the meter in a car or a rickshaw that counts kilometres. If it reads 000 and you roll it **back one step**, it shows 999.
2. So 999 can stand for **minus one**. A computer does the same with bits: 8 bits rolled back one step from zero show 11111111, and that means −1.
3. To make −5, start with +5 in 8 bits: **00000101**.
4. Step 1: **flip every bit**, 0 becomes 1 and 1 becomes 0. That is called the 1's complement.
5. Step 2: **add 1**. 11111010 + 1 = **11111011**. This is −5 in 2's complement. The first bit is 1, which tells us the number is negative.
6. Why bother? Because now **subtracting is just adding**. 7 − 5 is 7 + (−5). Add them and throw away the extra carry on the far left: you get 00000010, which is 2.
   - **Your turn:** In 8-bit 2's complement, a number whose first bit is 1 is… (positive / negative / always zero). Answer: **negative**. The leftmost bit is the sign: 0 for positive, 1 for negative.

## 5. Codes: how letters become numbers

1. A computer only stores 0s and 1s. So, like a secret code book shared by friends, everyone agrees on a **number for every letter**.
2. This book is called **ASCII**. Capital A is 65. In binary that is 1000001: seven bits, enough for 128 English characters.
3. But 128 places are not enough for Bangla, Arabic, Chinese and emoji. **Unicode** is one huge book with a place for every letter of every language.
4. **BCD** is a simpler trick for digits only: write each decimal digit as its own 4 bits. 59 becomes 0101 and 1001.
   - **Your turn:** Which code has room for Bangla letters? (ASCII / BCD / Unicode). Answer: **Unicode**. ASCII only has 128 places and BCD is for digits; Unicode covers every script.

## 6. Boolean algebra: the maths of yes and no

1. Boolean algebra uses only two answers: **1 for yes** and **0 for no**. Every question has one of these answers.
2. **AND**: you get sweet tea only if you have tea **and** sugar. If either one is missing, the answer is no.
3. Fill in the table: only the last row, where both are 1, gives 1. A table of every possibility is called a **truth table**.
4. **OR** is easier to please: a door with two locks that opens with **either** key. Only when you have no key at all does it stay shut.
5. **NOT** simply turns the answer round: yes becomes no, no becomes yes. With these three, you can describe any switch circuit.
   - **Your turn:** Tea = 1 and Sugar = 0. What is Tea AND Sugar? (0 / 1). Answer: **0**. AND needs both to be 1. Sugar is missing, so there is no sweet tea.

## 7. Logic gates: switches and a bulb

1. A logic gate is a tiny circuit that does one yes/no job. Picture a battery, two switches and a bulb.
2. **AND gate**: switches one after the other. The bulb lights only when A **and** B are both on.
3. **OR gate**: switches side by side. Either one is enough to light the bulb.
4. **XOR** is your staircase light: a switch downstairs and one upstairs. The light is on when the two switches are in **different** positions.
5. **NAND** and **NOR** are AND and OR with a NOT stuck on the end. They are called **universal**: with only NAND gates you can build every other gate.
   - **Your turn:** The staircase light (on when the switches differ) behaves like which gate? (AND / OR / XOR). Answer: **XOR**. XOR gives 1 exactly when its inputs are different.

## 8. Adders: a chain that passes the carry

1. A **half adder** adds two bits. Its XOR gate gives the sum digit, and its AND gate gives the carry. 1 + 1 gives sum 0, carry 1.
2. A **full adder** can also accept a carry coming in from the right. It adds three bits. That is what every column of a sum needs.
3. Line up four full adders like people passing buckets of water. Each passes its carry to the left. Let us add 11 + 7, that is **1011 + 0111**.
4. Right-hand column: 1 + 1 = 10. Sum 0, carry 1 moves left. Then 1 + 1 + 1 = 11, sum 1, carry 1. Watch the carry ripple along.
5. All four columns done, and the last carry becomes a fifth digit: **10010**, which is 18. 11 + 7 = 18.
   - **Your turn:** Which gate gives the carry in a half adder? (AND / XOR / NOT). Answer: **AND**. A carry appears only when both bits are 1, which is the AND rule.

## 9. Flip-flops, registers and counters: circuits that remember

1. A gate forgets its answer as soon as its inputs change. A **flip-flop** is different: like a light switch on the wall, it **stays** where you leave it. It remembers one bit.
2. Put several flip-flops in a row and you get a **register**: a small shelf that holds one whole binary number while the CPU works on it.
3. A **counter** is a register that adds one each time the clock ticks. Tick: 001.
4. Tick: 010. Tick: 011. It counts in binary, just like the numbers on a digital clock going up.
5. At 111, which is 7, the next tick rolls it back to 000, like a clock going from 12 back to 1. A 3-bit counter has 8 states, so its **modulus** is 8.
   - **Your turn:** How many different numbers can a 3-bit counter show? (3 / 7 / 8). Answer: **8**. 000 to 111 is 0 to 7, which is 8 states (2 × 2 × 2).

## 10. Digital devices: everything is built from gates

1. An old radio's volume knob turns smoothly: every level in between is possible. That kind of signal is called **analog**.
2. A **digital** signal has only two levels, low and high, like a switch. Small noise cannot turn a clear 0 into a 1, so digital copies stay perfect.
3. Inside a phone, a calculator or a camera, millions of gates sit together on a small chip called an **IC**, an integrated circuit.
4. So the gates, adders and counters you learnt in this chapter are the real building blocks of every computer and phone you use.
   - **Your turn:** Why do digital signals resist noise better than analog ones? (They are louder / They only need to tell two levels apart / They use more wires). Answer: **They only need to tell two levels apart**. A little noise does not change a clear high into a low, so the 0s and 1s survive.
