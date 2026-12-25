# Communication Systems and Networking: Worked examples

## Solved examples

Think about the answer first, then click to see it worked out.

**1. Name the five parts of data communication when you send a voice message from your phone to a friend.**

1. Source: your voice through the phone's microphone (input transducer).
2. Transmitter: your phone.
3. Medium: radio waves to the tower, then cables and fibre.
4. Receiver: your friend's phone.
5. Destination: the speaker (output transducer) and your friend.

**2. How long does it take to download a 100 MB file at 20 Mbps?**

1. Change bytes to bits: 100 MB = 100 × 8 = 800 megabits.
2. Time = 800 ÷ 20 = **40 seconds** (ignoring overheads).

**3. Why is serial transmission used for long distances even though parallel is faster?**

1. Parallel needs many wires; over long distances the bits on different wires arrive at slightly different times (skew) and pick up interference.
2. Serial needs only one channel, is cheaper and more reliable, so it suits long distances (and USB).

**4. Classify: (i) TV broadcast (ii) walkie-talkie (iii) mobile phone call (iv) keyboard to computer.**

1. (i) Simplex (and broadcast)
2. (ii) Half duplex
3. (iii) Full duplex (and unicast)
4. (iv) Simplex

**5. Why is optical fibre preferred for the backbone between Dhaka and Chattogram?**

1. It carries enormous bandwidth.
2. Light signals are not affected by electrical noise or lightning.
3. Signals travel very long distances with little loss, so fewer repeaters are needed.

**6. Humaira's father printed from his computer to a printer shared by the office and talked to an officer abroad. Which network types are involved?**

1. The shared office printer and computers form a LAN.
2. Talking to an officer in another country uses a WAN (the internet).

**7. A mesh network has 6 computers. How many cables are needed?**

1. Cables = n(n−1)/2 = 6 × 5 ÷ 2 = **15**.
2. That is why mesh is reliable but costly.

**8. A college's whole network stopped when one computer failed. Which topology was it probably using, and what should it use instead?**

1. Probably a ring topology, where one failed node breaks the whole circle (or a bus whose backbone failed).
2. A star topology is better: if one computer fails, the others continue, and faults are easy to find at the central switch.

**9. Kamal Reza connected his branch offices across Dhaka and wants to switch to optical fibre. What network is this, and what will change?**

1. Offices across one city form a MAN.
2. Optical fibre will increase bandwidth (speed), though installation costs more.
