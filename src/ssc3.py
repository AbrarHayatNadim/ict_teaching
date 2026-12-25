CH = dict(
    slug="ssc-3", level="SSC", num=3, repo="ssc/ch3", pages="46&ndash;55",
    title="Internet and Introduction to Web",
    tagline="What the internet and digital content are, how e-books and the web help us learn, how a web page travels from server to browser, and what URLs, downloads, bookmarks and search engines mean.",
    extra_js=["demos.js"],
    topics=[
        dict(id="t-net", video="net", title="The internet",
             simple="The internet is like a huge road network joining millions of computers all over the world. Messages, pictures and videos travel along these roads instead of trucks.",
             notes="""<p>The <b>internet</b> is a worldwide network that connects computers and other devices, by wire or wirelessly. We use it to share information, browse websites, send e-mail, chat, watch videos and learn.</p>
      <p>The internet is the network itself. Services such as the World Wide Web, e-mail and video calls run on top of it.</p>"""),
        dict(id="t-content", video="content", title="Digital content",
             simple="Anything kept in a computer as 0s and 1s, a letter, a photo, a song or a film, is digital content.",
             notes="""<p><b>Digital content</b> is any information stored, shown or shared in digital form, as computer files. It comes in four main kinds:</p>
      <table class="tt"><tr><th>Kind</th><th>Examples</th></tr>
      <tr><td>Text</td><td>e-mails, blogs, news, e-papers, price lists, citizen's charters, reports</td></tr>
      <tr><td>Image</td><td>photos, drawings, illustrations, cartoons, infographics, animated pictures</td></tr>
      <tr><td>Audio (sound)</td><td>songs, recorded speeches, radio broadcasts on the internet, webinar audio</td></tr>
      <tr><td>Video and animation</td><td>films, lessons on video-sharing sites, live broadcasts (<b>video streaming</b>)</td></tr></table>
      <p>Video is growing fastest because almost every phone can now record it.</p>"""),
        dict(id="t-ebook", video="ebook", title="E-books",
             simple="An e-book is a book you read on a screen. A thousand of them fit in one phone, and you can get one in a minute without going to a shop.",
             notes="""<p>An <b>e-book</b> (electronic book) is the digital version of a book, read on a computer, phone, tablet or e-book reader. Besides text it can have sound, animation and links.</p>
      <p><b>Benefits</b>: download instantly; no shelf space needed; easy to carry and send; search for any word; no shipping cost; easy to publish and sell; can be printed when needed.</p>
      <p><b>Types</b>:</p>
      <ul><li>Exact copy of a printed book, usually a <b>PDF</b> file.</li>
        <li>Books that can only be read on the internet, published as web pages in <b>HTML</b>.</li>
        <li>Books with extra features such as notes and a dictionary, usually in <b>EPUB</b> format, read on e-book readers.</li>
        <li><b>Smart e-books</b> with audio, video, quizzes and 3D pictures; some work only on one company's devices.</li>
        <li>E-books published as an <b>app</b> for the phone or computer.</li></ul>
      <p>E-books are protected by copyright just like printed books.</p>"""),
        dict(id="t-edu", video="edu", title="The internet in education",
             simple="With the internet, a student with a phone has a library, a teacher and a laboratory in the palm of the hand, if the connection is good and the student uses it well.",
             notes="""<ul><li>A desktop or laptop is costly, but smartphones and tablets now bring the internet to many more students.</li>
        <li>Problems: a phone screen is small; internet speed is not the same everywhere; fast internet can be expensive.</li>
        <li>Having a device is not enough: students also need good content, including content in Bangla, and the habit of using the internet for learning.</li>
        <li>Today a student can search for an explanation, find maths solutions, watch experiments, join learning groups and read textbooks online.</li>
        <li>The internet is also important for teaching when schools are closed by disasters.</li></ul>"""),
        dict(id="t-subject", video="subject", title="The internet and my school subjects",
             simple="A teacher is like a lamp that lights the way, but you still have to walk. The internet gives you more lamps; you decide whether to walk or to play games.",
             notes="""<ul><li>All NCTB textbooks are available on the internet. If you lose a book, you can download it.</li>
        <li>Volunteers have made <b>audio (spoken) versions</b> of textbooks, so blind students can learn too.</li>
        <li>Students can join online science, maths and literary clubs and take part in olympiads.</li>
        <li>Download only books that are free to share; respect copyright.</li>
        <li>The internet helps only those who use it to learn. Hours of games and social media will not.</li></ul>"""),
        dict(id="t-web", video="web", title="Web page, website and web portal",
             simple="A web page is one page; a website is the whole book of pages kept together; a portal is a big front door that leads to many services and websites.",
             notes="""<ul><li><b>Web page</b>: a document on the World Wide Web, shown in a browser. It is written in <b>HTML</b> (HyperText Markup Language) and can hold text, pictures, sound, video and <b>hyperlinks</b> to other pages.</li>
        <li><b>Website</b>: a group of related web pages kept together in one place on a computer connected to the internet.</li>
        <li><b>Web portal</b>: a website that gathers links, content and services from many sources in one place, for example an airline portal for schedules and tickets, or Bangladesh's national portal <b>bangladesh.gov.bd</b>, which leads to all government offices.</li></ul>"""),
        dict(id="t-server", video="server", title="Web server and web client",
             simple="A web server is like a restaurant kitchen and your browser is the customer. The customer orders a page; the kitchen sends it out.",
             notes="""<ul><li><b>Web client</b>: the software, usually a browser, that asks for a page. Its message is called a <b>request</b>.</li>
        <li><b>Web server</b>: the computer and software that stores websites and sends pages back. Its answer is called a <b>response</b>. One server serves many clients at once.</li>
        <li>They talk using <b>HTTP</b> (HyperText Transfer Protocol) or <b>HTTPS</b> (the secure, encrypted version). Underneath, the internet uses <b>TCP/IP</b> to carry the messages.</li>
        <li>Example: all Bangladesh government forms are kept in a database on a server and can be downloaded from forms.gov.bd by anyone, anywhere.</li></ul>"""),
        dict(id="t-load", video="load", title="Downloading and uploading",
             simple="Downloading is bringing something from the internet down into your device. Uploading is sending something from your device up to the internet.",
             notes="""<ul><li><b>Download</b>: copying information from a remote computer (a server) to your own device, for example saving a file from an e-mail or a website.</li>
        <li><b>Upload</b>: sending information from your device to a remote computer, for example attaching a file to an e-mail, or posting a photo or video to a social site.</li></ul>"""),
        dict(id="t-browser", video="browser", title="Web browsers and browsing words",
             simple="A browser is the window through which you look at the web. The URL is the address you write on it, like the address on an envelope.",
             notes="""<p>A <b>web browser</b> is software that shows web pages: for example Google Chrome, Mozilla Firefox, Microsoft Edge, Safari and Opera. Tim Berners-Lee made the first browser, called WorldWideWeb, in 1990. <b>Web browsing</b> means visiting pages one after another.</p>
      <table class="tt"><tr><th>Word</th><th>Meaning</th></tr>
      <tr><td>URL (Uniform Resource Locator)</td><td>The full address of a page: <b>protocol</b> (https://), <b>host name</b> (www.google.com) and the <b>path</b> to the file (/maps). Each address is unique in the world.</td></tr>
      <tr><td>Home page</td><td>The main page of a website, or the first page a browser opens.</td></tr>
      <tr><td>Bookmark</td><td>A saved link, so you can return to a page with one click.</td></tr>
      <tr><td>Reload / Refresh</td><td>Loads the page again to show the newest version; useful for pages that keep changing.</td></tr>
      <tr><td>Stop</td><td>Stops a page that is still loading.</td></tr>
      <tr><td>Search engine</td><td>Software that finds information on the web: Google, Bing, Yahoo.</td></tr></table>"""),
    ],
    demos="""      <div class="demo">
        <h3>Take a web address apart</h3>
        <p class="note">Type or choose a URL to see its three parts.</p>
        <input id="urlIn" type="text" value="https://www.bangladesh.gov.bd/site/page/about" style="width:100%;max-width:560px;font:600 16px Inter,sans-serif;padding:10px;border-radius:8px;border:1.5px solid #c9d3df">
        <div class="btns" style="margin:10px 0" id="urlEx"></div>
        <div class="out" id="urlOut"></div>
      </div>
      <div class="demo">
        <h3>Request and response</h3>
        <p class="note">Press the button to send a request from your browser to a server and watch the page come back.</p>
        <button class="btn" id="rrGo">Open www.example.com</button>
        <div class="out" id="rrOut" style="font-family:monospace;white-space:pre-line">Waiting&hellip;</div>
      </div>""",
    examples=[
        ("Classify these as text, image, audio or video content: (i) a news blog (ii) an infographic (iii) a recorded radio talk (iv) a live cricket stream.",
         ["(i) text", "(ii) image", "(iii) audio", "(iv) video (video streaming)"]),
        ("Give four advantages of an e-book over a printed book.",
         ["It can be downloaded instantly.", "It needs no shelf space; hundreds fit in one phone.", "You can search for any word in it.", "There is no shipping cost, and it is easy to send."]),
        ("Rini and Roni's father bought a tablet. What would be its best use for them, and what else do they need to use it well?",
         ["The best use is studying: reading textbooks, watching lessons, finding explanations.", "They also need an affordable, reasonably fast internet connection, good content (including Bangla), and the self-control to use it for learning rather than only games."]),
        ("What is the difference between a website and a web portal? Give an example of each.",
         ["A website is a group of related pages of one organisation or person, for example a school's website.", "A portal gathers content and services from many sources in one place, for example bangladesh.gov.bd, which links to all government offices."]),
        ("Break the URL https://www.google.com/maps into its parts.",
         ["Protocol: https (secure HyperText Transfer Protocol)", "Host name: www.google.com", "Path: /maps (the page or file on that site)"]),
        ("Explain what happens when you type a web address in a browser.",
         ["The browser (web client) sends an HTTP or HTTPS request over the internet to the web server.", "The server finds the page and sends it back as a response.", "The browser reads the HTML and shows the page on your screen."]),
        ("Sumi saves her admit card from the board's website. Later she attaches a photo to an application form online. Which is downloading and which is uploading?",
         ["Saving the admit card from the website to her device is downloading.", "Sending the photo from her device to the website is uploading."]),
        ("You read a useful page about the solar system and want to come back later. What browser feature helps, and how?",
         ["A bookmark.", "Click the star (bookmark) icon to save the page; next time open it from the bookmarks list with one click."]),
    ],
    mcq=[
        ("What is essential to visit a website?", ["Desktop PC", "Tablet", "Smartphone", "Internet connection"], "d", "Any device works, but it needs the internet."),
        ("Which is NOT a kind of digital content?", ["Text", "Audio", "Video", "Paper notebook"], "d", "A paper notebook is not digital."),
        ("Watching a match live over the internet is called&hellip;", ["downloading", "video streaming", "uploading", "bookmarking"], "b", "The video plays as it arrives."),
        ("An exact copy of a printed book is usually published as&hellip;", ["PDF", "MP3", "JPEG", "EXE"], "a", "PDF keeps the page layout."),
        ("E-books with notes and dictionary features are usually in which format?", ["HTML", "EPUB", "MP4", "PNG"], "b", "EPUB is read on e-book readers."),
        ("Web pages are written in&hellip;", ["HTML", "BASIC", "C", "SQL"], "a", "HyperText Markup Language."),
        ("bangladesh.gov.bd is an example of a&hellip;", ["search engine", "web portal", "browser", "e-book"], "b", "It gathers all government services."),
        ("The software that asks a server for a web page is the&hellip;", ["web client", "web server", "router", "database"], "a", "Usually a browser."),
        ("The secure version of HTTP is&hellip;", ["FTP", "HTTPS", "TCP", "HTML"], "b", "S stands for secure."),
        ("Posting a video to a social site is&hellip;", ["downloading", "uploading", "browsing", "streaming"], "b", "Sending from your device to a server."),
        ("Which of these is a web browser?", ["Google", "Firefox", "Facebook", "YouTube"], "b", "Google is a search engine; Firefox is a browser."),
        ("Who made the first web browser?", ["Bill Gates", "Tim Berners-Lee", "Steve Jobs", "Ray Tomlinson"], "b", "WorldWideWeb, in 1990."),
        ("In https://www.shikkha.com/books, the host name is&hellip;", ["https", "www.shikkha.com", "/books", "com"], "b", "The part between :// and the next /."),
        ("To see the newest version of a changing page, press&hellip;", ["Stop", "Bookmark", "Reload", "Home"], "c", "Reload (Refresh) loads it again."),
        ("Digital content includes&hellip; (i) e-books and blogs (ii) infographics (iii) audio and video streams", ["i and ii", "i and iii", "ii and iii", "i, ii and iii"], "d", "All four kinds of digital content appear here."),
    ],
    short=[
        ("What is an e-book? Mention one advantage.", "A book in digital form, read on a screen. Advantage: it can be downloaded instantly and needs no storage space."),
        ("What are downloading and uploading?", "Downloading is copying information from a server to your device; uploading is sending information from your device to a server."),
        ("What is a web browser? Name one.", "Software that finds and shows web pages, for example Google Chrome or Mozilla Firefox."),
        ("What is a URL? What are its parts?", "The full address of a web page. Parts: protocol (https), host name (www.example.com) and path to the file (/page)."),
        ("What is the difference between a web page and a website?", "A web page is a single document; a website is a group of related web pages stored together."),
    ],
    creative=[
        ("Rafi lost his Bangla textbook. His teacher said, &ldquo;Download it from the NCTB website.&rdquo; Rafi typed the address in Chrome, found the book and saved it. His blind cousin listens to textbooks recorded by volunteers.<br>(a) What is a web browser? (b) What is the difference between downloading and uploading? (c) Explain how the page reached Rafi's computer. (d) Analyse how digital content helps students with disabilities.",
         ["(a) Software that finds and displays web pages, such as Chrome.", "(b) Downloading brings files from a server to your device; uploading sends files from your device to a server.",
          "(c) Chrome, the web client, sent an HTTP/HTTPS request to the NCTB web server; the server sent the page back as a response; Chrome displayed it. Saving the book was a download.",
          "(d) Audio books let blind students learn without printed text; screen-readers read e-books aloud; text size can be enlarged for students with low vision; videos with captions help deaf students. Digital content can be changed to suit each learner, so it makes education more equal."]),
        ("Mitu's class is studying the solar system. One group uses a PDF of the textbook, another uses an interactive e-book with 3D planets and quizzes.<br>(a) What is an e-book? (b) Why is EPUB better than PDF for reading on a phone? (c) Compare the two groups' e-books. (d) Which would help students learn more? Give reasons.",
         ["(a) A digital book that is read on a computer, phone or e-reader.", "(b) EPUB text rearranges itself to fit the screen and can include notes and a dictionary; a PDF keeps fixed pages, so text may be tiny on a phone.",
          "(c) The PDF is an exact copy of the printed book: text and pictures only. The smart e-book adds 3D models, sound, video and quizzes, so students can interact.",
          "(d) The interactive e-book, because seeing planets move and answering quizzes keeps students active and shows them at once whether they understood. But it needs a suitable device and the teacher's guidance."]),
    ],
    faq=[
        ("Is the internet the same as Google?", "No. Google is a search engine, one website that helps you find others. The internet is the whole network that connects computers."),
        ("What is the difference between a browser and a search engine?", "A browser (Chrome, Firefox) is the program that shows web pages. A search engine (Google, Bing) is a website you open inside the browser to find pages."),
        ("Why do some addresses start with https and others with http?", "The S means secure: the data is encrypted on the way. Always look for https before typing passwords or payment details."),
        ("Is every free e-book on the internet legal to download?", "No. Download from official sources, such as the NCTB website or the author's site. Copying a book without permission breaks copyright law."),
        ("Is watching a video online downloading?", "Streaming plays the video while it arrives without keeping a permanent copy. Downloading saves the whole file on your device to watch later."),
        ("Can two websites have the same address?", "No. Every domain name is unique in the world, so each URL leads to one place."),
        ("Why does the page look old even after the site was updated?", "Your browser may be showing a saved copy. Press Reload (or Ctrl + F5) to fetch the newest version."),
    ],
)
