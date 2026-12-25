# Introduction to Web Design and HTML: Worked examples

## Solved examples

Think about the answer first, then click to see it worked out.

**1. Write the basic structure of an HTML page whose tab shows “My first HTML page” and whose body shows “Hello World!”.**

1. <!DOCTYPE html> <html> <head> <title>My first HTML page</title> </head> <body> Hello World! </body> </html>
2. The title goes in head; visible content goes in body.

**2. What will this show? `<p>H<sup>2</sup>O</p>` Write the correct code for the chemical formula of water.**

1. It shows H^2O: the 2 is raised (superscript), which is wrong for water.
2. Correct: `<p>H<sub>2</sub>O</p>`, which shows H_2O.

**3. Write a nested list: Divisions, with Sylhet having Sunamganj and Habiganj under it.**

1. <ul> <li>Dhaka</li> <li>Sylhet <ul> <li>Sunamganj</li> <li>Habiganj</li> </ul> </li> </ul>

**4. Write an ordered list in Roman numerals that starts from 21.**

1. <ol type="I" start="21"> <li>Nayeem</li> <li>Rohini</li> </ol>
2. It shows XXI. Nayeem, XXII. Rohini. The start value is always a number, even for Roman numerals.

**5. Display map.jpg (100 × 80 pixels) as a link to bangladesh.html, opening in a new tab.**

1. <a href="bangladesh.html" target="_blank"> <img src="map.jpg" alt="Map of Bangladesh" width="100" height="80"> </a>

**6. Make a table for a bill summary where “Month” spans two rows and “Bills” spans three columns.**

1. <table border="1"> <tr><th rowspan="2">Month</th><th colspan="3">Bills</th></tr> <tr><th>Electricity</th><th>Water</th><th>Gas</th></tr> <tr><td>January</td><td>809</td><td>600</td><td>850</td></tr> </table>
2. Try it in the live editor (example 06).

**7. Mimi's Bangla text shows as strange symbols. What should she add?**

1. Add `<meta charset="utf-8">` inside the head, and preferably `<html lang="bn">`.
2. Also save the file in UTF-8 encoding.

**8. Make only the word “red” red in the sentence “This word is red.”**

1. `<p>This word is <span style="color:red;">red</span>.</p>`
2. span marks a part of a line; the style attribute gives it CSS.

**9. Fahim built a website and hosted it, but after some time nobody could open it. What could be wrong?**

1. The hosting period may have expired, or the hosting server is down.
2. The domain name registration may have expired, or the domain no longer points to the server's IP address.
3. If he hosted it on his own computer, that computer may be off or have no public IP address.
