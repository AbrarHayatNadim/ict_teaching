CH = dict(
    slug="hsc-1", level="HSC", num=1, repo="hsc/ch1", pages="1&ndash;42",
    title="Information and Communication Technology: World and Bangladesh Perspective",
    tagline="The global village, virtual reality, artificial intelligence, robotics, IoT, space technology, biometrics, bioinformatics, genetic engineering, nanotechnology, the ethics of ICT, and how ICT is changing society and Bangladesh's economy.",
    extra_js=["demos.js"],
    topics=[
        dict(id="t-gv", video="gv", title="The global village",
             simple="In a village everyone knows each other's news within an hour. ICT has made the whole world like that one village: news, work, lessons and friendships cross the planet in seconds.",
             notes="""<p>In the 1960s the Canadian thinker <b>Marshall McLuhan</b> said electronic communication would shrink the world into a <b>global village</b>. The internet made it real. Its main parts:</p>
      <table class="tt"><tr><th>Part</th><th>How ICT changes it</th></tr>
      <tr><td>Communication</td><td>E-mail, social media, video calls replace letters and travel.</td></tr>
      <tr><td>Employment</td><td>Job portals; <b>outsourcing / freelancing</b> on sites such as Upwork and Fiverr; ride and delivery apps.</td></tr>
      <tr><td>Education</td><td>E-learning, e-books, online classes (used widely during COVID-19).</td></tr>
      <tr><td>Medical care</td><td><b>Telemedicine</b>: doctors advise patients far away; electronic health records.</td></tr>
      <tr><td>Research</td><td>Online journals, shared data, collaboration across countries.</td></tr>
      <tr><td>Office</td><td>Paperless, cloud storage (Dropbox, Google Drive), remote work.</td></tr>
      <tr><td>Residence</td><td><b>Smart homes</b>: lights, locks, cameras controlled by phone or voice.</td></tr>
      <tr><td>Business</td><td>E-commerce, online banking, <b>EFT</b> (electronic fund transfer).</td></tr>
      <tr><td>News, entertainment, culture</td><td>Instant global news, streaming, sharing cultures, but also fake news and loss of local culture.</td></tr></table>
      <p>Downsides: fake news, privacy invasion, cyber attacks, addiction, and a gap between those who have technology and those who do not.</p>"""),
        dict(id="t-vr", video="vr", title="Virtual reality",
             simple="Virtual reality is a pair of special goggles that tricks your eyes and ears into believing you are somewhere else: flying a plane, walking on the moon, or inside a human heart.",
             notes="""<ul><li><b>Virtual reality (VR)</b>: a computer-made environment that feels real to the senses. A <b>head-mounted display (HMD)</b> shows a slightly different picture to each eye to create 3D; sensors follow head movement; sound and sometimes touch add to the feeling.</li>
        <li>Uses: entertainment and games; <b>flight and driving simulators</b> for training; education (virtual museum tours, DNA models); healthcare (surgery practice); military training; business (testing designs before building).</li>
        <li><b>Augmented reality (AR)</b> adds computer images on top of the real world (for example a phone camera showing labels on buildings), whereas VR replaces the world.</li>
        <li>Too much VR is not suitable for young children.</li></ul>"""),
        dict(id="t-ai", video="ai", title="Artificial intelligence",
             simple="Artificial intelligence is teaching a computer to learn from examples, the way a child learns to tell a cat from a dog after seeing many of each.",
             notes="""<ul><li><b>AI</b>: making machines that can learn, reason and decide. Fields: machine learning, robotics, computer vision, natural language processing (NLP), speech recognition, expert systems.</li>
        <li><b>Machine learning</b> types: <b>supervised</b> (learns from labelled examples: these are cats, these are dogs); <b>unsupervised</b> (finds groups in unlabelled data by itself); <b>reinforcement</b> (learns by trial, reward and mistake).</li>
        <li><b>Neural network</b>: inspired by brain neurons. Artificial neurons (<b>perceptrons</b>) in an input layer, hidden layers and an output layer. Training adjusts the connection weights until outputs are correct. Many hidden layers = <b>deep learning</b>.</li>
        <li>Examples: driverless cars, weather forecasting, chatbots such as ChatGPT, Copilot and Gemini, face unlock, translation.</li>
        <li>Languages used for AI: Python, Java, C/C++, LISP, PROLOG, R, MATLAB.</li></ul>"""),
        dict(id="t-robot", video="robot", title="Robotics",
             simple="A robot is a machine that does a job by following a program, like a tireless worker who never gets bored, never gets hurt by fumes and never needs sleep.",
             notes="""<ul><li><b>Robotics</b>: designing and building robots. A robot is built for a particular job, needs electrical power, and is controlled by a program. Parts: processor, actuators (motors), sensors, power unit.</li>
        <li>Uses: <b>hazardous work</b> (bomb disposal, mines, radioactive areas); <b>industry</b> (welding, painting, packing); <b>precision work</b> (circuit boards); <b>health</b> (surgery, dispensing medicine); defence; education and helping people with disabilities; surveillance.</li>
        <li>Robots combined with AI can now make simple decisions themselves.</li></ul>"""),
        dict(id="t-iot", video="iot", title="Internet of Things and cloud computing",
             simple="The Internet of Things means ordinary objects, a fridge, a fan, a water pump, joining the internet so they can report and be controlled from your phone.",
             notes="""<ul><li><b>IoT</b>: everyday devices with sensors connected to the internet, so they can be monitored and controlled from anywhere. Example: a smart fridge notices milk is finished and orders more. Billions of devices are connected, and the number keeps rising.</li>
        <li>Uses: smart homes, agriculture (soil sensors, automatic irrigation), health (wearable monitors), traffic and toll control, factories.</li>
        <li><b>Cloud computing</b>: storing data and running programs on servers on the internet instead of your own computer, for example Google Drive or Office 365. You can reach your files from any device.</li>
        <li>5G networks make IoT faster and more reliable.</li></ul>"""),
        dict(id="t-space", video="space", title="Space exploration and satellites",
             simple="A satellite is like a very tall tower in the sky that can see and talk to a whole country at once, which is why it helps TV, maps, weather forecasts and the internet.",
             notes="""<ul><li>Leaving Earth needs a speed of about 40,000 km/h. Milestones: <b>Sputnik</b>, the first satellite (4 October 1957); <b>Yuri Gagarin</b>, the first person in space (12 April 1961); <b>Neil Armstrong</b>, first on the Moon (20 July 1969); first Space Shuttle (12 April 1981).</li>
        <li><b>Geostationary satellites</b> orbit about 36,000 km above the equator at the same speed as Earth turns, so they seem to stand still; used for TV and telecommunication.</li>
        <li>Uses: GPS navigation, TV, weather and cyclone tracking, disaster warning, mapping, space telescopes.</li>
        <li><b>Bangladesh's first satellite</b> was launched on 12 May 2018 (57th country). Ground stations: Joydebpur, Gazipur (main) and Betbunia, Rangamati.</li>
        <li>Problems: space debris, and the risk of using space for spying and war.</li></ul>"""),
        dict(id="t-prod", video="prod", title="ICT in production, agriculture and defence",
             simple="Factories, farms and armies now run on information: machines cut and assemble by computer, farmers get crop advice on their phones, and soldiers use satellites and drones.",
             notes="""<ul><li><b>Production</b>: CAD (computer-aided design), computer-controlled machines and robot arms, supply-chain software; factories run 24/7 with less waste.</li>
        <li><b>Agriculture</b>: weather forecasts, disease and fertiliser advice by phone and websites, agricultural information centres, digital markets.</li>
        <li><b>Defence</b>: simulation training (VR), satellite communication, GPS-guided systems, drones, radar, jamming and cyber defence. The internet and GPS were first developed for defence.</li></ul>"""),
        dict(id="t-bio", video="bio", title="Biometrics",
             simple="Biometrics recognises you by something you are, your fingerprint, face, eyes or voice, instead of something you know, like a password, which can be forgotten or stolen.",
             notes="""<p><b>Biometrics</b> identifies a person from unique body or behaviour features.</p>
      <ul><li><b>Physiological</b>: fingerprint (most common), hand geometry, iris or retina scan (very accurate), face recognition, DNA (most accurate, but slow and costly).</li>
        <li><b>Behavioural</b>: typing rhythm (keystroke), signature (speed and pressure), voice.</li>
        <li>Uses: national ID, passports, voter lists, driving licences, mobile SIM registration, office attendance, phone unlocking, ATMs, crime investigation.</li>
        <li>Limits: a cut finger or a cold voice can cause failure; biometric data must be protected because it cannot be changed like a password.</li></ul>"""),
        dict(id="t-binf", video="binf", title="Bioinformatics",
             simple="Bioinformatics is using computers to read and compare the 'instruction books' of living things (DNA and proteins), books so long no human could read them alone.",
             notes="""<ul><li><b>Bioinformatics</b> combines biology and computer science to collect, store, analyse and share biological data such as DNA and protein sequences.</li>
        <li>The human genome was sequenced after about 13 years of work and published for everyone. Now it can be sequenced in days.</li>
        <li>Fields: medicine (personalised treatment), databases, algorithms for analysis, mathematics and statistics.</li>
        <li>Uses: drug design, gene therapy, disease research, crop improvement, studying evolution, waste management and climate research.</li></ul>"""),
        dict(id="t-gen", video="gen", title="Genetic engineering",
             simple="Every living thing has a recipe book called DNA. Genetic engineering is carefully editing a line of that recipe, so a rice plant resists disease or bacteria make insulin.",
             notes="""<ul><li>Each cell has chromosomes made of <b>DNA</b>; a section of DNA that carries a trait is a <b>gene</b>; all of an organism's genes are its <b>genome</b>.</li>
        <li><b>Genetic engineering</b>: changing an organism's DNA, often by inserting a gene from another organism (<b>recombinant DNA</b>). The results are <b>GMOs</b> (genetically modified organisms).</li>
        <li>Uses: high-yield and disease-resistant crops; insulin and other medicines made by bacteria; research on cancer and AIDS; better livestock.</li>
        <li>In Bangladesh, research institutes develop improved rice, jute and other crops; a team led by Dr. Maqsudul Alam decoded the jute genome.</li>
        <li>Concerns: loss of biodiversity, unknown health effects, possible misuse for biological weapons.</li></ul>"""),
        dict(id="t-nano", video="nano", title="Nanotechnology",
             simple="A nanometre is so small that a human hair is about 80,000 of them wide. Nanotechnology builds things at that size, where materials can become stronger, lighter or behave in new ways.",
             notes="""<ul><li>1 nanometre = 10<sup>&minus;9</sup> metre. <b>Nanotechnology</b> works with materials about 1&ndash;100 nm in size. At this size materials can be much stronger or more reactive than normal.</li>
        <li>Two approaches: <b>bottom-up</b> (building from atoms and molecules) and <b>top-down</b> (cutting a large piece down to nano size).</li>
        <li>Uses: faster, smaller computer chips and displays; medicine (targeted drugs, diagnosis); food packaging; lightweight sports equipment and fuel-saving vehicles; cosmetics; cleaning industrial waste; solar cells.</li>
        <li>Concerns: effects on health and environment are not fully known; possible use in weapons.</li></ul>"""),
        dict(id="t-ethics", video="ethics", title="Ethics of ICT, plagiarism and cyber law",
             simple="Ethics is knowing right from wrong. Online, that means not stealing, not snooping, not lying and not copying someone else's work as your own, even when no one is watching.",
             notes="""<p>In 1992 the Computer Ethics Institute published the <b>Ten Commandments of Computer Ethics</b>, for example: do not use a computer to harm others, to steal, to snoop in others' files or to bear false witness; do not copy software you have not paid for; think about the social effects of what you write.</p>
      <ul><li>Unethical acts: <b>hacking</b>, <b>phishing</b> (fake messages to steal passwords or card numbers), <b>spamming</b>, <b>software piracy</b>, <b>plagiarism</b>.</li>
        <li><b>Plagiarism types</b>: clone (copying exactly), remix (mixing several sources), hybrid, recycled (self-plagiarism), 404 error (fake citations), aggregator (only citations, no original work), re-tweet. Detection software such as Turnitin, Grammarly and Plagiarism Checker compares writing with existing content. Prevention: understand the topic, write in your own words, cite sources.</li>
        <li><b>Cyber law</b>: the UK's Computer Misuse Act (1990) was the first. Bangladesh: ICT Act 2006; Digital Security Act 2018; Cyber Security Act 2023; according to the textbook, the Cyber Security Ordinance 2025 now applies. National bodies such as BGD e-GOV CIRT respond to cyber incidents.</li></ul>"""),
        dict(id="t-soc", video="soc", title="Impact of ICT on society",
             simple="ICT is like a surgeon's knife: in skilled hands it saves lives, in the wrong hands it hurts. It depends on how we use it.",
             notes="""<p>We are in the <b>Fourth Industrial Revolution (4IR)</b>, a term made popular by Klaus Schwab in 2016, built on ICT, AI, robotics and IoT.</p>
      <ul><li><b>Positive</b>: online admission and results, e-learning; telemedicine and faster research; mobile banking and ATMs; paperless offices; automated factories; farm information; instant communication; access to world culture.</li>
        <li><b>Negative</b>: internet and game <b>addiction</b>; cyber crime, bullying, fake news and privacy loss; health problems (eye strain, back pain, poor sleep, depression); loss of local culture; fewer face-to-face relationships.</li></ul>"""),
        dict(id="t-econ", video="econ", title="ICT and economic development of Bangladesh",
             simple="ICT is a new road to wealth for Bangladesh: young people sell skills to the world from home, money moves by phone, and the country builds its own data centres, tech parks and even laptops.",
             notes="""<ul><li>ICT creates <b>jobs</b> (freelancing, outsourcing, software), attracts <b>investment</b>, raises <b>productivity</b>, improves communication and supports green business.</li>
        <li><b>E-services in the economy</b>: e-banking, e-commerce, e-agriculture, e-governance, e-paper (land records).</li>
        <li><b>Bangladesh</b>: National Data Centre (Bangladesh Computer Council); Hi-Tech Park at Kaliakair, Software Technology Park in Jashore and other IT parks; a growing startup culture with government support (Startup Bangladesh); QR-code based payments for a cashless economy; locally assembled laptops and phones; union-level internet links and digital centres.</li></ul>"""),
    ],
    demos="""      <div class="demo">
        <h3>Train a tiny artificial neuron (perceptron)</h3>
        <p class="note">A perceptron adds up its inputs times their weights. If the total passes the threshold, it says 1 (yes). Choose a goal, then press &ldquo;Learn one step&rdquo; until every row is correct. This is how a neural network learns from examples.</p>
        <div class="btns" style="margin-bottom:8px"><button class="btn ghost" data-goal="AND">Goal: AND</button><button class="btn ghost" data-goal="OR">Goal: OR</button>
          <button class="btn" id="pcStep">Learn one step</button><button class="btn ghost" id="pcReset">Start again</button></div>
        <div class="out" id="pcOut"></div>
      </div>
      <div class="demo">
        <h3>How a plagiarism checker works</h3>
        <p class="note">Paste a source and a student's answer. The checker counts how many three-word phrases they share. Real tools do the same with billions of pages.</p>
        <textarea id="plA" style="width:100%;min-height:80px;box-sizing:border-box;padding:8px;border-radius:8px;border:1.5px solid #c9d3df">Telemedicine allows a doctor to examine and advise a patient who lives far away by using video calls and the internet.</textarea>
        <textarea id="plB" style="width:100%;min-height:80px;box-sizing:border-box;padding:8px;border-radius:8px;border:1.5px solid #c9d3df;margin-top:8px">With telemedicine a doctor can examine and advise a patient who lives far away by using video calls.</textarea>
        <div class="out" id="plOut"></div>
      </div>""",
    examples=[
        ("Ema shares her experience of a new film with friends abroad on Facebook within seconds. How is this related to the global village?",
         ["In a village, news spreads quickly among neighbours.", "Through the internet and social media, Ema's news reaches friends in other countries just as quickly.",
          "Distance no longer separates people, which is exactly the idea of the global village."]),
        ("Ema used special goggles to feel she was inside a film. Which technology is this, and how does it work?",
         ["Virtual reality.", "A head-mounted display shows a slightly different picture to each eye, creating a 3D scene; sensors track head movement so the view changes as she turns, and sound adds to the illusion."]),
        ("A computer is shown thousands of photos labelled 'cat' and 'dog' and then identifies new photos. Which type of machine learning is this?",
         ["Supervised learning, because the training examples come with the correct labels.", "If the photos had no labels and the computer grouped similar ones itself, that would be unsupervised learning."]),
        ("Dr. Hasib could not enter his laboratory with a cut finger. What technology does the door use, and is his request for a password system logical?",
         ["The door uses fingerprint biometrics.", "His request is partly logical: a password still works when a finger is injured.",
          "But passwords can be forgotten, shared or stolen. A better solution keeps biometrics and adds a backup, such as a second enrolled finger, face or iris scan, or a password."]),
        ("Bangladesh became self-sufficient in rice partly through new crop varieties. Which technology helps, and what are its downsides?",
         ["Genetic engineering (with bioinformatics) helps create high-yield, disease-resistant varieties.", "Downsides: local varieties may be lost (less biodiversity), effects on health and environment need long study, and farmers may depend on companies for seeds."]),
        ("Why can a geostationary satellite serve a whole country continuously?",
         ["It orbits about 36,000 km above the equator, taking 24 hours per orbit, the same time as Earth takes to turn.", "So it stays above the same place, and its antennas can always reach the same region."]),
        ("Keya copied her assignment from a university student's website. Biplobi wrote his from books and the internet with references. What did Keya do, and why is it harmful?",
         ["Keya committed plagiarism (clone plagiarism): presenting another person's work as her own.", "It is harmful because she does not learn, the real author loses credit, and it is dishonest; detection software can easily find it.",
          "Biplobi used ICT ethically: he researched online and in books and cited his sources."]),
        ("Give three ways ICT helps Bangladesh's economy.",
         ["Freelancing and outsourcing bring foreign currency and jobs for young people.", "Mobile banking and e-commerce make trade faster and reach villages.",
          "Hi-tech parks, data centres and startups attract investment and create industries."]),
    ],
    mcq=[
        ("What is most important to the concept of the global village?", ["Information", "Software", "Hardware", "Connectivity"], "d", "Connecting people everywhere is what makes the world one village."),
        ("Who first proposed the idea of the global village?", ["Tim Berners-Lee", "Marshall McLuhan", "Klaus Schwab", "Bill Gates"], "b", "The Canadian thinker, in the 1960s."),
        ("What kind of images are used in virtual reality?", ["One-dimensional", "Two-dimensional", "Three-dimensional", "Multi-dimensional"], "c", "VR creates a 3D world."),
        ("Which tasks are robots used for?", ["Taking administrative decisions", "Working in risky situations", "Increasing human workload", "Complex views"], "b", "Hazardous work is a main use."),
        ("Learning from labelled examples is&hellip;", ["supervised learning", "unsupervised learning", "reinforcement learning", "deep sleep"], "a", "The examples carry the right answers."),
        ("A neural network with many hidden layers is called&hellip;", ["deep learning", "cloud computing", "IoT", "biometrics"], "a", "Deep = many layers."),
        ("A smart fridge that orders milk by itself is an example of&hellip;", ["VR", "IoT", "nanotechnology", "bioinformatics"], "b", "An everyday object on the internet."),
        ("The first artificial satellite was&hellip;", ["Apollo 11", "Sputnik", "Hubble", "Bangladesh Satellite-1"], "b", "Launched on 4 October 1957."),
        ("Which biometric is the most accurate?", ["Signature", "Voice", "DNA", "Keystroke"], "c", "But it is slow and costly."),
        ("Which is a behavioural biometric?", ["Iris", "Fingerprint", "Signature", "Face"], "c", "It depends on how a person writes."),
        ("What is used to create a new sequence of DNA?", ["Genetic engineering", "Nanotechnology", "Bioinformatics", "Biometrics"], "a", "It changes and recombines DNA."),
        ("One nanometre equals&hellip;", ["10<sup>&minus;3</sup> m", "10<sup>&minus;6</sup> m", "10<sup>&minus;9</sup> m", "10<sup>&minus;12</sup> m"], "c", "A billionth of a metre."),
        ("Sending fake e-mails to steal passwords is&hellip;", ["spamming", "phishing", "hacking", "piracy"], "b", "Phishing lures people with trustworthy-looking messages."),
        ("Copying a document exactly and claiming it as your own is&hellip;", ["clone plagiarism", "remix plagiarism", "self-plagiarism", "aggregator plagiarism"], "a", "An exact copy."),
        ("Shawkat takes driver training at home with a simulator. Which technology is this?", ["Virtual reality", "E-commerce", "E-learning", "Artificial intelligence"], "a", "Simulators create a virtual driving environment."),
    ],
    short=[
        ("What is a global village?", "The idea that ICT connects the whole world so closely that people everywhere can communicate and share like neighbours in one village."),
        ("What is a perceptron?", "An artificial neuron: it multiplies its inputs by weights, adds them, and gives an output of 1 if the total passes a threshold, otherwise 0. Neural networks are built from perceptrons."),
        ("What is robotics?", "The science of designing, building and programming robots, machines that do physical or mental work by following a program."),
        ("Why is genetic engineering called a blessing for agriculture?", "It produces crops that give higher yields and resist disease, drought or salt, which helps feed a growing population."),
        ("What is plagiarism? How can it be prevented?", "Presenting someone else's work as your own. Prevent it by understanding the topic, writing in your own words and citing every source."),
    ],
    creative=[
        ("Biplobi and Keya were asked to write a report on traffic technologies used in clean cities. Biplobi used library books and the internet and gave references. Keya copied a university student's report from the internet, and the teacher detected it at once.<br>(a) What is virtual reality? (b) &ldquo;Fundamental research cannot be done by artificial intelligence alone.&rdquo; Explain. (c) Explain how Biplobi used modern technology. (d) Describe the negative impact of what Keya did.",
         ["(a) A computer-made environment that feels real to our senses, usually experienced through a head-mounted display.", "(b) AI learns from existing data and finds patterns, but fundamental research asks new questions, designs experiments and judges meaning; humans must guide and check it.",
          "(c) He searched online databases and websites, compared information with library books, and recorded references, using ICT for research, which is part of the global village of knowledge.",
          "(d) Keya committed plagiarism: she learnt nothing, deprived the real author of credit, acted dishonestly and lost her teacher's trust. Plagiarism checkers detect such copying easily, so it also risks penalties. Widespread copying reduces original thinking in society."]),
        ("Dr. Hasib could not enter his laboratory because he had cut his index finger and had a bandage on it. He waited until a colleague let him in, and then asked for a password-based door instead.<br>(a) What is a perceptron? (b) Explain how biometrics differ from passwords. (c) Describe the technology used on the laboratory door. (d) Is Dr. Hasib's request logical? Explain.",
         ["(a) An artificial neuron that weighs and adds inputs and outputs 1 when the total passes a threshold.", "(b) Biometrics use something you are (fingerprint, face, iris); passwords use something you know. Biometrics cannot be forgotten or easily shared, but they cannot be changed if stolen and may fail when the body part is injured.",
          "(c) A fingerprint scanner: it reads the ridges of the finger, compares the pattern with stored records and opens if they match.",
          "(d) Partly. A password would have let him in, but passwords can be guessed, shared or stolen, which is risky for a lab. The best answer is multi-factor or backup access: enrol several fingers, add face or iris recognition, or allow a PIN only together with an ID card."]),
    ],
    faq=[
        ("Is the global village a good thing or a bad thing?", "Both. It brings knowledge, jobs and friendship across borders, but also fake news, cyber crime and pressure on local culture. In exams, show both sides with examples."),
        ("What is the difference between VR and AR?", "VR replaces the real world with a computer-made one (goggles cover your view). AR adds computer images on top of the real world you still see (phone camera filters, maps)."),
        ("Is AI the same as robotics?", "No. AI is the 'brain': software that learns and decides. Robotics is the 'body': machines that move and act. A robot can have AI, but many robots just repeat a fixed program."),
        ("What is the difference between bioinformatics and genetic engineering?", "Bioinformatics uses computers to store and analyse biological data. Genetic engineering actually changes an organism's DNA in the laboratory. Bioinformatics often guides genetic engineering."),
        ("Why is DNA the most accurate biometric but rarely used for doors?", "Testing DNA takes time and laboratory work, so it is used for crime investigation and identifying people, not for quick everyday checks."),
        ("Does copying and citing a whole paragraph count as plagiarism?", "If it is in quotation marks and cited, it is quoting, not plagiarism, but an answer made mostly of quotes has no original work (aggregator plagiarism). Use short quotes and explain in your own words."),
        ("How should I study this chapter for the exam?", "Make a one-line definition, two uses and one downside for each technology. Creative questions usually describe a situation and ask you to name the technology and judge its effects."),
    ],
)
