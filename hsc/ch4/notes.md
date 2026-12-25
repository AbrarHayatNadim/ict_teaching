# Introduction to Web Design and HTML: Notes

## Lessons: video, simple words and notes

Press play on a video, or step through it with the arrows. Each video stops with a question for you. Tick “Read aloud” to hear it.

### 1. The concept of web design

> **In simple words:** A website is like a shop: the shop window you see is the front end (HTML and CSS), the storeroom and the shopkeeper behind it are the back end (the server).

*Video: web (see videos.md, or play it on the web page)*

- In 1989 **Tim Berners-Lee** at CERN proposed linked documents (**hypertext**) on the internet; in 1990 he made the first web browser, called WorldWideWeb. Pages linked by **hyperlinks** became the World Wide Web.
- Early websites were **static** (the same page for everyone). Most are now **dynamic**: they change with the user's input, for example Google, services.nidw.gov.bd, passport.gov.bd.
- Every website has a **client** (the browser, which sends a **request**) and a **server** (which processes it and sends a **response**). Server software is written in PHP, Python, Ruby, Java and others.
- In the browser, pages are built with **HTML** (HyperText Markup Language: a markup language, not a programming language), styled with **CSS** (Cascading Style Sheets), and made interactive with **JavaScript**.

### 2. Website structure and HTML document structure

> **In simple words:** An HTML page is like a letter in an envelope: the envelope (html) holds a small label on the outside (head, with the title) and the letter itself inside (body).

*Video: struct (see videos.md, or play it on the web page)*

A website has one or more pages. The first page is the **homepage**; most sites also have pages such as About Us, Contact Us and FAQ.

An HTML file is plain text saved with the **.html** extension, written in an editor such as Notepad, Notepad++ or Sublime Text and opened in a browser.

```c
<!DOCTYPE html>
<html>
<head>
  <title>My first HTML page</title>
</head>
<body>
  Hello World!
</body>
</html>
```

- `<!DOCTYPE html>` tells the browser this is an HTML5 document; it is not itself an element.
- `<html>` wraps everything. `<head>` holds information about the page (title, settings, styles). `<title>` is shown on the browser tab. `<body>` holds everything you see.
- An **element** has an opening tag `<p>`, content and a closing tag `</p>`. **Empty elements** such as `<br>`, `<hr>` and `<img>` have no closing tag.
- Elements can be **nested** like boxes inside boxes, but must not overlap: `<p><em>Hi</em></p>` is right; `<p><em>Hi</p></em>` is wrong.

### 3. Headings, paragraphs, line breaks and text formatting

> **In simple words:** Headings are newspaper headlines in six sizes; paragraphs are the blocks of text below them; formatting tags make words bold, slanted or underlined.

*Video: text (see videos.md, or play it on the web page)*

- **Headings**: `<h1>` (largest) to `<h6>` (smallest).
- **Paragraph**: `<p>` adds space before and after. **Line break**: `<br>` starts a new line without a new paragraph. **Horizontal line**: `<hr>`. Pressing Enter in the code does not create a new line on the page.
- Formatting: `<b>` bold, `<i>` italic, `<u>` underline, `<sup>` superscript (a^2), `<sub>` subscript (H_2O), `<strong>` important, `<em>` emphasis, `<small>` smaller text (`<big>` appears in the textbook but is no longer part of HTML5; use CSS instead).
- **Comments**: `<!-- ... -->` are notes for programmers; the browser does not show them.

### 4. Lists

> **In simple words:** An unordered list is a shopping list with dots; an ordered list is a ranking with numbers; a nested list is a list inside a list, like districts under a division.

*Video: list (see videos.md, or play it on the web page)*

- `<ul>` unordered (bulleted) list; `<ol>` ordered (numbered) list; each item is `<li>`.
- **Attributes** add information to a tag: `<tag attribute="value">`.
- `<ul type="disc|circle|square">` changes the bullet. `<ol type="1|I|i|A|a">` chooses numbers, Roman numerals or letters. `start="21"` starts counting from 21 (the value is always a number).
- A list placed inside an `<li>` makes a **nested list**.

