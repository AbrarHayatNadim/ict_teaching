# Introduction to Web Design and HTML: Practice questions

## Questions and answers

### Multiple choice

Click an answer for instant feedback.

**1. Which tag links one web page to another?**  
a. <a>  b. <href>  c. <i>  d. <div>  
Answer: a. <a>. href is an attribute of <a>, not a tag.

**2. HTML stands for…**  
a. Hyper Text Markup Language  b. High Text Machine Language  c. Hyperlink Tool Make Language  d. Home Tool Markup Language  
Answer: a. Hyper Text Markup Language. It is a markup language.

**3. Where is the text shown on the browser tab written?**  
a. <body>  b. <title> inside <head>  c. <h1>  d. <p>  
Answer: b. <title> inside <head>. The title element sits in the head.

**4. Which is an empty element?**  
a. <p>  b. <br>  c. <table>  d. <li>  
Answer: b. <br>. br has no closing tag.

**5. What will <p>H<sup>2</sup>O</p> show?**  
a. H2O  b. H_2O  c. H^2O  d. HO  
Answer: c. H^2O. sup raises the 2.

**6. Which is the largest heading?**  
a. <h6>  b. <h1>  c. <head>  d. <h3>  
Answer: b. <h1>. h1 is the largest.

**7. To show 640 × 480 map.jpeg, you need…**  
a. width="640" height="480"  b. Pixw="640" pixel="480"  c. w="640" h="480"  d. PixWid="640" PixHigh="480"  
Answer: a. width="640" height="480". The img attributes are width and height.

**8. Which tag adds an image?**  
a. <img>  b. <fig>  c. <photo>  d. <illus>  
Answer: a. <img>. img with src.

**9. Which attribute opens a link in a new window or tab?**  
a. href  b. src  c. target  d. title  
Answer: c. target. target="_blank".

**10. Which border value shows no border?**  
a. 1  b. 0  c. Alt  d. Null  
Answer: b. 0. border="0".

**11. Which attribute makes a table cell span three columns?**  
a. rowspan="3"  b. colspan="3"  c. cellspacing="3"  d. span="3"  
Answer: b. colspan="3". colspan merges columns.

**12. <ol type="a"> numbers items as…**  
a. 1, 2, 3  b. I, II, III  c. a, b, c  d. • • •  
Answer: c. a, b, c. Small letters.

**13. Which line lets a page show Bangla correctly?**  
a. <meta charset="utf-8">  b. <lang>bn</lang>  c. <font bangla>  d. <br>  
Answer: a. <meta charset="utf-8">. UTF-8 includes Bangla.

**14. In which case do we use domain names?**  
a. Websites  b. Servers  c. Web files  d. Folders  
Answer: a. Websites. A domain name is an easy name for a website's IP address.

**15. Which CSS property sets the space between an element's content and its border?**  
a. margin  b. padding  c. border  d. width  
Answer: b. padding. Margin is outside the border.

### Short questions

**1. What are the elements of HTML?**

The building blocks of a page, each made of an opening tag, content and a closing tag, such as <p>...</p>; some, like <br>, are empty elements.

**2. What is needed to publish a website?**

Web hosting (a server that is always on with a public IP address) and a domain name pointing to it; the site files are uploaded to the server.

**3. Why are domain names easier to use than IP addresses?**

They are meaningful words that are easy to remember and type, while IP addresses are long numbers. A domain also stays the same if the site moves to another server.

**4. What is the difference between a static and a dynamic website?**

A static site shows the same fixed pages to everyone; a dynamic site creates pages from the user's input and a database, such as search results or a logged-in account.

**5. Why is HTML an easy way to build a web page?**

Its tags are simple English-like words, it needs only a text editor and a browser, and mistakes do not stop the page from showing.

### Creative questions

Board format: (a) knowledge, (b) understanding, (c) application, (d) higher-order thinking. Try first, then open the solution.

> **Question 1.** A website was made for X Degree College using only HTML. Its homepage has the image ict.jpg (200 × 300 px). Below the image is a link to notice.html. Above the image, the blue text “Welcome to X Degree College” is shown. The site has no options for user feedback. (a) What are the elements of HTML? (b) What is required to publish a website? Explain. (c) Write the HTML code for the website described. (d) Is the website dynamic? Give reasons.

**Solution to question 1**

1. (a) The building blocks of an HTML page, written with tags, such as headings, paragraphs, links and images.
2. (b) Hosting space on an always-on server with a public IP address, a unique domain name pointing to it, and uploading the site's files.
3. (c) <!DOCTYPE html> <html> <head> <title>X Degree College</title> </head> <body> <h1 style="color:blue;">Welcome to X Degree College</h1> <img src="ict.jpg" alt="ICT" width="200" height="300"> <p><a href="notice.html">Notice</a></p> </body> </html>
4. (d) No. It is static: built only with HTML, it shows the same content to everyone and cannot take input (no feedback form, no server program or database). A dynamic site would need forms with server-side code such as PHP and a database.

> **Question 2.** ABC College, Dhaka, offers Bangla, English, Mathematics and Accounting. Its principal wants a simple homepage showing the subjects in a table with Serial No. and Subject Name as column headings. (a) What is a web page? (b) Describe the importance of domain names. (c) Write HTML code for the homepage of ABC College. (d) Write HTML code that displays the subject table.

**Solution to question 2**

1. (a) A document on the World Wide Web, written in HTML and shown in a browser.
2. (b) A domain name gives a website a unique, easy-to-remember address such as abccollege.edu.bd, builds the institution's identity, and keeps working even if the server's IP address changes.
3. (c) A homepage with a heading, a short welcome paragraph and links, for example: <h1>ABC College, Dhaka</h1><p>Welcome!</p><a href="notice.html">Notice</a> inside the html, head (with title) and body structure. See example 09 in the live editor.
4. (d) <table border="1"> <tr><th>Serial No.</th><th>Subject Name</th></tr> <tr><td>1</td><td>Bangla</td></tr> <tr><td>2</td><td>English</td></tr> <tr><td>3</td><td>Mathematics</td></tr> <tr><td>4</td><td>Accounting</td></tr> </table>
