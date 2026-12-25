# Communication Systems and Networking: Notes

## Lessons: video, simple words and notes

Press play on a video, or step through it with the arrows. Each video stops with a question for you. Tick “Read aloud” to hear it.

### 1. Communication system and data communication

> **In simple words:** Every message needs five things, like sending a letter: someone who writes it, a post box that sends it, a road it travels on, a post office that receives it, and the person who reads it.

*Video: comm (see videos.md, or play it on the web page)*

- A **communication system** shares information between people or machines through some medium. **Data communication** is exchanging data between two points electronically, securely and efficiently.
- Components: **source** (data + input transducer: microphone, camera, keyboard) → **transmitter** (radio/TV station, phone, modem, router) → **medium** (cable, fibre, radio, microwave) → **receiver** (phone, modem, router) → **destination** (output transducer: speaker, screen, computer).
- Unwanted electrical signals added on the way are **noise**; good systems correct it.

### 2. Bandwidth

> **In simple words:** Bandwidth is the width of a water pipe: the wider the pipe, the more water flows each second. A wider data 'pipe' carries more bits each second.

*Video: bw (see videos.md, or play it on the web page)*

- **Bandwidth** is the rate of data transfer, measured in **bits per second (bps)**: kbps (1,000 bps), Mbps (1,000,000 bps), Gbps (1,000,000,000 bps).
- 1 byte = 8 bits, so 1 MBps (megabyte per second) = 8 Mbps.
- Bandwidth depends on the medium and the equipment: optical fibre carries far more than telephone cable. Many users share a network's bandwidth.

### 3. Data transmission methods: parallel and serial

> **In simple words:** Parallel transmission is eight lanes of traffic side by side; serial is one lane, cars one after another. Serial is slower per wire, but cheaper and more reliable over long distances.

*Video: method (see videos.md, or play it on the web page)*

- **Parallel**: several bits sent at once over several wires (for example 8 bits on 8 lines). Fast, but suitable only for short distances (inside computers, old printer cables).
- **Serial**: one bit after another over a single channel. Less noise and cheaper; used for long distances and by **USB**.
- **Bit synchronisation**: sender and receiver must agree when each bit starts and ends. Serial transmission comes in three types:

| Type | How | Example |
|---|---|---|
| Asynchronous | One character (8 bits) at a time, each with a **start bit** and **stop bit**; gaps between characters can vary. Cheap, slow. | Keyboard |
| Synchronous | Data stored and sent in blocks with a header and trailer; a continuous stream. Faster, needs memory. | Networks, TV |
| Isochronous | A mix: continuous data with a fixed time for each piece, no start/stop bits. | Live audio and video calls |

### 4. Transmission modes

> **In simple words:** A radio broadcast only talks to you (simplex); a walkie-talkie lets both talk but one at a time (half duplex); a phone call lets both talk together (full duplex).

*Video: mode (see videos.md, or play it on the web page)*

| Mode | Direction | Examples |
|---|---|---|
| Simplex | One way only | Keyboard → computer, radio, TV |
| Half duplex | Both ways, one at a time | Walkie-talkie, fax |
| Full duplex | Both ways at the same time | Telephone, mobile call, most networks |

By number of receivers (data distribution): **unicast** (one sender, one receiver, for example a phone call), **broadcast** (one to everyone, radio and TV), **multicast** (one to a selected group, video conferences, group chat).

### 5. Wired media: twisted pair, coaxial and optical fibre

> **In simple words:** Copper cables carry data as electricity; optical fibre carries it as flashes of light inside a glass thread thinner than a hair, much faster and over much longer distances.

*Video: wired (see videos.md, or play it on the web page)*

- **Twisted pair**: pairs of copper wires twisted together to reduce interference; **UTP** (unshielded) and **STP** (shielded). Up to about 100 m, 10 Mbps–1 Gbps. Used in offices, schools, homes.
- **Coaxial**: a central copper conductor, insulator, braided metal shield and outer jacket, all sharing one axis. Better than twisted pair; used for cable TV and labs. Thinnet (10BASE-2, about 185 m) and thicknet (10BASE-5, about 500 m).
- **Optical fibre**: a glass **core** surrounded by **cladding** with lower refractive index, so light keeps reflecting inside (total internal reflection). Immune to electrical noise, huge bandwidth, very long distance, but fragile and costly. **Single-mode** (core 8–12 µm, one path, long distance, lasers at 1300–1500 nm) and **multi-mode** (core 50–100 µm, many paths, short distance).

### 6. Wireless media: radio, microwave and infrared

> **In simple words:** Wireless media are invisible waves. Radio waves spread everywhere like sound in a field; microwaves go in a straight line like a torch beam; infrared is the beam from a TV remote.

*Video: wireless (see videos.md, or play it on the web page)*

