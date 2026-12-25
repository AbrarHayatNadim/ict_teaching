# Introduction to Web Design and HTML: lesson video scripts

Each topic on the web page starts with a short interactive video. These are the words of every scene, so the lesson can also be told in class without a screen. Questions marked **Your turn** stop the video until the student answers.

## 1. How the web works

1. In 1989 Tim Berners-Lee imagined documents that link to each other with a click: **hypertext**. In 1990 he built the first browser. The World Wide Web was born.
2. Your browser is the **client**: it sends a request. The **server** sends back the page. Server programs are written in languages like PHP, Python or Java.
3. A page is like a person: **HTML** is the skeleton, **CSS** the clothes, and **JavaScript** the movement. A website is like a shop: the front end is the shop window, the back end the storeroom.
   - **Your turn:** Which language gives a page its structure? (HTML / CSS / PHP). Answer: **HTML**. CSS styles it; PHP runs on the server.

## 2. The shape of an HTML page

1. An HTML page is like a letter in an envelope. **&lt;html&gt;** is the envelope that holds everything.
2. On the outside, a small label: **&lt;head&gt;**, with the **&lt;title&gt;** that appears on the browser tab. Inside, the letter itself: **&lt;body&gt;**, everything you see.
3. Most elements have an opening tag and a closing tag with a slash: &lt;p&gt; … &lt;/p&gt;. A few are **empty** and stand alone: &lt;br&gt;, &lt;hr&gt;, &lt;img&gt;.
4. Boxes can go inside boxes, but they must not overlap. Close the inner one first.
   - **Your turn:** Where is the title shown on the browser tab written? (Inside <body> / Inside <head>). Answer: **Inside <head>**. <title> goes in the head.

## 3. Headings, paragraphs and formatting

1. Headings are like newspaper headlines in six sizes: **&lt;h1&gt;** is the biggest, **&lt;h6&gt;** the smallest.
2. **&lt;p&gt;** makes a paragraph with space around it. **&lt;br&gt;** just starts a new line. Pressing Enter in your code does nothing on the page!
3. Formatting: **&lt;b&gt; bold**, &lt;i&gt; italic, &lt;u&gt; underline, &lt;sup&gt; for a² and &lt;sub&gt; for H₂O.
   - **Your turn:** Which tag writes the 2 in H₂O? (<sup> / <sub> / <b>). Answer: **<sub>**. sub lowers the text; sup raises it.

## 4. Lists: dots, numbers and lists inside lists

1. **&lt;ul&gt;** makes a dotted (unordered) list; each item is **&lt;li&gt;**. Add type="square" or "circle" to change the dot.
2. **&lt;ol&gt;** numbers them. type="I" gives Roman numerals, type="a" small letters, and start="21" begins counting at 21.
3. Put a list inside an &lt;li&gt; and you get a **nested list**, like districts under a division.
   - **Your turn:** Which attribute makes a numbered list begin at 21? (type="21" / start="21" / begin="21"). Answer: **start="21"**. start sets the first number.

## 5. Links and images

1. A link is a doorway. **&lt;a href="…"&gt;** holds the address; the words between the tags are what you click.
2. Add **target="_blank"** and the page opens in a new tab.
3. **&lt;img src="photo.jpg" width="300" height="200"&gt;** shows a picture. src says where the picture is kept; it has no closing tag. Put it inside &lt;a&gt; to make a clickable picture.
   - **Your turn:** Which attribute of <img> says where the picture is? (href / src / alt). Answer: **src**. src = source.

## 6. Tables: row by row

1. A table is built row by row. **&lt;tr&gt;** is a row. Inside it, **&lt;th&gt;** is a heading box and **&lt;td&gt;** a data box.
2. **border="1"** draws lines, **cellpadding** adds space inside each box, **cellspacing** sets the gap between boxes.
3. **colspan="3"** stretches a box across three columns. **rowspan="2"** makes it two rows tall.
   - **Your turn:** Which attribute makes a cell cover three columns? (rowspan="3" / colspan="3"). Answer: **colspan="3"**. col = column.

## 7. Bangla on a web page

1. Without the right setting, Bangla can appear as strange symbols, because the browser is reading it with the wrong alphabet book.
2. Add **&lt;meta charset="utf-8"&gt;** in the head. UTF-8 is the alphabet book with every Bangla letter. Add lang="bn" to say the page is in Bangla.
   - **Your turn:** Which line makes Bangla show correctly? (<meta charset="utf-8"> / <br> / <b>). Answer: **<meta charset="utf-8">**. UTF-8 contains Bangla characters.

## 8. div, span and CSS

1. **&lt;div&gt;** is a box for a whole section. **&lt;span&gt;** is a highlighter for a few words inside a line.
2. CSS is the clothing. The **style** attribute dresses one element: style="background-color: pink; color: darkred;"
3. **padding** is space inside the border; **margin** is space outside it. To style many boxes at once, write the CSS once inside a &lt;style&gt; tag in the head.
   - **Your turn:** Which CSS property sets the space inside the border? (margin / padding / width). Answer: **padding**. Margin is outside the border.

## 9. Designing and publishing a website

1. Building a website is like building a house. First the plan: what can users do? Then draw every page roughly: a **wireframe**.
2. Then build: the **front end** people see (HTML, CSS, JavaScript) and the **back end** on the server (code and database). Someone who does both is a full-stack developer.
3. To open the doors, the site must sit on a computer that is always on, with a public **IP address**. We rent one: **web hosting**. Then we buy an easy name, the **domain name**, like bangladesh.gov.bd.
   - **Your turn:** Why do websites use domain names? (IP numbers are hard to remember / Domains are faster than light). Answer: **IP numbers are hard to remember**. A name is easier than a number.
