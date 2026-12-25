# Communication Systems and Networking: lesson video scripts

Each topic on the web page starts with a short interactive video. These are the words of every scene, so the lesson can also be told in class without a screen. Questions marked **Your turn** stop the video until the student answers.

## 1. Five parts of every message

1. Sending a letter needs a writer, a post box, a road, a post office and a reader. Data communication needs the same five parts.
2. The **source** makes the message, for example your voice into a microphone. The **transmitter**, your phone, turns it into a signal.
3. The signal travels through a **medium**: cable, fibre or radio waves. The **receiver** turns it back, and it reaches the **destination**.
4. On the way, unwanted signals called **noise** can creep in, like crackle on a radio. Good systems detect and correct it.
   - **Your turn:** In a phone call, the radio waves and cables are the… (source / medium / destination). Answer: **medium**. The medium carries the signal.

## 2. Bandwidth: the width of the pipe

1. Think of data as water in a pipe. A thin pipe lets a little water through each second; a wide pipe lets much more.
2. **Bandwidth** is how many bits pass each second: bps, kbps (thousand), Mbps (million), Gbps (billion).
3. Careful: file sizes are in **bytes**, and 1 byte = 8 bits. A 20 Mbps line downloads about 2.5 megabytes each second.
   - **Your turn:** How many bits are in one byte? (4 / 8 / 10). Answer: **8**. So MBps = 8 × Mbps.

## 3. Parallel and serial transmission

1. **Parallel**: eight lanes side by side, eight bits travel together. Fast, but only for short distances, like inside a computer.
2. **Serial**: one lane, bits one after another. Cheaper and reliable over long distances. USB is serial.
3. Serial comes in three kinds. **Asynchronous**: one character at a time with a start and stop bit, like typing. **Synchronous**: big blocks in a steady stream. **Isochronous**: steady timing for live audio and video.
   - **Your turn:** A keyboard sends data using… (asynchronous / synchronous / parallel). Answer: **asynchronous**. Each key press is one character with start and stop bits.

## 4. Simplex, half duplex and full duplex

1. **Simplex**: one way only. The radio talks to you; you cannot talk back. A keyboard only sends to the computer.
2. **Half duplex**: both can talk, but one at a time, like a walkie-talkie: 'Over!'
3. **Full duplex**: both talk at the same time, like a phone call.
4. By receivers: **unicast** to one person, **broadcast** to everyone (TV), **multicast** to a chosen group (group chat).
   - **Your turn:** A walkie-talkie uses… (simplex / half duplex / full duplex). Answer: **half duplex**. Both can speak, but not at the same time.

## 5. Cables: copper and glass

1. **Twisted pair**: copper wires twisted in pairs so they cancel interference. Cheap, up to about 100 metres. The usual office and school cable.
2. **Coaxial**: a copper centre, insulation, a metal mesh shield and an outer jacket, all around one axis. Used for cable TV.
3. **Optical fibre**: light inside a glass core. The cladding around it bends light back in, so it bounces along for kilometres. Huge bandwidth, no electrical noise.
4. **Single-mode** fibre has a tiny core and one light path, for long distances. **Multi-mode** has a wider core and many paths, for short distances.
   - **Your turn:** Which cable is not affected by electrical noise? (Twisted pair / Coaxial / Optical fibre). Answer: **Optical fibre**. It carries light, not electricity.

## 6. Wireless: invisible waves

1. **Radio waves** spread in all directions and pass through walls, like sound across a field. Good for broadcasting.
2. **Microwaves** travel in a straight line, like a torch beam, so towers must see each other: **line of sight**. On the ground, towers stand every 40 to 50 km.
3. To cross oceans and mountains, microwaves go up to a **satellite** 36,000 km high and back down. **Infrared** is the short beam of a TV remote.
   - **Your turn:** Which waves need line of sight? (Radio / Microwave). Answer: **Microwave**. They travel in straight lines.

## 7. Bluetooth, Wi-Fi and WiMAX

1. **Bluetooth** links things on your desk, a few metres away: earbuds, mouse, phone. Up to 8 devices form a **piconet**.
2. **Wi-Fi** covers a home or campus, tens to hundreds of metres: a wireless LAN. No licence needed, but protect it with a password.
3. **WiMAX** can cover a whole town, 10 to 50 km, from one tower: a wireless MAN.
   - **Your turn:** Which covers the largest area? (Bluetooth / Wi-Fi / WiMAX). Answer: **WiMAX**. Up to about 50 km.

## 8. Mobile networks and the five generations

1. The country is divided into small areas called **cells**, each with a tower. As you travel, your call is handed from tower to tower, like a relay race.
2. Watch: you move, and the next tower takes over without dropping the call.
3. 1G: voice only, analog. 2G: digital calls and SMS. 3G: video calls, mobile internet. 4G: fast HD video. 5G: very fast with almost no delay, for IoT.
   - **Your turn:** Which generation brought SMS? (1G / 2G / 4G). Answer: **2G**. 2G was the first digital generation.

## 9. Networks: small to world-wide

1. A network is computers holding hands so they can share: one printer for a whole office, one internet line for a whole house.
2. By size: **PAN** around you, **LAN** a building, **CAN** a campus, **MAN** a city, **WAN** the world. The internet is the biggest WAN.
3. **Peer-to-peer**: all computers equal. **Client-server**: one powerful server serves many clients, like a teacher answering students.
   - **Your turn:** A network covering a whole city is a… (LAN / MAN / PAN). Answer: **MAN**. Metropolitan area network.

## 10. Network devices: the traffic system

1. A **hub** shouts every message to all computers, like a loudspeaker. A **switch** delivers each message only to the right computer, like a postman.
2. A **router** joins different networks and finds the best route, like a traffic police at a big crossing. A **gateway** joins networks that speak different 'languages'.
3. A **modem** changes digital signals to analog and back for phone lines. A **repeater** boosts weak signals. A **NIC** connects a computer to the network.
   - **Your turn:** Which device sends data only to the computer it is meant for? (Hub / Switch / Repeater). Answer: **Switch**. It uses each computer's MAC address.

## 11. Topologies: the shape of a network

1. **Bus**: everyone on one road, the backbone. Cheap, but if the road breaks, everything stops.
2. **Ring**: each joined to the next in a circle. No central server, but one failure can break the ring.
3. **Star**: every computer has its own cable to a central switch. One computer failing does not affect the others, but if the switch fails, all stop.
4. **Mesh**: everyone joined to everyone. Very reliable, but costly: n computers need n(n−1)/2 cables. Six computers need 15!
   - **Your turn:** In which topology does one computer failing NOT affect the others? (Ring / Star / Bus backbone). Answer: **Star**. Each computer has its own link to the switch.

## 12. Cloud computing: power from the grid

1. You don't build a power plant at home; you use electricity from the grid and pay for what you use. **Cloud computing** does the same with computers.
2. Three ways to rent: **IaaS** rents whole virtual computers, **PaaS** rents a ready workshop for building apps, **SaaS** rents finished apps like Google Drive.
3. Benefits: grow or shrink any time, pay as you go, no maintenance. Risks: you don't know where your data is kept, so privacy and security matter.
   - **Your turn:** Google Drive is an example of… (IaaS / PaaS / SaaS). Answer: **SaaS**. You use finished software over the internet.
