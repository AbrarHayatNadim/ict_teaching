# HSC Chapter 3: Number Systems and Digital Devices

Follows NCTB HSC ICT textbook pages 79–113 (2025–26 revision). All content is original.

**Web page with interactive demos:** https://abrarhayatnadim.github.io/teaching/hsc-3/

| File | Contents |
|---|---|
| [videos.md](videos.md) | Scripts of the 10 topic videos, one per topic, with the stop-and-answer questions |
| [notes.md](notes.md) | Plain-words summary of each topic, then notes: number systems, conversions, binary arithmetic, 2's complement, codes, Boolean algebra, gates, adders, flip-flops, registers, counters |
| [examples.md](examples.md) | 12 board-style worked examples with step-by-step solutions |
| [questions.md](questions.md) | 15 multiple-choice questions and 3 creative questions, with answers |
| [faq.md](faq.md) | Questions students often ask |
| [code/](code/) | C programs: base conversion, 2's complement subtraction, full-adder truth table, 4-bit ripple adder |

Interactive demos on the web page: number converter with full working, signed-number lab, ASCII/Unicode/BCD explorer,
truth tables and proofs, logic gate playground, step-by-step 4-bit adder, binary counter.

## Run the code

```bash
cd code
gcc base_convert.c -o base_convert && ./base_convert
gcc twos_complement.c -o twos_complement && echo "18 30" | ./twos_complement
gcc truth_table.c -o truth_table && ./truth_table
gcc ripple_adder.c -o ripple_adder && echo "11 7" | ./ripple_adder
```
