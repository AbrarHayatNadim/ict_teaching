CH = dict(
    slug="ssc-2", level="SSC", num=2, repo="ssc/ch2", pages="18&ndash;45",
    title="Computer Maintenance and Cyber Security",
    tagline="How to keep a computer healthy, install and remove software properly, stay safe from hackers, malware and cyberbullying, avoid addiction, respect copyright and fix common problems.",
    extra_js=["demos.js"],
    topics=[
        dict(id="t-maint", video="maint", title="Computer maintenance",
             simple="A computer is like a bicycle: if you keep it clean and check it now and then, it rarely breaks; if you only fix it after it breaks, it costs more time and money.",
             notes="""<p><b>Computer maintenance</b> is everything we do to keep a computer working well: its parts (hardware) and its programs (software).</p>
      <ul><li><b>Preventive maintenance</b>: care <i>before</i> a fault appears, for example virus scans, cleaning the disk, defragmenting and updating software.</li>
        <li><b>Corrective maintenance</b>: repair <i>after</i> a fault appears, such as replacing a broken part. It often needs a technician.</li>
        <li>Keep the computer away from heat, humidity, dust, smoke, water, magnets and metal objects. Use a properly <b>earthed</b> power connection to avoid electric shocks.</li></ul>"""),
        dict(id="t-soft", video="soft", title="Software care: updates, clean-up and antivirus",
             simple="Over time a computer fills up with rubbish files, just as a kitchen fills up with empty packets. Clean them out, keep the programs updated and keep a guard (antivirus) at the door.",
             notes="""<ul><li><b>Updates</b>: the operating system (for example Windows) and apps get updates that fix problems and close security holes. Turn on automatic updates.</li>
        <li><b>Temporary files and cache</b>: every time you use the computer and browse the web, temporary files and cookies pile up and slow it down. Clear them every few days with the built-in tools.</li>
        <li><b>Disk clean-up</b> removes unneeded files; <b>disk defragmenter</b> rearranges file pieces so the hard disk reads them faster.</li>
        <li><b>Antivirus, anti-spyware and anti-malware</b> protect against harmful programs. Many good ones are free; keep them updated.</li></ul>"""),
        dict(id="t-install", video="install", title="Installing software",
             simple="Installing a program is like moving a new cupboard into your room: first check that it fits and read the instructions, then bring it in carefully.",
             notes="""<p>Before you install, check:</p>
      <ul><li>Does my computer's <b>hardware</b> support this software (processor, memory, space)?</li>
        <li>Is there anything important in the <b>readme</b> file? Read it.</li>
        <li>Have I closed other programs? Installing while other work runs can cause errors.</li>
        <li>Do I have <b>administrator permission</b>? Most installations need it.</li>
        <li>Some installers ask you to pause the antivirus. Only do this for software from a trusted, official source.</li></ul>
      <p>Software can come from a CD/DVD, a pen drive or the internet. When you insert a disc, an <b>Autorun</b> program may start the setup. Follow the steps, then restart if asked. Installing the operating system itself is complex and is best done by an expert.</p>"""),
        dict(id="t-uninst", video="uninst", title="Uninstalling and deleting software",
             simple="Deleting a program's shortcut is like tearing the name-plate off a shop: the shop is still there. Uninstalling removes the whole shop properly.",
             notes="""<ul><li>Unneeded software takes disk space and can slow the computer, so remove it.</li>
        <li><b>On Windows</b>: Start &rarr; Control Panel &rarr; Programs (Add or Remove Programs / Uninstall a program) &rarr; choose the program &rarr; Uninstall. Restart if asked.</li>
        <li><b>On Android</b>: Settings &rarr; Apps &rarr; choose the app &rarr; Uninstall.</li>
        <li><b>Uninstall vs delete</b>: uninstalling uses the program's own remover and cleans up most of its files. Simply deleting the folder or shortcut leaves pieces behind, and some leftover entries stay in the system <b>registry</b>. Experts can remove these with the Registry Editor (regedit), but only after making a backup (File &rarr; Export), because a mistake can stop the computer working.</li></ul>"""),
        dict(id="t-sec", video="sec", title="Information security and cyber risk",
             simple="Some information is like a notice on the school board, open for everyone. Some is like the key to your house, for you alone. Information security means keeping the second kind safe.",
             notes="""<ul><li><b>Open information</b>: news, articles, public notices; anyone can see and share it.</li>
        <li><b>Confidential information</b>: passwords, PIN codes, national ID numbers, bank details, business contracts. Leaking it can cause legal and money problems.</li>
        <li>As we use more digital devices, we face more <b>cyber risks</b>. Everyone needs to know how to protect their information.</li></ul>"""),
        dict(id="t-crime", video="crime", title="Cyber crime: hacking, brute force, interception and DDoS",
             simple="Cyber crime is crime done with a computer or the internet, like a thief who breaks into your house, but through the network instead of the window.",
             notes="""<ul><li><b>Hacking</b>: getting into a computer, network or account without permission. <b>White-hat</b> (ethical) hackers are hired to find weak points so they can be fixed. <b>Black-hat</b> hackers (crackers) break in to steal or damage.</li>
        <li><b>Brute-force attack</b>: a program tries password after password, millions of them, until one works. Long, strong passwords make this almost impossible.</li>
        <li><b>Data interception</b>: someone secretly reads data while it travels between sender and receiver, like cutting into a water pipe. <b>End-to-end encryption</b> scrambles the data so only the receiver can read it.</li>
        <li><b>DDoS (Distributed Denial of Service)</b>: thousands of devices flood a website with requests at once, so real users cannot get in, like a crowd blocking a shop door.</li></ul>"""),
        dict(id="t-malware", video="malware", title="Malware",
             simple="Malware is a program made on purpose to do harm, like a pickpocket hiding in a crowd of normal programs.",
             notes="""<p><b>Malware</b> (malicious software) is written to harm a device or steal information. A program that causes trouble by accident is a <b>bug</b>, not malware.</p>
      <table class="tt"><tr><th>Type</th><th>What it does</th></tr>
      <tr><td>Virus</td><td>Attaches to files and spreads when they are copied or opened.</td></tr>
      <tr><td>Worm</td><td>Spreads by itself across a network, no help needed.</td></tr>
      <tr><td>Trojan horse</td><td>Looks like a useful program but does harm inside.</td></tr>
      <tr><td>Spyware</td><td>Secretly watches what you do and steals information.</td></tr>
      <tr><td>Ransomware</td><td>Locks your files and demands money to unlock them.</td></tr>
      <tr><td>Adware</td><td>Floods you with unwanted advertisements.</td></tr>
      <tr><td>Rootkit</td><td>Hides deep in the system so it is hard to find.</td></tr></table>
      <p>Signs: the computer restarts by itself, becomes slow, files turn into shortcuts, unknown messages appear. Copying files from an unknown pen drive is a common way to get infected.</p>"""),
        dict(id="t-bully", video="bully", title="Cyberbullying, fake news and what to do",
             simple="Bullying does not stop at the school gate any more; it can follow a child home through the phone. If it happens to you, do not stay silent: tell an adult and report it.",
             notes="""<ul><li><b>Cyberbullying</b>: harming someone again and again through the internet: abusive messages, rumours, sharing private photos or information without permission, fake profiles.</li>
        <li><b>Fake news</b>: false or misleading stories made to look like news. Before believing or sharing, check the source. (Remember the story of the man who ran after a kite because someone said it had taken his ear, without touching his ear!)</li>
        <li>Spreading fake news and cyberbullying are punishable under Bangladesh's Information and Communication Technology Act.</li></ul>
      <div class="keybox"><b>If you are a victim:</b> tell your parents or teachers; keep evidence (screenshots, links); do not reply to or share it; call the national helpline <b>109</b> or emergency service <b>999</b>; file a <b>General Diary (GD)</b> at the police station or online; you can also complain to BTRC or the police cyber units.</div>"""),
        dict(id="t-safe", video="safe", title="Staying safe online: passwords and 2FA",
             simple="A strong password is a lock that takes a thief years to pick. Two-factor authentication adds a second lock that needs your phone.",
             notes="""<ul><li><b>Strong passwords</b>: long (12 or more characters), mixing small and capital letters, digits and symbols; not your name or birthday; a different password for every account.</li>
        <li><b>Two-factor authentication (2FA)</b>: after the password, the site sends a one-time code (OTP, usually 6 digits) to your phone. Without that code, even someone with your password cannot get in. The code expires quickly and works only once.</li>
        <li>Keep software and apps updated; install antivirus and a firewall; do not share PINs or passwords with anyone; keep private information off social media.</li></ul>"""),
        dict(id="t-addict", video="addict", title="Internet, game and social media addiction",
             simple="A little sugar makes tea sweet; too much makes you ill. Games and social media are the same: fun in small amounts, harmful when they take over your day.",
             notes="""<ul><li><b>Addiction</b> means doing something again and again even though you know it harms you, and not being able to stop.</li>
        <li>Signs: thinking about the game all the time, feeling restless when not playing, missing study, sleep and meals, waiting for 'likes'.</li>
        <li>Social media is designed to keep people looking for as long as possible, because that is how the sites earn money.</li>
        <li><b>The way out</b>: admit there is a problem; write down how much time you spend; make a timetable for study, play outside, family and hobbies; reduce unknown online friends; use games and social media only as a reward after work is done.</li></ul>"""),
        dict(id="t-copy", video="copy", title="Piracy, copyright and right to information",
             simple="A book, song or program belongs to the person who made it, like a mango tree belongs to the one who planted it. Copying it without permission is like taking their mangoes. That is piracy.",
             notes="""<ul><li><b>Copyright</b> gives creators (writers, artists, programmers) the right to decide who may copy and sell their work for a certain time, so they can earn from it.</li>
        <li><b>Piracy</b>: copying or selling software, books, films or music without permission. Software piracy is illegal in Bangladesh.</li>
        <li><b>Right to Information Act 2009</b>: every citizen of Bangladesh can ask public offices for information, and they must provide it, which increases transparency and reduces corruption. Information that threatens the security, unity or sovereignty of the state, and secrets such as exam questions, are not given out.</li></ul>"""),
        dict(id="t-fix", video="fix", title="Troubleshooting common problems",
             simple="Troubleshooting is detective work: start with the simplest cause (is it plugged in?) and check one thing at a time until you find the culprit.",
             notes="""<table class="tt"><tr><th>Problem</th><th>First things to check</th></tr>
      <tr><td>Computer does not start</td><td>Power cable, power board, power supply; then a service centre.</td></tr>
      <tr><td>Nothing on the monitor</td><td>Monitor power light and cable; reseat and clean the RAM (with power unplugged).</td></tr>
      <tr><td>Overheats and shuts down</td><td>Clean dust from the CPU fan and heat sink; check the fan is turning.</td></tr>
      <tr><td>Freezes or restarts by itself</td><td>Run an updated antivirus; check the cooling fan; remove recently installed programs.</td></tr>
      <tr><td>Shock when touching the case</td><td>The computer is not earthed: call an electrician.</td></tr>
      <tr><td>Wrong date and time every start</td><td>The CMOS battery on the motherboard is weak: replace it.</td></tr>
      <tr><td>'Out of memory'</td><td>Close extra programs; add more RAM.</td></tr>
      <tr><td>Keyboard or mouse not working</td><td>Cable and port; try another port; scan for viruses; try another device.</td></tr>
      <tr><td>Printer not printing</td><td>Correct printer selected; cables; power; ink; paper jam; driver.</td></tr></table>
      <div class="tip"><b>Safety first:</b> always switch off and unplug before opening the case, and ask an adult or expert for anything inside.</div>"""),
    ],
    demos="""      <div class="demo">
        <h3>How strong is your password?</h3>
        <p class="note">Type a made-up password (never your real one). The meter estimates how long a computer trying 10 billion guesses a second would need to find it.</p>
        <input id="pwIn" type="text" autocomplete="off" placeholder="type a sample password" style="width:100%;max-width:420px;font:600 18px Inter,sans-serif;padding:10px;border-radius:8px;border:1.5px solid #c9d3df">
        <div id="pwBar" style="height:12px;border-radius:6px;background:#eef1f5;margin:12px 0;max-width:420px"><div style="height:100%;width:0;border-radius:6px;background:#b3261e;transition:width .3s"></div></div>
        <div class="out" id="pwOut">Start typing&hellip;</div>
      </div>
      <div class="demo">
        <h3>Troubleshooting helper</h3>
        <p class="note">Pick a problem to see what to check first, in order.</p>
        <select id="tsSel" style="font:600 16px Inter,sans-serif;padding:8px;border-radius:8px"></select>
        <ol id="tsOut" class="steps"></ol>
      </div>""",
    examples=[
        ("Raina's new laptop was fast, but after a year it became very slow. Give three things she should do.",
         ["Remove programs she no longer uses (uninstall them from Settings or Control Panel).", "Clear temporary files and the browser cache, and run disk clean-up.",
          "Scan with an updated antivirus and install the latest system updates."]),
        ("Ankon's files turned into shortcuts after he used a friend's pen drive, and his computer restarts by itself. What has happened and what should he do?",
         ["His computer is infected with malware (probably a virus) from the pen drive.", "He should disconnect from the internet, run a full scan with an updated antivirus, and remove the threats.",
          "In future he should scan pen drives before opening them."]),
        ("What is the difference between preventive and corrective maintenance? Give one example of each.",
         ["Preventive is done before a fault, to stop it: for example, a weekly virus scan.", "Corrective is done after a fault, to fix it: for example, replacing a faulty RAM stick."]),
        ("Why should you uninstall a program instead of just deleting its shortcut?",
         ["Deleting the shortcut removes only the link; the program's files stay and take space.", "Uninstalling runs the program's own remover, which deletes its files and most of its settings properly."]),
        ("Which of these passwords is strongest, and why? (i) rahim2009 (ii) 12345678 (iii) Megh#Brishti7!Nodi",
         ["(iii). It is long (17 characters) and mixes capital and small letters, digits and symbols.", "(i) contains a name and year that are easy to guess; (ii) is one of the most common passwords in the world.",
          "A brute-force program would find (i) and (ii) in seconds, but (iii) would take far longer."]),
        ("How does two-factor authentication protect Mina's account even if someone steals her password?",
         ["After the password, the site asks for a one-time code sent to Mina's phone.", "The thief does not have her phone, so cannot get the code and cannot log in.",
          "The code works only once and expires quickly, so an old code is useless."]),
        ("A classmate is receiving insulting messages from a fake profile. List what she should do.",
         ["Not reply and not delete the evidence; take screenshots.", "Tell her parents or a teacher.", "Block and report the profile on the platform.",
          "If it continues, call 109 or file a General Diary with the police."]),
        ("A friend offers a pirated copy of a paid game. Why should you refuse?",
         ["It breaks copyright law; the makers lose the money they earned by their work.", "Pirated software often contains malware.", "Software piracy is illegal in Bangladesh."]),
        ("Every time Sumon starts his computer, the date shows 1 January 2000. What is wrong?",
         ["The CMOS battery on the motherboard has run down, so the clock settings are lost when power is off.", "Replacing the small battery fixes the problem."]),
    ],
    mcq=[
        ("Running a virus scan every week is an example of&hellip;", ["corrective maintenance", "preventive maintenance", "piracy", "hacking"], "b", "It is done before any fault appears."),
        ("Too many temporary files make a computer&hellip;", ["faster", "slower", "safer", "cooler"], "b", "They fill the disk and slow it down."),
        ("When you insert a software CD, which program starts the setup by itself?", ["Readme", "Autorun", "Restart", "Regedit"], "b", "Autorun asks permission and starts installation."),
        ("Before installing software you should check&hellip; (i) the hardware supports it (ii) the readme file (iii) administrator permission", ["i and ii", "i and iii", "ii and iii", "i, ii and iii"], "d", "All three matter."),
        ("A hacker hired to find weak points so they can be fixed is called a&hellip;", ["black-hat hacker", "cracker", "white-hat hacker", "spammer"], "c", "Also called an ethical hacker."),
        ("A program that tries millions of passwords one after another carries out a&hellip;", ["DDoS attack", "brute-force attack", "phishing attack", "backup"], "b", "It guesses by trial and error."),
        ("Flooding a website with requests from many devices so it crashes is&hellip;", ["DDoS", "encryption", "2FA", "defragmentation"], "a", "Distributed Denial of Service."),
        ("Which malware locks your files and asks for money?", ["Adware", "Worm", "Ransomware", "Rootkit"], "c", "It holds your files to ransom."),
        ("Which malware looks useful but harms the computer from inside?", ["Trojan horse", "Worm", "Spyware", "Adware"], "a", "Named after the wooden horse of the Greek story."),
        ("End-to-end encryption protects against&hellip;", ["dust", "data interception", "overheating", "piracy"], "b", "Only the receiver can read the scrambled data."),
        ("A one-time password (OTP) is used in&hellip;", ["two-factor authentication", "disk clean-up", "defragmentation", "installation"], "a", "The second factor of 2FA."),
        ("The national helpline number in Bangladesh is&hellip;", ["109", "911", "100", "112"], "a", "109; the emergency service is 999."),
        ("Copying software without the owner's permission is&hellip;", ["right to information", "piracy", "maintenance", "encryption"], "b", "Software piracy is illegal."),
        ("The Right to Information Act of Bangladesh was passed in&hellip;", ["2006", "2009", "2012", "2018"], "b", "Right to Information Act 2009."),
        ("The computer shows the wrong date every time it starts. The likely cause is&hellip;", ["a virus", "a weak CMOS battery", "too much RAM", "a broken mouse"], "b", "The CMOS battery keeps the clock running."),
    ],
    short=[
        ("What does computer maintenance mean? Describe one strategy.", "Keeping a computer's hardware and software working well. One strategy is preventive maintenance: regular virus scans, clean-up and updates before problems appear."),
        ("Name two things to check before installing software.", "Whether the hardware supports the software, and whether you have administrator permission. (Reading the readme file and closing other programs are also correct.)"),
        ("Why is it necessary to uninstall software?", "Unused software wastes disk space, may run in the background and slows the computer; uninstalling removes it cleanly."),
        ("What is cyber crime? Give an example.", "A crime committed using computers, the internet or other digital devices. Example: hacking into someone's account to steal money."),
        ("What do white-hat hackers do?", "They are hired, with permission, to test systems and find security weaknesses so the owners can fix them."),
        ("What is two-factor authentication?", "A login that needs two proofs: the password and a one-time code sent to your phone."),
    ],
    creative=[
        ("Mr. Ikram's computer has started shutting down by itself and running slowly. These problems began after he copied a song from a friend's pen drive. His son says, &ldquo;Let's also install a cracked game from the internet.&rdquo;<br>(a) What is malware? (b) What is the difference between a virus and a worm? (c) Explain what has happened to Mr. Ikram's computer and how to fix it. (d) Should he accept his son's suggestion? Give reasons.",
         ["(a) Software written on purpose to harm a device or steal information.", "(b) A virus attaches to files and spreads when they are opened or copied; a worm spreads by itself across a network.",
          "(c) The pen drive carried malware, probably a virus, which is causing restarts and slowness. He should run a full scan with an updated antivirus, remove the threats, and scan pen drives before use.",
          "(d) No. A cracked game is pirated, which is illegal and unfair to its makers, and such files are a common source of malware. He should buy it or choose a free legal game."]),
        ("Rupa received a message: &ldquo;Your account will close! Send the code we sent to your phone.&rdquo; Later, a fake profile began posting edited photos of her.<br>(a) What is an OTP? (b) Why should Rupa never share the code? (c) Describe two ways to make her accounts more secure. (d) Analyse the steps Rupa should take about the fake profile.",
         ["(a) A one-time password: a short code sent to the phone for logging in, valid once for a short time.", "(b) The code is the second lock of 2FA; anyone who has it, together with the password, can enter her account.",
          "(c) Use a long, unique password for each account, and turn on two-factor authentication. Keep her phone and apps updated.",
          "(d) She should not reply; save screenshots and links as evidence; tell her parents; report and block the profile on the platform; call 109 or file a GD at the police station or online. This keeps proof, gets adult help and uses the law against cyberbullying."]),
        ("Tanim plays online games for six hours a day. His exam marks have dropped, and he gets angry when asked to stop.<br>(a) What is addiction? (b) Why are games and social media designed to keep us using them? (c) Prepare a daily plan to help Tanim. (d) &ldquo;Games are not bad, but too much is harmful.&rdquo; Evaluate this statement.",
         ["(a) Repeating something harmful again and again while being unable to stop, even when you know it causes harm.", "(b) The longer people stay, the more advertising money the companies earn.",
          "(c) Sample plan: school; homework 2 hours; outdoor play 1 hour; family time at dinner; game only 30&ndash;45 minutes after homework; phone outside the bedroom at night.",
          "(d) Agree: games can relax us and build quick thinking and teamwork, but beyond a limit they take away sleep, study, health and family time. So the problem is the amount, not the game itself."]),
    ],
    faq=[
        ("Will antivirus make my computer slow?", "A good antivirus uses a little power but protects much more than it costs. Use one trusted antivirus only; two together can slow the computer and conflict."),
        ("Is it enough to delete a program's icon from the desktop?", "No. That only removes the shortcut. Use Uninstall in Settings or Control Panel to remove the program itself."),
        ("Can I install any free software from the internet?", "Only from the official website or a trusted store. Free downloads from unknown sites often come with malware."),
        ("Is hacking always a crime?", "No. Ethical (white-hat) hacking with the owner's permission, to find and fix weaknesses, is a real job. Getting in without permission is a crime."),
        ("How do I make a strong password that I can remember?", "Join a few unrelated words and add digits and symbols, for example Megh#Brishti7!Nodi. Use a different one for each account; a password manager can remember them."),
        ("What should I do if I shared a fake news post by mistake?", "Delete it, and tell the people you sent it to that it was false. Next time, check the source before sharing."),
        ("Is downloading a film from a free site piracy?", "If the site does not have the right to share it, yes. Use legal services, many of which are free with advertisements."),
        ("My computer gives an electric shock. Can I fix it?", "No, do not touch it. The power connection is not earthed; switch it off at the wall and call an electrician."),
    ],
)
