# Number Systems and Digital Devices: Notes

## Lessons: video, simple words and notes

### 1. Number systems

> **In simple words:** We count in tens because we have ten fingers: ten ones make a ten, ten tens make a hundred. A computer is made of switches that are only off or on, so it counts in twos instead. A number system is just the rule for how big each bundle is.

*Video: systems (see videos.md, or play it on the web page)*

People first counted with fingers, pebbles and tally marks. A **number system** is a set of symbols and rules for writing numbers. In a **non-positional** system a symbol has the same value wherever it stands: Roman V is always 5, in VI, IV or XV. In a **positional** system the value depends on the position: in 555 the three 5s mean 500, 50 and 5.

> **Base (radix)** = how many different digits the system uses. Each position is worth the base raised to a power: units, then base, then base^2, and so on. To the right of the point the powers are negative.

| System | Base | Digits | Where you meet it |
|---|---|---|---|
| Binary | 2 | 0 1 | inside every computer: off/on, low/high voltage |
| Octal | 8 | 0–7 | a short way to write groups of 3 bits |
| Decimal | 10 | 0–9 | daily life |
| Hexadecimal | 16 | 0–9, A–F | colours (#FF0000), memory addresses, Unicode |

The bit furthest left is the **MSB** (most significant bit), the one furthest right the **LSB** (least significant bit). We write the base as a subscript, for example (1011)_2, so 10 in binary is never confused with ten.

### 2. Conversions

> **In simple words:** Changing a number from one system to another is like changing money: the amount stays the same, only the way it is written changes. To change into binary, keep halving and note the leftovers. To change back, add up the place values.

*Video: convert (see videos.md, or play it on the web page)*

- **Any base → decimal:** multiply each digit by its place value and add. (101.1)_2 = 1×4 + 0×2 + 1×1 + 1×½ = 5.5
- **Decimal → any base, whole part:** keep dividing by the base; the remainders, read *bottom to top*, are the digits.
- **Decimal → any base, fraction part:** keep multiplying by the base; the whole-number parts, read *top to bottom*, are the digits. Some fractions never end (0.1 in binary), so stop after 4–6 digits unless told otherwise.
- **Binary ↔ octal or hex:** one octal digit = 3 bits, one hex digit = 4 bits. Group bits from the point outwards and pad with zeros.
- **Octal ↔ hex:** go through binary. It is quicker and safer than going through decimal.

### 3. Binary addition and subtraction

> **In simple words:** Adding in binary is the school method you already know, with one difference: you carry as soon as a column reaches 2, not 10.

*Video: arith (see videos.md, or play it on the web page)*

Four rules cover addition: 0+0 = 0, 0+1 = 1, 1+0 = 1, 1+1 = 10 (write 0, carry 1). With a carry coming in, 1+1+1 = 11 (write 1, carry 1). Subtraction can be done with borrows, but computers avoid a separate subtractor circuit: they **add the negative** instead, using 2's complement.

### 4. Signed numbers and 2's complement

> **In simple words:** A computer has no minus sign key. So it agrees that numbers starting with 1 are negative, and makes a negative by flipping all the bits and adding one. Then it can subtract by adding, with the same circuit.

*Video: signed (see videos.md, or play it on the web page)*

The simplest idea, **sign-magnitude**, uses the MSB as the sign (0 = +, 1 = −). It has two problems: there are two zeros (+0 and −0) and ordinary addition gives wrong answers for mixed signs.

> **2's complement of a number** = invert every bit (that is the 1's complement), then add 1. It gives the negative of the number. In 8 bits the range is −128 to +127, there is only one zero, and A − B is just A + (2's complement of B), ignoring any carry out of the MSB.

To read a 2's complement pattern: if the MSB is 0 it is positive, read it normally. If the MSB is 1 it is negative: take its 2's complement to find the size, then put a minus sign in front.

### 5. Codes

> **In simple words:** A code is an agreed list that gives every letter a number, the way every house on a road has a number. ASCII is the short list for English; Unicode is the long list with every language, Bangla included.

*Video: codes (see videos.md, or play it on the web page)*

- **BCD** (Binary Coded Decimal): each decimal digit becomes 4 bits. 59 = 0101 1001 in BCD, but 111011 in plain binary. Only the patterns 0000–1001 are used.
- **ASCII**: a 7-bit code for 128 characters (English letters, digits, punctuation and control codes). ‘A’ = 65, ‘a’ = 97, ‘0’ = 48. Extended ASCII uses 8 bits for 256 characters.
- **EBCDIC**: an 8-bit code IBM used on mainframes in the punched-card era; now rarely used.
- **Unicode**: one code point for every character of every script, including Bangla (‘ক’ = U+0995) and emoji. It is stored as UTF-8 (1–4 bytes, the web's standard), UTF-16 (2 or 4 bytes) or UTF-32 (always 4 bytes).

### 6. Boolean algebra

> **In simple words:** Boolean algebra is sums with only yes (1) and no (0). AND means both must be yes, OR means at least one is yes, NOT turns yes into no.

*Video: bool (see videos.md, or play it on the web page)*

Boolean algebra works with only two values, 0 and 1, and three operations: **NOT** (complement, written x′ or x̄), **AND** (written x·y) and **OR** (written x+y). Order: brackets, then NOT, then AND, then OR.

| Law | OR form | AND form |
|---|---|---|
| Identity | x + 0 = x | x · 1 = x |
| Domination | x + 1 = 1 | x · 0 = 0 |
| Idempotent | x + x = x | x · x = x |
| Complement | x + x′ = 1 | x · x′ = 0 |
| Double complement | (x′)′ = x |
| Absorption | x + xy = x | x(x + y) = x |
| Distributive | x + yz = (x + y)(x + z) | x(y + z) = xy + xz |
| De Morgan | (x + y)′ = x′y′ | (xy)′ = x′ + y′ |

> **Classroom trick:** to prove any law, build the truth table of both sides. If every row matches, the law is proved. The truth-table demo below does this for you.

A **truth table** lists every input combination and the output. With n variables there are 2^n rows.

### 7. Logic gates

> **In simple words:** A gate is a tiny switch circuit that answers a yes/no question. Two switches in a line make AND; two side by side make OR; your staircase light is XOR.

*Video: gates (see videos.md, or play it on the web page)*

A logic gate is an electronic circuit that carries out one Boolean operation. Gates are packed by the dozen into integrated circuits (ICs).

| Gate | Expression | Output is 1 when… |
|---|---|---|
| NOT | x′ | the input is 0 |
| AND | x·y | all inputs are 1 |
| OR | x + y | at least one input is 1 |
| NAND | (x·y)′ | not all inputs are 1 |
| NOR | (x + y)′ | all inputs are 0 |
| XOR | x⊕y = x′y + xy′ | the inputs are different |
| XNOR | (x⊕y)′ = x′y′ + xy | the inputs are the same |

**NAND and NOR are universal gates**: NOT, AND and OR, and so any circuit at all, can be built from NAND gates alone (or NOR gates alone). Manufacturers like this because one gate type is cheaper to produce.

### 8. Adders

> **In simple words:** An adder is a row of small circuits, each adding one column and passing its carry to the next, like people in a line passing buckets.

*Video: adder (see videos.md, or play it on the web page)*

A **half adder** adds two bits: Sum S = x⊕y and Carry C = x·y. It cannot take a carry from the previous column, so it can only add the rightmost bits. A **full adder** adds three bits (x, y and the carry in): S = x⊕y⊕C_in, C_out = xy + yC_in + xC_in. Joining four full adders, each carry out feeding the next carry in, gives a **4-bit (ripple-carry) adder**.

### 9. Flip-flops, registers and counters

> **In simple words:** A flip-flop is a circuit with a memory, like a wall switch that stays where you leave it. A row of them holds a number, and a counter adds one at every tick of a clock.

*Video: seq (see videos.md, or play it on the web page)*

- A **flip-flop** (bistable multivibrator, latch) stores one bit. It has two stable states and outputs Q and Q′; a trigger or clock pulse changes the state.
- A **register** is a group of n flip-flops that stores an n-bit word. The CPU's registers hold the data and instructions it is working on right now.
- A **counter** is a register that counts clock pulses. An n-bit binary counter counts 0 to 2^n−1 and then wraps around; its **modulus** is 2^n. Uses: digital clocks and watches, frequency division, counting events.

### 10. Digital devices

> **In simple words:** Every phone, calculator and computer is built from the same small parts in this chapter, millions of them packed on one chip.

*Video: devices (see videos.md, or play it on the web page)*

Digital devices process signals that take only two levels, unlike analog signals that vary smoothly. Computers, phones, calculators, digital cameras, SSDs and printers are all built from the same parts: gates combined into encoders, decoders, multiplexers, adders, flip-flops, registers and counters, packed into ICs.