### 5. Hyperlinks and images

> **In simple words:** A hyperlink is a doorway: click it and you go to another page. An image tag is a picture frame that points to where the picture is kept.

*Video: link (see videos.md, or play it on the web page)*

- **Link**: `<a href="http://www.dhakadiv.gov.bd/">Dhaka</a>`. The **href** attribute holds the address (URL). `target="_blank"` opens it in a new tab; `_self` (the default) opens it in the same tab.
- **Image**: `<img src="image.jpg" alt="description" width="300" height="200">`. It is an empty element. **src** is the location: just the file name if it is in the same folder, otherwise a path or web address. **alt** describes the picture for people who cannot see it.
- Put an `<img>` inside an `<a>` to make a clickable image.

### 6. Tables

> **In simple words:** An HTML table is built row by row, like filling a register: each tr is a row, each td a box in that row, and th is a heading box.

*Video: table (see videos.md, or play it on the web page)*

- `<table>` holds the table; `<tr>` a row; `<th>` a heading cell (bold, centred); `<td>` a data cell. Optional sections: `<thead>`, `<tbody>`, `<tfoot>`; title: `<caption>`.
- Attributes used in the textbook: `border="1"` draws borders; `cellspacing` is the gap between cells; `cellpadding` is the space inside a cell. (Modern pages do this with CSS.)
- **Merging**: `rowspan="2"` makes a cell two rows tall; `colspan="3"` makes it three columns wide.
- Links and images can go inside a `<td>`.

### 7. Bangla in a web page

> **In simple words:** To show Bangla correctly, the page must tell the browser which alphabet book to use: UTF-8, which has every Bangla letter.

*Video: bangla (see videos.md, or play it on the web page)*

- Add `<meta charset="utf-8">` inside `<head>`. It tells the browser to read the text as UTF-8 Unicode, which includes Bangla.
- `<html lang="bn">` tells browsers and search engines the page is in Bangla (en-US for American English, en-GB for British).
- Type Bangla with a Unicode keyboard such as Avro, and save the file as UTF-8.

### 8. div, span, the style attribute and CSS

> **In simple words:** div is a box for a whole section of a page; span is a highlighter for a few words. CSS is the clothing: colour, size, border and position.

*Video: css (see videos.md, or play it on the web page)*

- `<div>` groups a block (a section, a card). `<span>` marks a small part of text inside a line.
- The **style attribute** sets CSS on one element: `<span style="color:red;">`. Several properties are separated by semicolons.
- To style many elements the same way, write CSS once in a `<style>` element inside `<head>`.

| Property | Use |
|---|---|
| width, height | size of the element |
| font-family, font-size | font and its size |
| margin | space outside the element |
| padding | space between content and border |
| border | the border line |
| text-align | left, right or center |
| color, background-color | text colour and background colour |

### 9. Designing and publishing a website

> **In simple words:** Building a website is like building a house: first draw the plan (wireframe), then build it (front end and back end), then rent land with an address (hosting and a domain name) so people can visit.

*Video: publish (see videos.md, or play it on the web page)*

- **Design**: decide the features (for example, a Q&A site where users register, ask, answer and vote), then sketch the layout of every page: a **wireframe**, on paper or in tools such as Illustrator or GIMP.
- **Development**: the **front end** (HTML, CSS, JavaScript, what users see) and the **back end** (server code and database). A developer who does both is a **full-stack** developer. Then test and debug.
- **Publishing**: the site must be on a computer that is always on and connected, with a public **IP address**. Companies rent such space: **web hosting**.
- IP addresses are hard to remember, so we buy a **domain name** (for example bangladesh.gov.bd or wikipedia.org), which must be unique, and connect it to the hosting server.
