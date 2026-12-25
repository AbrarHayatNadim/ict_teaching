CH = dict(
    slug="hsc-2", level="HSC", num=2, repo="hsc/ch2", pages="43&ndash;78",
    title="Communication Systems and Networking",
    tagline="How data travels: communication systems, bandwidth, serial and parallel transmission, simplex to full duplex, cables and wireless media, Bluetooth, Wi-Fi, WiMAX, mobile generations, computer networks, network devices, topologies and cloud computing.",
    extra_js=["demos.js"],
    topics=[
        dict(id="t-comm", video="comm", title="Communication system and data communication",
             simple="Every message needs five things, like sending a letter: someone who writes it, a post box that sends it, a road it travels on, a post office that receives it, and the person who reads it.",
             notes="""<ul><li>A <b>communication system</b> shares information between people or machines through some medium. <b>Data communication</b> is exchanging data between two points electronically, securely and efficiently.</li>
        <li>Components: <b>source</b> (data + input transducer: microphone, camera, keyboard) &rarr; <b>transmitter</b> (radio/TV station, phone, modem, router) &rarr; <b>medium</b> (cable, fibre, radio, microwave) &rarr; <b>receiver</b> (phone, modem, router) &rarr; <b>destination</b> (output transducer: speaker, screen, computer).</li>
        <li>Unwanted electrical signals added on the way are <b>noise</b>; good systems correct it.</li></ul>"""),
        dict(id="t-bw", video="bw", title="Bandwidth",
             simple="Bandwidth is the width of a water pipe: the wider the pipe, the more water flows each second. A wider data 'pipe' carries more bits each second.",
             notes="""<ul><li><b>Bandwidth</b> is the rate of data transfer, measured in <b>bits per second (bps)</b>: kbps (1,000 bps), Mbps (1,000,000 bps), Gbps (1,000,000,000 bps).</li>
        <li>1 byte = 8 bits, so 1 MBps (megabyte per second) = 8 Mbps.</li>
        <li>Bandwidth depends on the medium and the equipment: optical fibre carries far more than telephone cable. Many users share a network's bandwidth.</li></ul>"""),
        dict(id="t-method", video="method", title="Data transmission methods: parallel and serial",
             simple="Parallel transmission is eight lanes of traffic side by side; serial is one lane, cars one after another. Serial is slower per wire, but cheaper and more reliable over long distances.",
             notes="""<ul><li><b>Parallel</b>: several bits sent at once over several wires (for example 8 bits on 8 lines). Fast, but suitable only for short distances (inside computers, old printer cables).</li>
        <li><b>Serial</b>: one bit after another over a single channel. Less noise and cheaper; used for long distances and by <b>USB</b>.</li>
        <li><b>Bit synchronisation</b>: sender and receiver must agree when each bit starts and ends. Serial transmission comes in three types:</li></ul>
      <table class="tt"><tr><th>Type</th><th>How</th><th>Example</th></tr>
      <tr><td>Asynchronous</td><td>One character (8 bits) at a time, each with a <b>start bit</b> and <b>stop bit</b>; gaps between characters can vary. Cheap, slow.</td><td>Keyboard</td></tr>
      <tr><td>Synchronous</td><td>Data stored and sent in blocks with a header and trailer; a continuous stream. Faster, needs memory.</td><td>Networks, TV</td></tr>
      <tr><td>Isochronous</td><td>A mix: continuous data with a fixed time for each piece, no start/stop bits.</td><td>Live audio and video calls</td></tr></table>"""),
        dict(id="t-mode", video="mode", title="Transmission modes",
             simple="A radio broadcast only talks to you (simplex); a walkie-talkie lets both talk but one at a time (half duplex); a phone call lets both talk together (full duplex).",
             notes="""<table class="tt"><tr><th>Mode</th><th>Direction</th><th>Examples</th></tr>
      <tr><td>Simplex</td><td>One way only</td><td>Keyboard &rarr; computer, radio, TV</td></tr>
      <tr><td>Half duplex</td><td>Both ways, one at a time</td><td>Walkie-talkie, fax</td></tr>
      <tr><td>Full duplex</td><td>Both ways at the same time</td><td>Telephone, mobile call, most networks</td></tr></table>
      <p>By number of receivers (data distribution): <b>unicast</b> (one sender, one receiver, for example a phone call), <b>broadcast</b> (one to everyone, radio and TV), <b>multicast</b> (one to a selected group, video conferences, group chat).</p>"""),
        dict(id="t-wired", video="wired", title="Wired media: twisted pair, coaxial and optical fibre",
             simple="Copper cables carry data as electricity; optical fibre carries it as flashes of light inside a glass thread thinner than a hair, much faster and over much longer distances.",
             notes="""<ul><li><b>Twisted pair</b>: pairs of copper wires twisted together to reduce interference; <b>UTP</b> (unshielded) and <b>STP</b> (shielded). Up to about 100 m, 10 Mbps&ndash;1 Gbps. Used in offices, schools, homes.</li>
        <li><b>Coaxial</b>: a central copper conductor, insulator, braided metal shield and outer jacket, all sharing one axis. Better than twisted pair; used for cable TV and labs. Thinnet (10BASE-2, about 185 m) and thicknet (10BASE-5, about 500 m).</li>
        <li><b>Optical fibre</b>: a glass <b>core</b> surrounded by <b>cladding</b> with lower refractive index, so light keeps reflecting inside (total internal reflection). Immune to electrical noise, huge bandwidth, very long distance, but fragile and costly. <b>Single-mode</b> (core 8&ndash;12 &micro;m, one path, long distance, lasers at 1300&ndash;1500 nm) and <b>multi-mode</b> (core 50&ndash;100 &micro;m, many paths, short distance).</li></ul>"""),
        dict(id="t-wireless", video="wireless", title="Wireless media: radio, microwave and infrared",
             simple="Wireless media are invisible waves. Radio waves spread everywhere like sound in a field; microwaves go in a straight line like a torch beam; infrared is the beam from a TV remote.",
             notes="""<ul><li><b>Radio waves</b> (about 3 kHz&ndash;300 GHz in the textbook's grouping): spread in all directions, pass obstacles, bounce off the ionosphere; used for broadcasting.</li>
        <li><b>Microwaves</b> (about 300 MHz&ndash;300 GHz): travel in a straight line, so transmitter and receiver need <b>line of sight</b>. <b>Terrestrial</b>: towers on hills or buildings, relays every 40&ndash;50 km. <b>Satellite</b>: geostationary satellites about 36,000 km up relay signals; VSAT dishes connect to them.</li>
        <li><b>Infrared</b> (about 300 GHz&ndash;400 THz): very short range, cannot pass walls; TV remotes.</li>
        <li>Wireless communication enables mobile phones, IoT, tracking and video conferencing.</li></ul>"""),
        dict(id="t-wtech", video="wtech", title="Bluetooth, Wi-Fi and WiMAX",
             simple="Bluetooth links things on your desk; Wi-Fi covers a house or campus; WiMAX can cover a whole town from one tower.",
             notes="""<table class="tt"><tr><th></th><th>Bluetooth</th><th>Wi-Fi</th><th>WiMAX</th></tr>
      <tr><td>IEEE standard</td><td>802.15</td><td>802.11</td><td>802.16</td></tr>
      <tr><td>Frequency</td><td>2.4&ndash;2.45 GHz</td><td>2.4&ndash;5 GHz</td><td>2&ndash;66 GHz</td></tr>
      <tr><td>Range</td><td>about 3&ndash;10 m</td><td>tens to a few hundred metres</td><td>10&ndash;50 km</td></tr>
      <tr><td>Network</td><td>WPAN (piconet)</td><td>WLAN</td><td>WMAN</td></tr></table>
      <ul><li><b>Bluetooth</b>: short range, low power; a <b>piconet</b> has one master and up to 7 slaves (8 devices); several piconets form a <b>scatternet</b>.</li>
        <li><b>Wi-Fi</b> (Wireless Fidelity): no licence needed, works anywhere with a Wi-Fi device, but open networks bring security risks.</li>
        <li><b>WiMAX</b> (Worldwide Interoperability for Microwave Access): a base station and outdoor towers serve many users over a wide area; needs a licence and is costly.</li></ul>"""),
        dict(id="t-mobile", video="mobile", title="Mobile communication and generations",
             simple="A mobile network divides the country into small areas called cells, each with a tower. As you move, your call is handed from one tower to the next, like a relay race.",
             notes="""<ul><li>The service area is divided into <b>cells</b>, each with a base station (BTS tower). Calls pass through a switching station to the receiver's cell. Hence &ldquo;cellular&rdquo; phones.</li></ul>
      <table class="tt"><tr><th>Generation</th><th>Years (textbook)</th><th>Key features</th></tr>
      <tr><td>1G</td><td>1979&ndash;1990</td><td>Analog voice only; Motorola DynaTAC; no roaming.</td></tr>
      <tr><td>2G</td><td>1991&ndash;2000</td><td>Digital (GSM, CDMA); SMS, MMS, roaming.</td></tr>
      <tr><td>3G</td><td>2001&ndash;2008</td><td>Packet switching; video calls, mobile internet (about 2 Mbps); WCDMA, UMTS.</td></tr>
      <tr><td>4G</td><td>2009&ndash;2020</td><td>All-IP, LTE; up to about 100 Mbps moving; HD streaming, VoIP.</td></tr>
      <tr><td>5G</td><td>2020&ndash;</td><td>5G NR, MIMO; much faster, very low delay; IoT, 4K streaming.</td></tr></table>"""),
        dict(id="t-net", video="net", title="Computer networks and their types",
             simple="A network is computers holding hands so they can share: one printer for a whole office, one internet line for a whole house, one file for many people.",
             notes="""<ul><li>A <b>computer network</b> is a set of connected devices that share <b>resources</b>: information, software (one licence for many users), hardware (a shared printer).</li>
        <li><b>By area</b>: <b>PAN</b> (around one person, about 10 m: phone, laptop, earbuds); <b>LAN</b> (a building or floor, up to about 1 km); <b>CAN</b> (several LANs on a campus, 1&ndash;5 km); <b>MAN</b> (a city, up to about 50 km); <b>WAN</b> (countries and continents; the internet is the largest WAN).</li>
        <li><b>By structure</b>: <b>peer-to-peer</b> (all computers equal, no server); <b>client-server</b> (central server stores data and serves clients; centralised or distributed); <b>hybrid</b>.</li>
        <li><b>By ownership</b>: <b>public</b> (anyone can join, such as the internet) and <b>private</b> (only permitted users, such as an office LAN).</li></ul>"""),
        dict(id="t-dev", video="dev", title="Network devices",
             simple="Network devices are the traffic system of data: some just shout to everyone (hub), some deliver to the right door (switch), some find the best route between towns (router), and some translate between languages (gateway).",
             notes="""<table class="tt"><tr><th>Device</th><th>Job</th></tr>
      <tr><td>Modem</td><td>MOdulator-DEModulator: converts digital signals to analog and back for telephone lines.</td></tr>
      <tr><td>Hub</td><td>Connects computers in a LAN and sends every signal to all of them; no intelligence; nearly obsolete.</td></tr>
      <tr><td>Switch</td><td>Like a hub but sends data only to the right computer, using its MAC address; fewer collisions; 8, 16, 24 or 48 ports.</td></tr>
      <tr><td>Router</td><td>Connects different networks (LANs into a WAN); finds the best path for data using IP addresses; can filter data.</td></tr>
      <tr><td>Gateway</td><td>Connects networks that use different protocols; a &ldquo;protocol converter&rdquo;.</td></tr>
      <tr><td>Repeater</td><td>Amplifies a weak signal so it can travel further.</td></tr>
      <tr><td>NIC</td><td>Network interface card: connects a computer to a network; now usually built in.</td></tr></table>"""),
        dict(id="t-topo", video="topo", title="Network topologies",
             simple="Topology is the shape of the network: a single road (bus), a circle (ring), spokes of a wheel (star), branches of a tree, or everyone joined to everyone (mesh).",
             notes="""<table class="tt"><tr><th>Topology</th><th>Shape</th><th>Good</th><th>Bad</th></tr>
      <tr><td>Bus</td><td>All on one backbone cable with terminators</td><td>Cheap, easy, little cable</td><td>Backbone fault stops all; collisions; slower with more nodes</td></tr>
      <tr><td>Ring</td><td>Each joined to the next in a circle; data goes one way</td><td>No server, no collisions, equal access</td><td>One failure breaks the ring; adding nodes disrupts it</td></tr>
      <tr><td>Star</td><td>All joined to a central hub or switch</td><td>Easy to find faults; one node failing does not affect others</td><td>Hub failure stops all; more cable</td></tr>
      <tr><td>Tree</td><td>Stars joined in levels (hierarchy)</td><td>Easy to expand by branches</td><td>Root failure disconnects all; complex</td></tr>
      <tr><td>Mesh</td><td>Every device joined to every other</td><td>Very reliable, fast, secure</td><td>Costly: n devices need <b>n(n&minus;1)/2</b> cables</td></tr>
      <tr><td>Hybrid</td><td>A mix of the above (the internet)</td><td>Flexible</td><td>Complex, costly</td></tr></table>"""),
        dict(id="t-cloud", video="cloud", title="Cloud computing",
             simple="Cloud computing is like using electricity from the grid instead of owning a generator: you use computers, storage and software over the internet and pay only for what you use.",
             notes="""<ul><li><b>Cloud computing</b>: delivering computing services (servers, storage, databases, software, networking, AI) over the internet, paying as you use.</li>
        <li>Types: <b>private cloud</b> (one organisation owns and controls it), <b>public cloud</b> (shared, open to the public, for example from Amazon, Google, Microsoft), <b>hybrid cloud</b> (a mix).</li>
        <li>Service models: <b>IaaS</b> (infrastructure: rent virtual machines, for example Amazon EC2); <b>PaaS</b> (platform: ready environment to build apps, for example Microsoft Azure, Google App Engine); <b>SaaS</b> (software: use apps online, for example Google Drive, Dropbox); NaaS (network as a service).</li>
        <li>Benefits: flexible and scalable, on demand, pay as you go, opportunities for entrepreneurs. Risks: data ownership, privacy and security; you do not know where your data is kept.</li></ul>"""),
    ],
    demos="""      <div class="demo">
        <h3>Topology lab: what happens when something breaks?</h3>
        <p class="note">Choose a topology. Click a computer or a cable to break it (click again to repair). Green computers can still reach computer A.</p>
        <div class="btns" id="tpBtns" style="margin-bottom:8px"></div>
        <svg id="tpS" viewBox="0 0 520 320" style="width:100%;max-width:560px;border:1px solid #d7e0ea;border-radius:8px;background:#fff"></svg>
        <div class="out" id="tpOut"></div>
      </div>
      <div class="demo">
        <h3>Bandwidth: how long will it take?</h3>
        <p class="note">Remember: file sizes are in bytes, speeds are in bits. 1 byte = 8 bits.</p>
        <label>File size <input type="number" id="bwSize" value="700" style="width:90px"></label>
        <select id="bwSU"><option value="1e6">MB</option><option value="1e9">GB</option><option value="1e3">KB</option></select>
        <label style="margin-left:10px">Speed <input type="number" id="bwSpeed" value="20" style="width:80px"></label>
        <select id="bwVU"><option value="1e6">Mbps</option><option value="1e3">kbps</option><option value="1e9">Gbps</option></select>
        <div class="out" id="bwOut"></div>
      </div>""",
    examples=[
        ("Name the five parts of data communication when you send a voice message from your phone to a friend.",
         ["Source: your voice through the phone's microphone (input transducer).", "Transmitter: your phone.", "Medium: radio waves to the tower, then cables and fibre.", "Receiver: your friend's phone.", "Destination: the speaker (output transducer) and your friend."]),
        ("How long does it take to download a 100 MB file at 20 Mbps?",
         ["Change bytes to bits: 100 MB = 100 &times; 8 = 800 megabits.", "Time = 800 &divide; 20 = <b>40 seconds</b> (ignoring overheads)."]),
        ("Why is serial transmission used for long distances even though parallel is faster?",
         ["Parallel needs many wires; over long distances the bits on different wires arrive at slightly different times (skew) and pick up interference.", "Serial needs only one channel, is cheaper and more reliable, so it suits long distances (and USB)."]),
        ("Classify: (i) TV broadcast (ii) walkie-talkie (iii) mobile phone call (iv) keyboard to computer.",
         ["(i) Simplex (and broadcast)", "(ii) Half duplex", "(iii) Full duplex (and unicast)", "(iv) Simplex"]),
        ("Why is optical fibre preferred for the backbone between Dhaka and Chattogram?",
         ["It carries enormous bandwidth.", "Light signals are not affected by electrical noise or lightning.", "Signals travel very long distances with little loss, so fewer repeaters are needed."]),
        ("Humaira's father printed from his computer to a printer shared by the office and talked to an officer abroad. Which network types are involved?",
         ["The shared office printer and computers form a LAN.", "Talking to an officer in another country uses a WAN (the internet)."]),
        ("A mesh network has 6 computers. How many cables are needed?",
         ["Cables = n(n&minus;1)/2 = 6 &times; 5 &divide; 2 = <b>15</b>.", "That is why mesh is reliable but costly."]),
        ("A college's whole network stopped when one computer failed. Which topology was it probably using, and what should it use instead?",
         ["Probably a ring topology, where one failed node breaks the whole circle (or a bus whose backbone failed).", "A star topology is better: if one computer fails, the others continue, and faults are easy to find at the central switch."]),
        ("Kamal Reza connected his branch offices across Dhaka and wants to switch to optical fibre. What network is this, and what will change?",
         ["Offices across one city form a MAN.", "Optical fibre will increase bandwidth (speed), though installation costs more."]),
    ],
    mcq=[
        ("What is the unit of data transfer rate?", ["Band meter", "Bandwidth", "Data transmission", "Data connection"], "b", "Bandwidth, measured in bits per second."),
        ("A group SMS is&hellip;", ["unicast", "multicast", "broadcast", "telecast"], "b", "One sender to a selected group."),
        ("Which device can perform data filtering?", ["Hub", "Switch", "Repeater", "Router"], "d", "Routers can filter traffic between networks."),
        ("1 MBps equals&hellip;", ["1 Mbps", "8 Mbps", "1000 bps", "8 kbps"], "b", "1 byte = 8 bits."),
        ("Which serial method sends a start bit and a stop bit with each character?", ["Synchronous", "Asynchronous", "Isochronous", "Parallel"], "b", "Used by keyboards."),
        ("A walkie-talkie uses&hellip;", ["simplex", "half duplex", "full duplex", "broadcast only"], "b", "Both can talk, but one at a time."),
        ("In optical fibre, light stays inside the core because of&hellip;", ["total internal reflection", "magnetism", "the copper shield", "infrared"], "a", "The cladding has a lower refractive index."),
        ("Which wave needs line of sight?", ["Radio", "Microwave", "Sound", "None"], "b", "Microwaves travel in straight lines."),
        ("A Bluetooth piconet can have at most&hellip;", ["2 devices", "8 devices", "16 devices", "100 devices"], "b", "One master and up to seven slaves."),
        ("The IEEE standard for Wi-Fi is&hellip;", ["802.3", "802.11", "802.15", "802.16"], "b", "802.15 is Bluetooth, 802.16 WiMAX."),
        ("SMS was introduced with&hellip;", ["1G", "2G", "3G", "4G"], "b", "2G brought digital calls and SMS."),
        ("Laptops in one room connected without wires form a&hellip;", ["WLAN", "WMAN", "WPAN", "WWAN"], "a", "A wireless local area network."),
        ("Which device sends data only to the correct computer using MAC addresses?", ["Hub", "Switch", "Repeater", "Modem"], "b", "A hub sends to everyone."),
        ("How many cables does a mesh network of 5 computers need?", ["5", "10", "20", "25"], "b", "5 &times; 4 &divide; 2 = 10."),
        ("Google Drive is an example of&hellip;", ["IaaS", "PaaS", "SaaS", "NaaS"], "c", "Software used over the internet."),
    ],
    short=[
        ("What is bandwidth?", "The amount of data that can be transferred per second, measured in bits per second (bps, kbps, Mbps, Gbps)."),
        ("What is modulation?", "Changing a carrier signal so it carries data; a modem modulates digital data into analog signals and demodulates them back."),
        ("What is full duplex?", "A mode in which data flows in both directions at the same time, as in a telephone call."),
        ("What is a NIC?", "A network interface card: hardware that connects a computer to a network."),
        ("What is cloud computing?", "Using computing services such as storage, servers and software over the internet, paying only for what you use."),
    ],
    creative=[
        ("Shawpna shares a file with her colleague Arif on the fifth floor without leaving her seat. Later she sends the file to a colleague in another country.<br>(a) What is full duplex? (b) Explain how data is sent in blocks as packets. (c) Explain the network Shawpna used to send the file to Arif. (d) &ldquo;The second network is better than the one used with Arif.&rdquo; Do you agree? Explain.",
         ["(a) Two-way communication at the same time.", "(b) In synchronous/packet transmission, data is divided into blocks (packets) with a header (addresses, order) and trailer (error check); each packet travels the network, and the receiver reassembles them.",
          "(c) Computers in the same building connected through switches form a LAN, probably client-server or peer-to-peer, using twisted pair or Wi-Fi.",
          "(d) Not 'better' in general: the WAN (internet) reaches across countries, but it is slower, costlier and less secure. The LAN is faster, cheaper and more private for nearby colleagues. Each suits its purpose."]),
        ("College Y has three buildings for Humanities, Business Studies and Science, each with its own network. The principal wants one network, but the buildings are far apart and new cables are not possible.<br>(a) What is bandwidth? (b) Describe automatic software update and maintenance in the cloud. (c) Explain the college's current network system. (d) Which network system should the principal use? Explain.",
         ["(a) The rate of data transfer, in bits per second.", "(b) In SaaS, the provider updates and maintains the software on its servers; users always get the latest version without installing anything.",
          "(c) Each building has its own LAN; the three LANs are separate, so they cannot share files or devices.",
          "(d) A wireless CAN: link the three LANs with point-to-point wireless (microwave or Wi-Fi bridges/WiMAX) and routers, making one campus network. Cloud services could also let all departments share data. This avoids digging cables and lets resources be shared."]),
        ("An educational institution connected computers on several floors. One day a single computer stopped working and the whole network went down.<br>(a) What is a NIC? (b) Explain wireless communication. (c) Which topology was the institution using? (d) Which topology should it use to avoid disruption? Justify.",
         ["(a) A network interface card that connects a computer to a network.", "(b) Data carried by radio waves, microwaves or infrared without cables, as in Wi-Fi, Bluetooth and mobile networks.",
          "(c) Ring topology, where each computer passes data to the next, so one failure breaks the circle.",
          "(d) Star (or tree for several floors): each computer has its own link to a switch, so one failed computer does not affect others, and faults are easy to find. For critical systems, a mesh gives even more reliability at higher cost."]),
    ],
    faq=[
        ("Why is my 20 Mbps internet downloading at only about 2.5 MB per second?", "Speeds are in megabits; downloads show megabytes. 20 Mbps &divide; 8 = 2.5 MBps. Nothing is wrong."),
        ("What is the difference between the internet and the web?", "The internet is the network (cables, routers, protocols). The web is one service on it: pages linked by HTTP. E-mail and video calls are other services."),
        ("Is Wi-Fi the same as the internet?", "No. Wi-Fi only connects your device to the router wirelessly. The router then needs an internet connection from a provider."),
        ("What is the difference between a switch and a router?", "A switch connects devices within one network (LAN). A router connects different networks together and chooses routes, for example your home LAN to the internet."),
        ("Which topology is used most today?", "Star (and extended star/tree) for LANs, because switches make it reliable and easy to manage. The internet as a whole is a hybrid/mesh."),
        ("Why does a mesh need n(n&minus;1)/2 cables?", "Each of n devices connects to the other n&minus;1, giving n(n&minus;1) ends; each cable has two ends, so divide by 2."),
        ("Is cloud storage safe?", "Big providers protect data well, but you still need a strong password, two-factor authentication, and care with what private data you upload."),
    ],
)
