import html as _h


def C(code):
    return '<pre class="code">' + _h.escape(code.strip("\n")) + "</pre>"


CH = dict(
    slug="hsc-4", level="HSC", num=4, repo="hsc/ch4", pages="114&ndash;144",
    title="Introduction to Web Design and HTML",
    tagline="How the web works, how a website is structured, and how to build pages in HTML: headings, paragraphs, formatting, lists, links, images, tables, Bangla text, div, span and CSS, then how to design and publish a website.",
    extra_js=["htmlexamples.js", "demos.js"],
    repo_files=[("code/", "9 example HTML pages used on the web page; open any of them in a browser")],
    topics=[
        dict(id="t-web", video="web", title="The concept of web design",
             simple="A website is like a shop: the shop window you see is the front end (HTML and CSS), the storeroom and the shopkeeper behind it are the back end (the server).",
             notes="""<ul><li>In 1989 <b>Tim Berners-Lee</b> at CERN proposed linked documents (<b>hypertext</b>) on the internet; in 1990 he made the first web browser, called WorldWideWeb. Pages linked by <b>hyperlinks</b> became the World Wide Web.</li>
        <li>Early websites were <b>static</b> (the same page for everyone). Most are now <b>dynamic</b>: they change with the user's input, for example Google, services.nidw.gov.bd, passport.gov.bd.</li>
        <li>Every website has a <b>client</b> (the browser, which sends a <b>request</b>) and a <b>server</b> (which processes it and sends a <b>response</b>). Server software is written in PHP, Python, Ruby, Java and others.</li>
        <li>In the browser, pages are built with <b>HTML</b> (HyperText Markup Language: a markup language, not a programming language), styled with <b>CSS</b> (Cascading Style Sheets), and made interactive with <b>JavaScript</b>.</li></ul>"""),
        dict(id="t-struct", video="struct", title="Website structure and HTML document structure",
             simple="An HTML page is like a letter in an envelope: the envelope (html) holds a small label on the outside (head, with the title) and the letter itself inside (body).",
             notes="""<p>A website has one or more pages. The first page is the <b>homepage</b>; most sites also have pages such as About Us, Contact Us and FAQ.</p>
      <p>An HTML file is plain text saved with the <b>.html</b> extension, written in an editor such as Notepad, Notepad++ or Sublime Text and opened in a browser.</p>""" + C("""<!DOCTYPE html>
<html>
<head>
  <title>My first HTML page</title>
</head>
<body>
  Hello World!
</body>
</html>""") + """<ul><li><code>&lt;!DOCTYPE html&gt;</code> tells the browser this is an HTML5 document; it is not itself an element.</li>
        <li><code>&lt;html&gt;</code> wraps everything. <code>&lt;head&gt;</code> holds information about the page (title, settings, styles). <code>&lt;title&gt;</code> is shown on the browser tab. <code>&lt;body&gt;</code> holds everything you see.</li>
        <li>An <b>element</b> has an opening tag <code>&lt;p&gt;</code>, content and a closing tag <code>&lt;/p&gt;</code>. <b>Empty elements</b> such as <code>&lt;br&gt;</code>, <code>&lt;hr&gt;</code> and <code>&lt;img&gt;</code> have no closing tag.</li>
        <li>Elements can be <b>nested</b> like boxes inside boxes, but must not overlap: <code>&lt;p&gt;&lt;em&gt;Hi&lt;/em&gt;&lt;/p&gt;</code> is right; <code>&lt;p&gt;&lt;em&gt;Hi&lt;/p&gt;&lt;/em&gt;</code> is wrong.</li></ul>"""),
        dict(id="t-text", video="text", title="Headings, paragraphs, line breaks and text formatting",
             simple="Headings are newspaper headlines in six sizes; paragraphs are the blocks of text below them; formatting tags make words bold, slanted or underlined.",
             notes="""<ul><li><b>Headings</b>: <code>&lt;h1&gt;</code> (largest) to <code>&lt;h6&gt;</code> (smallest).</li>
        <li><b>Paragraph</b>: <code>&lt;p&gt;</code> adds space before and after. <b>Line break</b>: <code>&lt;br&gt;</code> starts a new line without a new paragraph. <b>Horizontal line</b>: <code>&lt;hr&gt;</code>. Pressing Enter in the code does not create a new line on the page.</li>
        <li>Formatting: <code>&lt;b&gt;</code> bold, <code>&lt;i&gt;</code> italic, <code>&lt;u&gt;</code> underline, <code>&lt;sup&gt;</code> superscript (a<sup>2</sup>), <code>&lt;sub&gt;</code> subscript (H<sub>2</sub>O), <code>&lt;strong&gt;</code> important, <code>&lt;em&gt;</code> emphasis, <code>&lt;small&gt;</code> smaller text (<code>&lt;big&gt;</code> appears in the textbook but is no longer part of HTML5; use CSS instead).</li>
        <li><b>Comments</b>: <code>&lt;!-- ... --&gt;</code> are notes for programmers; the browser does not show them.</li></ul>"""),
        dict(id="t-list", video="list", title="Lists",
             simple="An unordered list is a shopping list with dots; an ordered list is a ranking with numbers; a nested list is a list inside a list, like districts under a division.",
             notes="""<ul><li><code>&lt;ul&gt;</code> unordered (bulleted) list; <code>&lt;ol&gt;</code> ordered (numbered) list; each item is <code>&lt;li&gt;</code>.</li>
        <li><b>Attributes</b> add information to a tag: <code>&lt;tag attribute="value"&gt;</code>.</li>
        <li><code>&lt;ul type="disc|circle|square"&gt;</code> changes the bullet. <code>&lt;ol type="1|I|i|A|a"&gt;</code> chooses numbers, Roman numerals or letters. <code>start="21"</code> starts counting from 21 (the value is always a number).</li>
        <li>A list placed inside an <code>&lt;li&gt;</code> makes a <b>nested list</b>.</li></ul>"""),
        dict(id="t-link", video="link", title="Hyperlinks and images",
             simple="A hyperlink is a doorway: click it and you go to another page. An image tag is a picture frame that points to where the picture is kept.",
             notes="""<ul><li><b>Link</b>: <code>&lt;a href="http://www.dhakadiv.gov.bd/"&gt;Dhaka&lt;/a&gt;</code>. The <b>href</b> attribute holds the address (URL). <code>target="_blank"</code> opens it in a new tab; <code>_self</code> (the default) opens it in the same tab.</li>
        <li><b>Image</b>: <code>&lt;img src="image.jpg" alt="description" width="300" height="200"&gt;</code>. It is an empty element. <b>src</b> is the location: just the file name if it is in the same folder, otherwise a path or web address. <b>alt</b> describes the picture for people who cannot see it.</li>
        <li>Put an <code>&lt;img&gt;</code> inside an <code>&lt;a&gt;</code> to make a clickable image.</li></ul>"""),
        dict(id="t-table", video="table", title="Tables",
             simple="An HTML table is built row by row, like filling a register: each tr is a row, each td a box in that row, and th is a heading box.",
             notes="""<ul><li><code>&lt;table&gt;</code> holds the table; <code>&lt;tr&gt;</code> a row; <code>&lt;th&gt;</code> a heading cell (bold, centred); <code>&lt;td&gt;</code> a data cell. Optional sections: <code>&lt;thead&gt;</code>, <code>&lt;tbody&gt;</code>, <code>&lt;tfoot&gt;</code>; title: <code>&lt;caption&gt;</code>.</li>
        <li>Attributes used in the textbook: <code>border="1"</code> draws borders; <code>cellspacing</code> is the gap between cells; <code>cellpadding</code> is the space inside a cell. (Modern pages do this with CSS.)</li>
        <li><b>Merging</b>: <code>rowspan="2"</code> makes a cell two rows tall; <code>colspan="3"</code> makes it three columns wide.</li>
        <li>Links and images can go inside a <code>&lt;td&gt;</code>.</li></ul>"""),
        dict(id="t-bangla", video="bangla", title="Bangla in a web page",
             simple="To show Bangla correctly, the page must tell the browser which alphabet book to use: UTF-8, which has every Bangla letter.",
             notes="""<ul><li>Add <code>&lt;meta charset="utf-8"&gt;</code> inside <code>&lt;head&gt;</code>. It tells the browser to read the text as UTF-8 Unicode, which includes Bangla.</li>
        <li><code>&lt;html lang="bn"&gt;</code> tells browsers and search engines the page is in Bangla (en-US for American English, en-GB for British).</li>
        <li>Type Bangla with a Unicode keyboard such as Avro, and save the file as UTF-8.</li></ul>"""),
        dict(id="t-css", video="css", title="div, span, the style attribute and CSS",
             simple="div is a box for a whole section of a page; span is a highlighter for a few words. CSS is the clothing: colour, size, border and position.",
             notes="""<ul><li><code>&lt;div&gt;</code> groups a block (a section, a card). <code>&lt;span&gt;</code> marks a small part of text inside a line.</li>
        <li>The <b>style attribute</b> sets CSS on one element: <code>&lt;span style="color:red;"&gt;</code>. Several properties are separated by semicolons.</li>
        <li>To style many elements the same way, write CSS once in a <code>&lt;style&gt;</code> element inside <code>&lt;head&gt;</code>.</li></ul>
      <table class="tt"><tr><th>Property</th><th>Use</th></tr>
      <tr><td>width, height</td><td>size of the element</td></tr><tr><td>font-family, font-size</td><td>font and its size</td></tr>
      <tr><td>margin</td><td>space outside the element</td></tr><tr><td>padding</td><td>space between content and border</td></tr>
      <tr><td>border</td><td>the border line</td></tr><tr><td>text-align</td><td>left, right or center</td></tr>
      <tr><td>color, background-color</td><td>text colour and background colour</td></tr></table>"""),
        dict(id="t-publish", video="publish", title="Designing and publishing a website",
             simple="Building a website is like building a house: first draw the plan (wireframe), then build it (front end and back end), then rent land with an address (hosting and a domain name) so people can visit.",
             notes="""<ul><li><b>Design</b>: decide the features (for example, a Q&amp;A site where users register, ask, answer and vote), then sketch the layout of every page: a <b>wireframe</b>, on paper or in tools such as Illustrator or GIMP.</li>
        <li><b>Development</b>: the <b>front end</b> (HTML, CSS, JavaScript, what users see) and the <b>back end</b> (server code and database). A developer who does both is a <b>full-stack</b> developer. Then test and debug.</li>
        <li><b>Publishing</b>: the site must be on a computer that is always on and connected, with a public <b>IP address</b>. Companies rent such space: <b>web hosting</b>.</li>
        <li>IP addresses are hard to remember, so we buy a <b>domain name</b> (for example bangladesh.gov.bd or wikipedia.org), which must be unique, and connect it to the hosting server.</li></ul>"""),
    ],
    demos="""      <div class="demo">
        <h3>Live HTML editor</h3>
        <p class="note">Choose an example or type your own HTML on the left. The page on the right updates as you type. (Pictures named in the examples are replaced by a grey placeholder.)</p>
        <div style="display:flex;gap:8px;flex-wrap:wrap;margin-bottom:8px"><select id="heSel" style="font:600 15px Inter,sans-serif;padding:7px;border-radius:8px;max-width:100%"></select>
          <button class="btn ghost" id="heReset">Reset example</button></div>
        <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:10px">
          <textarea id="heCode" spellcheck="false" style="width:100%;min-height:340px;box-sizing:border-box;font:14px/1.5 Consolas,Menlo,monospace;padding:12px;border-radius:8px;border:1.5px solid #c9d3df;background:#0f1b2a;color:#e8f1f8;tab-size:2"></textarea>
          <iframe id="heView" title="Result" sandbox="" style="width:100%;min-height:340px;border:1.5px solid #c9d3df;border-radius:8px;background:#fff"></iframe>
        </div>
        <div class="out" id="heOut"></div>
      </div>""",
    code="""      <p>The nine example pages are saved as real <code>.html</code> files on GitHub. Download one, open it in Notepad to edit, and double-click it to see it in your browser.</p>
      <p><a class="btn ghost" href="https://github.com/AbrarHayatNadim/ict_teaching/tree/main/hsc/ch4/code">All HTML examples on GitHub</a></p>""",
    examples=[
        ("Write the basic structure of an HTML page whose tab shows &ldquo;My first HTML page&rdquo; and whose body shows &ldquo;Hello World!&rdquo;.",
         [C("""<!DOCTYPE html>
<html>
<head>
  <title>My first HTML page</title>
</head>
<body>
  Hello World!
</body>
</html>"""), "The title goes in head; visible content goes in body."]),
        ("What will this show? <code>&lt;p&gt;H&lt;sup&gt;2&lt;/sup&gt;O&lt;/p&gt;</code> Write the correct code for the chemical formula of water.",
         ["It shows H<sup>2</sup>O: the 2 is raised (superscript), which is wrong for water.", "Correct: <code>&lt;p&gt;H&lt;sub&gt;2&lt;/sub&gt;O&lt;/p&gt;</code>, which shows H<sub>2</sub>O."]),
        ("Write a nested list: Divisions, with Sylhet having Sunamganj and Habiganj under it.",
         [C("""<ul>
  <li>Dhaka</li>
  <li>Sylhet
    <ul>
      <li>Sunamganj</li>
      <li>Habiganj</li>
    </ul>
  </li>
</ul>""")]),
        ("Write an ordered list in Roman numerals that starts from 21.",
         [C("""<ol type="I" start="21">
  <li>Nayeem</li>
  <li>Rohini</li>
</ol>"""), "It shows XXI. Nayeem, XXII. Rohini. The start value is always a number, even for Roman numerals."]),
        ("Display map.jpg (100 &times; 80 pixels) as a link to bangladesh.html, opening in a new tab.",
         [C("""<a href="bangladesh.html" target="_blank">
  <img src="map.jpg" alt="Map of Bangladesh" width="100" height="80">
</a>""")]),
        ("Make a table for a bill summary where &ldquo;Month&rdquo; spans two rows and &ldquo;Bills&rdquo; spans three columns.",
         [C("""<table border="1">
  <tr><th rowspan="2">Month</th><th colspan="3">Bills</th></tr>
  <tr><th>Electricity</th><th>Water</th><th>Gas</th></tr>
  <tr><td>January</td><td>809</td><td>600</td><td>850</td></tr>
</table>"""), "Try it in the live editor (example 06)."]),
        ("Mimi's Bangla text shows as strange symbols. What should she add?",
         ["Add <code>&lt;meta charset=\"utf-8\"&gt;</code> inside the head, and preferably <code>&lt;html lang=\"bn\"&gt;</code>.", "Also save the file in UTF-8 encoding."]),
        ("Make only the word &ldquo;red&rdquo; red in the sentence &ldquo;This word is red.&rdquo;",
         ["<code>&lt;p&gt;This word is &lt;span style=\"color:red;\"&gt;red&lt;/span&gt;.&lt;/p&gt;</code>", "span marks a part of a line; the style attribute gives it CSS."]),
        ("Fahim built a website and hosted it, but after some time nobody could open it. What could be wrong?",
         ["The hosting period may have expired, or the hosting server is down.", "The domain name registration may have expired, or the domain no longer points to the server's IP address.",
          "If he hosted it on his own computer, that computer may be off or have no public IP address."]),
    ],
    mcq=[
        ("Which tag links one web page to another?", ["&lt;a&gt;", "&lt;href&gt;", "&lt;i&gt;", "&lt;div&gt;"], "a", "href is an attribute of &lt;a&gt;, not a tag."),
        ("HTML stands for&hellip;", ["Hyper Text Markup Language", "High Text Machine Language", "Hyperlink Tool Make Language", "Home Tool Markup Language"], "a", "It is a markup language."),
        ("Where is the text shown on the browser tab written?", ["&lt;body&gt;", "&lt;title&gt; inside &lt;head&gt;", "&lt;h1&gt;", "&lt;p&gt;"], "b", "The title element sits in the head."),
        ("Which is an empty element?", ["&lt;p&gt;", "&lt;br&gt;", "&lt;table&gt;", "&lt;li&gt;"], "b", "br has no closing tag."),
        ("What will &lt;p&gt;H&lt;sup&gt;2&lt;/sup&gt;O&lt;/p&gt; show?", ["H2O", "H<sub>2</sub>O", "H<sup>2</sup>O", "HO"], "c", "sup raises the 2."),
        ("Which is the largest heading?", ["&lt;h6&gt;", "&lt;h1&gt;", "&lt;head&gt;", "&lt;h3&gt;"], "b", "h1 is the largest."),
        ("To show 640 &times; 480 map.jpeg, you need&hellip;", ["width=\"640\" height=\"480\"", "Pixw=\"640\" pixel=\"480\"", "w=\"640\" h=\"480\"", "PixWid=\"640\" PixHigh=\"480\""], "a", "The img attributes are width and height."),
        ("Which tag adds an image?", ["&lt;img&gt;", "&lt;fig&gt;", "&lt;photo&gt;", "&lt;illus&gt;"], "a", "img with src."),
        ("Which attribute opens a link in a new window or tab?", ["href", "src", "target", "title"], "c", "target=\"_blank\"."),
        ("Which border value shows no border?", ["1", "0", "Alt", "Null"], "b", "border=\"0\"."),
        ("Which attribute makes a table cell span three columns?", ["rowspan=\"3\"", "colspan=\"3\"", "cellspacing=\"3\"", "span=\"3\""], "b", "colspan merges columns."),
        ("&lt;ol type=\"a\"&gt; numbers items as&hellip;", ["1, 2, 3", "I, II, III", "a, b, c", "&bull; &bull; &bull;"], "c", "Small letters."),
        ("Which line lets a page show Bangla correctly?", ["&lt;meta charset=\"utf-8\"&gt;", "&lt;lang&gt;bn&lt;/lang&gt;", "&lt;font bangla&gt;", "&lt;br&gt;"], "a", "UTF-8 includes Bangla."),
        ("In which case do we use domain names?", ["Websites", "Servers", "Web files", "Folders"], "a", "A domain name is an easy name for a website's IP address."),
        ("Which CSS property sets the space between an element's content and its border?", ["margin", "padding", "border", "width"], "b", "Margin is outside the border."),
    ],
    short=[
        ("What are the elements of HTML?", "The building blocks of a page, each made of an opening tag, content and a closing tag, such as &lt;p&gt;...&lt;/p&gt;; some, like &lt;br&gt;, are empty elements."),
        ("What is needed to publish a website?", "Web hosting (a server that is always on with a public IP address) and a domain name pointing to it; the site files are uploaded to the server."),
        ("Why are domain names easier to use than IP addresses?", "They are meaningful words that are easy to remember and type, while IP addresses are long numbers. A domain also stays the same if the site moves to another server."),
        ("What is the difference between a static and a dynamic website?", "A static site shows the same fixed pages to everyone; a dynamic site creates pages from the user's input and a database, such as search results or a logged-in account."),
        ("Why is HTML an easy way to build a web page?", "Its tags are simple English-like words, it needs only a text editor and a browser, and mistakes do not stop the page from showing."),
    ],
    creative=[
        ("A website was made for X Degree College using only HTML. Its homepage has the image ict.jpg (200 &times; 300 px). Below the image is a link to notice.html. Above the image, the blue text &ldquo;Welcome to X Degree College&rdquo; is shown. The site has no options for user feedback.<br>(a) What are the elements of HTML? (b) What is required to publish a website? Explain. (c) Write the HTML code for the website described. (d) Is the website dynamic? Give reasons.",
         ["(a) The building blocks of an HTML page, written with tags, such as headings, paragraphs, links and images.", "(b) Hosting space on an always-on server with a public IP address, a unique domain name pointing to it, and uploading the site's files.",
          "(c) " + C("""<!DOCTYPE html>
<html>
<head>
  <title>X Degree College</title>
</head>
<body>
  <h1 style="color:blue;">Welcome to X Degree College</h1>
  <img src="ict.jpg" alt="ICT" width="200" height="300">
  <p><a href="notice.html">Notice</a></p>
</body>
</html>"""),
          "(d) No. It is static: built only with HTML, it shows the same content to everyone and cannot take input (no feedback form, no server program or database). A dynamic site would need forms with server-side code such as PHP and a database."]),
        ("ABC College, Dhaka, offers Bangla, English, Mathematics and Accounting. Its principal wants a simple homepage showing the subjects in a table with Serial No. and Subject Name as column headings.<br>(a) What is a web page? (b) Describe the importance of domain names. (c) Write HTML code for the homepage of ABC College. (d) Write HTML code that displays the subject table.",
         ["(a) A document on the World Wide Web, written in HTML and shown in a browser.", "(b) A domain name gives a website a unique, easy-to-remember address such as abccollege.edu.bd, builds the institution's identity, and keeps working even if the server's IP address changes.",
          "(c) A homepage with a heading, a short welcome paragraph and links, for example: &lt;h1&gt;ABC College, Dhaka&lt;/h1&gt;&lt;p&gt;Welcome!&lt;/p&gt;&lt;a href=\"notice.html\"&gt;Notice&lt;/a&gt; inside the html, head (with title) and body structure. See example 09 in the live editor.",
          "(d) " + C("""<table border="1">
  <tr><th>Serial No.</th><th>Subject Name</th></tr>
  <tr><td>1</td><td>Bangla</td></tr>
  <tr><td>2</td><td>English</td></tr>
  <tr><td>3</td><td>Mathematics</td></tr>
  <tr><td>4</td><td>Accounting</td></tr>
</table>""")]),
    ],
    faq=[
        ("Is HTML a programming language?", "No. It is a markup language: it describes what each part of a page is (heading, paragraph, image). It has no decisions or loops. JavaScript is the programming language of the browser."),
        ("Do capital letters matter in tags?", "No, &lt;P&gt; and &lt;p&gt; work the same, but always using small letters is the standard style."),
        ("My image does not show. Why?", "Usually the file name or folder in src is wrong (check spelling, capital letters and the extension .jpg/.png), or the image is not in the same folder as the HTML file."),
        ("Why does pressing Enter in my code not make a new line on the page?", "Browsers ignore extra spaces and line breaks in the code. Use &lt;br&gt; for a new line or &lt;p&gt; for a new paragraph."),
        ("What is the difference between margin and padding?", "Padding is the space inside the border, around the content. Margin is the space outside the border, between this element and others."),
        ("Are border, cellspacing and cellpadding still used?", "They still work and appear in the textbook and exams, but modern websites set table borders and spacing with CSS."),
        ("Where can I publish my practice website for free?", "Services such as GitHub Pages host simple HTML sites free of charge, with an address like yourname.github.io."),
    ],
)
