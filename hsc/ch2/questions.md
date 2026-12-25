# Communication Systems and Networking: Practice questions

## Questions and answers

### Multiple choice

Click an answer for instant feedback.

**1. What is the unit of data transfer rate?**  
a. Band meter  b. Bandwidth  c. Data transmission  d. Data connection  
Answer: b. Bandwidth. Bandwidth, measured in bits per second.

**2. A group SMS is…**  
a. unicast  b. multicast  c. broadcast  d. telecast  
Answer: b. multicast. One sender to a selected group.

**3. Which device can perform data filtering?**  
a. Hub  b. Switch  c. Repeater  d. Router  
Answer: d. Router. Routers can filter traffic between networks.

**4. 1 MBps equals…**  
a. 1 Mbps  b. 8 Mbps  c. 1000 bps  d. 8 kbps  
Answer: b. 8 Mbps. 1 byte = 8 bits.

**5. Which serial method sends a start bit and a stop bit with each character?**  
a. Synchronous  b. Asynchronous  c. Isochronous  d. Parallel  
Answer: b. Asynchronous. Used by keyboards.

**6. A walkie-talkie uses…**  
a. simplex  b. half duplex  c. full duplex  d. broadcast only  
Answer: b. half duplex. Both can talk, but one at a time.

**7. In optical fibre, light stays inside the core because of…**  
a. total internal reflection  b. magnetism  c. the copper shield  d. infrared  
Answer: a. total internal reflection. The cladding has a lower refractive index.

**8. Which wave needs line of sight?**  
a. Radio  b. Microwave  c. Sound  d. None  
Answer: b. Microwave. Microwaves travel in straight lines.

**9. A Bluetooth piconet can have at most…**  
a. 2 devices  b. 8 devices  c. 16 devices  d. 100 devices  
Answer: b. 8 devices. One master and up to seven slaves.

**10. The IEEE standard for Wi-Fi is…**  
a. 802.3  b. 802.11  c. 802.15  d. 802.16  
Answer: b. 802.11. 802.15 is Bluetooth, 802.16 WiMAX.

**11. SMS was introduced with…**  
a. 1G  b. 2G  c. 3G  d. 4G  
Answer: b. 2G. 2G brought digital calls and SMS.

**12. Laptops in one room connected without wires form a…**  
a. WLAN  b. WMAN  c. WPAN  d. WWAN  
Answer: a. WLAN. A wireless local area network.

**13. Which device sends data only to the correct computer using MAC addresses?**  
a. Hub  b. Switch  c. Repeater  d. Modem  
Answer: b. Switch. A hub sends to everyone.

**14. How many cables does a mesh network of 5 computers need?**  
a. 5  b. 10  c. 20  d. 25  
Answer: b. 10. 5 × 4 ÷ 2 = 10.

**15. Google Drive is an example of…**  
a. IaaS  b. PaaS  c. SaaS  d. NaaS  
Answer: c. SaaS. Software used over the internet.

### Short questions

**1. What is bandwidth?**

The amount of data that can be transferred per second, measured in bits per second (bps, kbps, Mbps, Gbps).

**2. What is modulation?**

Changing a carrier signal so it carries data; a modem modulates digital data into analog signals and demodulates them back.

**3. What is full duplex?**

A mode in which data flows in both directions at the same time, as in a telephone call.

**4. What is a NIC?**

A network interface card: hardware that connects a computer to a network.

**5. What is cloud computing?**

Using computing services such as storage, servers and software over the internet, paying only for what you use.

### Creative questions

Board format: (a) knowledge, (b) understanding, (c) application, (d) higher-order thinking. Try first, then open the solution.

> **Question 1.** Shawpna shares a file with her colleague Arif on the fifth floor without leaving her seat. Later she sends the file to a colleague in another country. (a) What is full duplex? (b) Explain how data is sent in blocks as packets. (c) Explain the network Shawpna used to send the file to Arif. (d) “The second network is better than the one used with Arif.” Do you agree? Explain.

**Solution to question 1**

1. (a) Two-way communication at the same time.
2. (b) In synchronous/packet transmission, data is divided into blocks (packets) with a header (addresses, order) and trailer (error check); each packet travels the network, and the receiver reassembles them.
3. (c) Computers in the same building connected through switches form a LAN, probably client-server or peer-to-peer, using twisted pair or Wi-Fi.
4. (d) Not 'better' in general: the WAN (internet) reaches across countries, but it is slower, costlier and less secure. The LAN is faster, cheaper and more private for nearby colleagues. Each suits its purpose.

> **Question 2.** College Y has three buildings for Humanities, Business Studies and Science, each with its own network. The principal wants one network, but the buildings are far apart and new cables are not possible. (a) What is bandwidth? (b) Describe automatic software update and maintenance in the cloud. (c) Explain the college's current network system. (d) Which network system should the principal use? Explain.

**Solution to question 2**

1. (a) The rate of data transfer, in bits per second.
2. (b) In SaaS, the provider updates and maintains the software on its servers; users always get the latest version without installing anything.
3. (c) Each building has its own LAN; the three LANs are separate, so they cannot share files or devices.
4. (d) A wireless CAN: link the three LANs with point-to-point wireless (microwave or Wi-Fi bridges/WiMAX) and routers, making one campus network. Cloud services could also let all departments share data. This avoids digging cables and lets resources be shared.

> **Question 3.** An educational institution connected computers on several floors. One day a single computer stopped working and the whole network went down. (a) What is a NIC? (b) Explain wireless communication. (c) Which topology was the institution using? (d) Which topology should it use to avoid disruption? Justify.

**Solution to question 3**

1. (a) A network interface card that connects a computer to a network.
2. (b) Data carried by radio waves, microwaves or infrared without cables, as in Wi-Fi, Bluetooth and mobile networks.
3. (c) Ring topology, where each computer passes data to the next, so one failure breaks the circle.
4. (d) Star (or tree for several floors): each computer has its own link to a switch, so one failed computer does not affect others, and faults are easy to find. For critical systems, a mesh gives even more reliability at higher cost.