- **Radio waves** (about 3 kHz–300 GHz in the textbook's grouping): spread in all directions, pass obstacles, bounce off the ionosphere; used for broadcasting.
- **Microwaves** (about 300 MHz–300 GHz): travel in a straight line, so transmitter and receiver need **line of sight**. **Terrestrial**: towers on hills or buildings, relays every 40–50 km. **Satellite**: geostationary satellites about 36,000 km up relay signals; VSAT dishes connect to them.
- **Infrared** (about 300 GHz–400 THz): very short range, cannot pass walls; TV remotes.
- Wireless communication enables mobile phones, IoT, tracking and video conferencing.

### 7. Bluetooth, Wi-Fi and WiMAX

> **In simple words:** Bluetooth links things on your desk; Wi-Fi covers a house or campus; WiMAX can cover a whole town from one tower.

*Video: wtech (see videos.md, or play it on the web page)*

|  | Bluetooth | Wi-Fi | WiMAX |
|---|---|---|---|
| IEEE standard | 802.15 | 802.11 | 802.16 |
| Frequency | 2.4–2.45 GHz | 2.4–5 GHz | 2–66 GHz |
| Range | about 3–10 m | tens to a few hundred metres | 10–50 km |
| Network | WPAN (piconet) | WLAN | WMAN |

- **Bluetooth**: short range, low power; a **piconet** has one master and up to 7 slaves (8 devices); several piconets form a **scatternet**.
- **Wi-Fi** (Wireless Fidelity): no licence needed, works anywhere with a Wi-Fi device, but open networks bring security risks.
- **WiMAX** (Worldwide Interoperability for Microwave Access): a base station and outdoor towers serve many users over a wide area; needs a licence and is costly.

### 8. Mobile communication and generations

> **In simple words:** A mobile network divides the country into small areas called cells, each with a tower. As you move, your call is handed from one tower to the next, like a relay race.

*Video: mobile (see videos.md, or play it on the web page)*

- The service area is divided into **cells**, each with a base station (BTS tower). Calls pass through a switching station to the receiver's cell. Hence “cellular” phones.

| Generation | Years (textbook) | Key features |
|---|---|---|
| 1G | 1979–1990 | Analog voice only; Motorola DynaTAC; no roaming. |
| 2G | 1991–2000 | Digital (GSM, CDMA); SMS, MMS, roaming. |
| 3G | 2001–2008 | Packet switching; video calls, mobile internet (about 2 Mbps); WCDMA, UMTS. |
| 4G | 2009–2020 | All-IP, LTE; up to about 100 Mbps moving; HD streaming, VoIP. |
| 5G | 2020– | 5G NR, MIMO; much faster, very low delay; IoT, 4K streaming. |

### 9. Computer networks and their types

> **In simple words:** A network is computers holding hands so they can share: one printer for a whole office, one internet line for a whole house, one file for many people.

*Video: net (see videos.md, or play it on the web page)*

- A **computer network** is a set of connected devices that share **resources**: information, software (one licence for many users), hardware (a shared printer).
- **By area**: **PAN** (around one person, about 10 m: phone, laptop, earbuds); **LAN** (a building or floor, up to about 1 km); **CAN** (several LANs on a campus, 1–5 km); **MAN** (a city, up to about 50 km); **WAN** (countries and continents; the internet is the largest WAN).
- **By structure**: **peer-to-peer** (all computers equal, no server); **client-server** (central server stores data and serves clients; centralised or distributed); **hybrid**.
- **By ownership**: **public** (anyone can join, such as the internet) and **private** (only permitted users, such as an office LAN).

### 10. Network devices

> **In simple words:** Network devices are the traffic system of data: some just shout to everyone (hub), some deliver to the right door (switch), some find the best route between towns (router), and some translate between languages (gateway).

*Video: dev (see videos.md, or play it on the web page)*

| Device | Job |
|---|---|
| Modem | MOdulator-DEModulator: converts digital signals to analog and back for telephone lines. |
| Hub | Connects computers in a LAN and sends every signal to all of them; no intelligence; nearly obsolete. |
| Switch | Like a hub but sends data only to the right computer, using its MAC address; fewer collisions; 8, 16, 24 or 48 ports. |
| Router | Connects different networks (LANs into a WAN); finds the best path for data using IP addresses; can filter data. |
| Gateway | Connects networks that use different protocols; a “protocol converter”. |
| Repeater | Amplifies a weak signal so it can travel further. |
| NIC | Network interface card: connects a computer to a network; now usually built in. |

### 11. Network topologies

> **In simple words:** Topology is the shape of the network: a single road (bus), a circle (ring), spokes of a wheel (star), branches of a tree, or everyone joined to everyone (mesh).

*Video: topo (see videos.md, or play it on the web page)*

| Topology | Shape | Good | Bad |
|---|---|---|---|
| Bus | All on one backbone cable with terminators | Cheap, easy, little cable | Backbone fault stops all; collisions; slower with more nodes |
| Ring | Each joined to the next in a circle; data goes one way | No server, no collisions, equal access | One failure breaks the ring; adding nodes disrupts it |
| Star | All joined to a central hub or switch | Easy to find faults; one node failing does not affect others | Hub failure stops all; more cable |
| Tree | Stars joined in levels (hierarchy) | Easy to expand by branches | Root failure disconnects all; complex |
| Mesh | Every device joined to every other | Very reliable, fast, secure | Costly: n devices need **n(n−1)/2** cables |
| Hybrid | A mix of the above (the internet) | Flexible | Complex, costly |

### 12. Cloud computing

> **In simple words:** Cloud computing is like using electricity from the grid instead of owning a generator: you use computers, storage and software over the internet and pay only for what you use.

*Video: cloud (see videos.md, or play it on the web page)*

- **Cloud computing**: delivering computing services (servers, storage, databases, software, networking, AI) over the internet, paying as you use.
- Types: **private cloud** (one organisation owns and controls it), **public cloud** (shared, open to the public, for example from Amazon, Google, Microsoft), **hybrid cloud** (a mix).
- Service models: **IaaS** (infrastructure: rent virtual machines, for example Amazon EC2); **PaaS** (platform: ready environment to build apps, for example Microsoft Azure, Google App Engine); **SaaS** (software: use apps online, for example Google Drive, Dropbox); NaaS (network as a service).
- Benefits: flexible and scalable, on demand, pay as you go, opportunities for entrepreneurs. Risks: data ownership, privacy and security; you do not know where your data is kept.
