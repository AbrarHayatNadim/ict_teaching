# Number Systems and Digital Devices: Worked examples

## Worked examples (board style)

Click an example to see the solution step by step.

**1. Convert (110101.101)_2 to decimal.**

1. Whole part: 1×2^5 + 1×2^4 + 0×2^3 + 1×2^2 + 0×2^1 + 1×2^0 = 32 + 16 + 4 + 1 = 53
2. Fraction: 1×2^−1 + 0×2^−2 + 1×2^−3 = 0.5 + 0.125 = 0.625
3. Answer: (110101.101)_2 = (53.625)_10

**2. Convert (125)_10 to binary.**

1. 125 ÷ 2 = 62 r 1; 62 ÷ 2 = 31 r 0; 31 ÷ 2 = 15 r 1; 15 ÷ 2 = 7 r 1; 7 ÷ 2 = 3 r 1; 3 ÷ 2 = 1 r 1; 1 ÷ 2 = 0 r 1
2. Read the remainders from bottom to top: 1111101
3. Check: 64 + 32 + 16 + 8 + 4 + 1 = 125. Answer: (1111101)_2

**3. Convert (0.6875)_10 to binary.**

1. 0.6875 × 2 = 1.375 → 1
2. 0.375 × 2 = 0.75 → 0
3. 0.75 × 2 = 1.5 → 1
4. 0.5 × 2 = 1.0 → 1 (fraction is now 0, stop)
5. Read from top to bottom: (0.1011)_2. Check: 0.5 + 0.125 + 0.0625 = 0.6875

**4. Convert (3A7)_16 to octal.**

1. Each hex digit to 4 bits: 3 = 0011, A = 1010, 7 = 0111 → 0011 1010 0111
2. Regroup in 3s from the right: 001 110 100 111
3. Each group to an octal digit: 1 6 4 7. Answer: (1647)_8
4. Check through decimal: 3×256 + 10×16 + 7 = 935 and 1×512 + 6×64 + 4×8 + 7 = 935

**5. Convert (725)_8 to hexadecimal.**

1. Each octal digit to 3 bits: 7 = 111, 2 = 010, 5 = 101 → 111010101
2. Regroup in 4s from the right, padding on the left: 0001 1101 0101
3. Answer: (1D5)_16 (both equal 469 in decimal)

**6. Find the 8-bit 2's complement representation of −45.**

1. +45 in 8 bits: 00101101
2. 1's complement (invert every bit): 11010010
3. Add 1: 11010011
4. Answer: −45 = 11010011. The MSB is 1, so it is negative.

**7. Find 18 − 30 using 8-bit 2's complement.**

1. 18 = 00010010, 30 = 00011110
2. −30: 1's complement 11100001, add 1 → 11100010
3. Add: 00010010 + 11100010 = 11110100 (no carry out)
4. MSB is 1, so the result is negative. Its 2's complement: 00001011 + 1 = 00001100 = 12
5. Answer: −12

**8. Write 2026 in BCD and in binary. Which needs more bits?**

1. BCD, digit by digit: 2 = 0010, 0 = 0000, 2 = 0010, 6 = 0110 → 0010 0000 0010 0110 (16 bits)
2. Binary: 2026 = 11111101010 (11 bits)
3. BCD needs more bits, but each group converts straight back to a decimal digit, which is why calculators and digital clocks use it.

**9. Prove x + x′y = x + y.**

1. x + x′y = (x + x′)(x + y)   [distributive law: x + yz = (x + y)(x + z)]
2. = 1 · (x + y)   [complement law: x + x′ = 1]
3. = x + y   [identity law]. Proved. (Check it in the truth-table demo.)

**10. Simplify F = xy + xy′ + x′y.**

1. F = x(y + y′) + x′y = x · 1 + x′y = x + x′y
2. = x + y (by example 9)
3. Three AND gates and two OR gates shrink to a single OR gate.

**11. Three judges vote yes (1) or no (0). Design a circuit whose lamp lights when at least two vote yes.**

1. Truth table: the output is 1 in rows 011, 101, 110 and 111.
2. Expression: F = xy + yz + zx
3. Circuit: three 2-input AND gates (xy, yz, zx) feeding one 3-input OR gate.
4. Notice that this is exactly C_out of a full adder: a carry appears when at least two of the three bits are 1.

**12. Build NOT, AND and OR gates using only NAND gates.**

1. NOT: join both inputs of a NAND: (x·x)′ = x′
2. AND: a NAND followed by a NAND-as-NOT: ((xy)′)′ = xy
3. OR: invert each input with a NAND, then NAND them: (x′·y′)′ = x + y (De Morgan). That uses 3 NAND gates.
