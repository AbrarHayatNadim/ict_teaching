CH = dict(
    slug="ssc-4", level="SSC", num=4, repo="ssc/ch4", pages="56&ndash;68",
    title="My Writings and Accounts",
    tagline="Writing and formatting documents in a word processor, and keeping accounts with spreadsheet formulas for multiplying, dividing and percentages.",
    extra_js=["demos.js"],
    topics=[
        dict(id="t-wp", video="wp", title="Why use a word processor?",
             simple="A word processor is a notebook that never runs out of pages, where you can rub out, move and decorate words as often as you like without ever rewriting the whole page.",
             notes="""<p>We write stories, letters, reports, lists and accounts. Software for this is called <b>office software</b>: a <b>word processor</b> for writing (for example Microsoft Word) and a <b>spreadsheet</b> for calculations (for example Microsoft Excel). The steps below use Microsoft Office 2007, which many schools use; newer versions work the same way with a few buttons in different places.</p>
      <ul><li>Mistakes can be corrected at once; text can be moved, added or deleted without rewriting.</li>
        <li>Text can be decorated: size, colour, boxes; pictures, tables and charts can be added.</li>
        <li>A document can be saved and reused, printed many times, sent electronically, and stored safely.</li>
        <li><b>Find and Replace</b> finds a word anywhere and replaces it; the <b>spell-checker</b> catches spelling mistakes.</li>
        <li>A document used again and again (for example a weekly lab report) can be saved as a <b>template</b>.</li></ul>"""),
        dict(id="t-file", video="file", title="New, Open, Save and Save As",
             simple="Saving a file is like putting your homework in a labelled folder in the cupboard, so you can find it tomorrow. 'Save As' makes a second copy with a different label.",
             notes="""<p>In Word 2007 these are under the round <b>Office button</b> at the top left (in newer versions, the <b>File</b> tab):</p>
      <table class="tt"><tr><th>Command</th><th>Use</th></tr>
      <tr><td>New</td><td>Start a new, blank document.</td></tr>
      <tr><td>Open</td><td>Open a document saved earlier.</td></tr>
      <tr><td>Save</td><td>Save the document. The first time, it asks for a name and place.</td></tr>
      <tr><td>Save As</td><td>Save a copy under a different name, place or type, keeping the original.</td></tr>
      <tr><td>Close</td><td>Close the open document.</td></tr></table>
      <div class="tip">Keyboard shortcuts: Ctrl + N (new), Ctrl + O (open), Ctrl + S (save), Ctrl + P (print), Ctrl + Z (undo).</div>"""),
        dict(id="t-font", video="font", title="Formatting text: font, size and colour",
             simple="Formatting is dressing your words: a bigger size for the heading, bold for important words, a colour to make something stand out.",
             notes="""<ul><li>A <b>font</b> is a style of letters, for example Times New Roman, Arial or, for Bangla, SutonnyMJ or Nikosh.</li>
        <li>First <b>select</b> the text, then choose the font, size and colour in the <b>Font</b> group of the Home tab.</li>
        <li><b>B</b> bold, <i>I</i> italic, <u>U</u> underline, and buttons to make text bigger or smaller.</li>
        <li>Use formatting to make the most important information easy to see, not to decorate every word.</li></ul>"""),
        dict(id="t-list", video="list", title="Bullets, numbering and line spacing",
             simple="Bullets turn a long sentence into a neat shopping list. Line spacing is the gap between lines, like the lines of a ruled exercise book.",
             notes="""<ul><li><b>Bullets</b> mark list items with a sign (&bull;) when order does not matter, for example a list of fruits.</li>
        <li><b>Numbering</b> uses 1, 2, 3 or a, b, c when order matters, for example steps of an experiment or rivers ranked by length.</li>
        <li>Both are in the <b>Paragraph</b> group of the Home tab.</li>
        <li><b>Line spacing</b> sets the gap between lines (1.0, 1.5, 2.0). Select the text first, then choose. Page Layout &rarr; Spacing sets the space before and after a paragraph.</li></ul>"""),
        dict(id="t-insert", video="insert", title="Inserting tables, pictures, shapes and WordArt",
             simple="The Insert tab is a toolbox: from it you can bring a table, a photo, a shape or fancy letters into your writing.",
             notes="""<ul><li><b>Table</b>: Insert &rarr; Table &rarr; Insert Table, then choose the number of columns and rows. Good for a list of students with name, father's name, age and roll number.</li>
        <li><b>Picture</b>: Insert &rarr; Picture, choose the file. Clip Art, Shapes, SmartArt and Charts are in the same Illustrations group.</li>
        <li><b>WordArt</b>: Insert &rarr; WordArt gives decorated letters, for example for your school's name on a poster.</li></ul>"""),
        dict(id="t-page", video="page", title="Margins, page numbers and spell-check",
             simple="Margins are the empty borders around a page, like the frame around a photo. Page numbers help readers find their place. The spell-checker is a friend who underlines your spelling mistakes.",
             notes="""<ul><li><b>Margins</b>: Page Layout &rarr; Margins; choose a preset or Custom Margins.</li>
        <li><b>Page numbers</b>: Insert &rarr; Page Number; choose top or bottom of the page.</li>
        <li><b>Spell-check</b>: wrongly spelt words are underlined in red; right-click for suggestions, or use Review &rarr; Spelling &amp; Grammar. Choose the right dictionary language: with American English, the British spelling <i>colour</i> is marked wrong. Names of people and places may be marked wrong even when correct, so check yourself; you can add words to the dictionary.</li></ul>"""),
        dict(id="t-ss", video="ss", title="Spreadsheets and their uses",
             simple="A spreadsheet is a giant table of boxes that can do sums by itself. Change one number and every total changes at once, like a shopkeeper's calculator and notebook in one.",
             notes="""<ul><li>A <b>spreadsheet</b> stores and analyses data in rows and columns. Columns are named by letters (A, B, C&hellip;), rows by numbers (1, 2, 3&hellip;). Each box is a <b>cell</b>, named by its column and row, for example <b>B3</b>.</li>
        <li>It handles numbers and text, classifies data by rows and columns, calculates with <b>formulas</b>, analyses data with functions and shows it as charts.</li>
        <li>Uses: exam results, family income and expenses, budgets, salaries, airline bookings, income tax, counting votes, players' records.</li></ul>"""),
        dict(id="t-formula", video="formula", title="Formulas: multiplying and dividing",
             simple="A formula is a sum you write once in a cell. It always starts with '=', and instead of numbers you name the cells, so the answer updates itself when a number changes.",
             notes="""<ul><li>Every formula begins with <b>=</b>. Signs: <b>+</b> add, <b>&minus;</b> subtract, <b>*</b> multiply, <b>/</b> divide.</li>
        <li><b>Multiply</b>: type <code>=B2*C2</code> in the result cell and press Enter. Or use the function <code>=PRODUCT(B2:C2)</code>, which multiplies every cell in the range: <code>=PRODUCT(A2:C2)</code> multiplies length &times; width &times; height.</li>
        <li><b>Divide</b>: <code>=A2/B2</code> divides A2 by B2, for example monthly income &divide; days = daily income.</li>
        <li>Other useful functions: <code>=SUM(B2:B6)</code> adds a range, <code>=AVERAGE(B2:B6)</code> finds the average.</li>
        <li>A colon (B2:C2) means &ldquo;from B2 to C2&rdquo;, the range.</li></ul>"""),
        dict(id="t-percent", video="percent", title="Percentages in a spreadsheet",
             simple="Percent means 'out of a hundred'. 15% of 400 is 15 out of every 100, so 60. In a spreadsheet you just type the % sign after the number.",
             notes="""<ul><li><b>Percentage of an amount</b>: if A2 = 400 and B2 = 15, then <code>=A2*B2%</code> gives 60 (15% of 400).</li>
        <li><b>Price after a profit</b>: cost 1200 in A2, profit rate 16 in B2: <code>=A2*B2%+A2</code> gives 1392.</li>
        <li><b>Price after a discount</b>: <code>=A2-A2*B2%</code>.</li>
        <li>Type % with Shift + 5.</li></ul>"""),
    ],
    demos="""      <div class="demo">
        <h3>Practise formatting</h3>
        <p class="note">Select some words in the box, then press a button. This works like the Home tab of a word processor.</p>
        <div class="btns" id="wpBar" style="margin-bottom:8px"></div>
        <div id="wpBox" contenteditable="true" style="min-height:140px;border:1.5px solid #c9d3df;border-radius:8px;padding:12px;background:#fff;font:16px 'Times New Roman',serif">
          <p>Our Rivers</p><p>Padma</p><p>Meghna</p><p>Jamuna</p><p>Select a word and make it bold, bigger or coloured.</p></div>
      </div>
      <div class="demo">
        <h3>Mini spreadsheet: type your own formulas</h3>
        <p class="note">Click a cell and type a number or a formula starting with =, for example <code>=B2*C2</code>, <code>=PRODUCT(B3:D3)</code>, <code>=SUM(E2:E3)</code>, <code>=A6*B6%</code>. Press Enter to calculate.</p>
        <div id="ssWrap" style="overflow-x:auto"></div>
        <div class="out" id="ssOut">Click a cell to see its formula.</div>
      </div>""",
    examples=[
        ("Rumi writes a lab report every week with the same headings. How can she save time?",
         ["Make the report once with all the headings and formatting.", "Save it as a template (Save As &rarr; Word Template).", "Each week, open a new document from the template and fill in only the new results."]),
        ("When should you use Save and when Save As?",
         ["Save stores your changes in the same file; the first time, it asks for a name.", "Save As keeps the original and makes a new copy with a different name, place or file type, for example 'Report-final' or a PDF."]),
        ("List the steps to make a heading bold, 20 points and blue.",
         ["Select the heading.", "Click B (bold) in the Font group.", "Choose 20 in the font-size box.", "Open the font-colour list and choose blue."]),
        ("Should you use bullets or numbering for (i) the steps of making tea, (ii) the fruits in your garden?",
         ["(i) Numbering, because the order matters.", "(ii) Bullets, because the order does not matter."]),
        ("Lentils cost 120 taka per kg in B2 and you buy 5 kg (C2). Write the formula for the cost in D2 in two ways.",
         ["=B2*C2 gives 600.", "=PRODUCT(B2:C2) also gives 600."]),
        ("A box is 30 cm long (A2), 20 cm wide (B2) and 10 cm high (C2). Find its volume with one function.",
         ["=PRODUCT(A2:C2)", "30 &times; 20 &times; 10 = 6000 cubic cm."]),
        ("A shop earned 45000 taka (A2) in 30 days (B2). What formula gives the daily income?",
         ["=A2/B2", "45000 &divide; 30 = 1500 taka per day."]),
        ("Mr. Chowdhury's basic salary is 16500 taka. He gets a house allowance of 55% and a medical allowance of 700 taka, and pays 90 taka to a welfare fund. Find his net salary with a spreadsheet.",
         ["Put basic 16500 in A2, rate 55 in B2, medical 700 in C2, fund 90 in D2.", "House allowance: =A2*B2% gives 9075.", "Net salary: =A2+A2*B2%+C2-D2.",
          "16500 + 9075 + 700 &minus; 90 = <b>26185 taka</b>."]),
        ("An item cost 1500 taka. It is sold at 20% profit. Find the selling price.",
         ["Cost 1500 in A2, profit rate 20 in B2.", "=A2*B2%+A2", "300 + 1500 = 1800 taka."]),
    ],
    mcq=[
        ("Why is a document saved as a template?", ["To make it colourful", "For repeated use", "To rearrange it", "To copy it easily"], "b", "A template is a ready model used again and again."),
        ("Which option is used to save a document for the first time?", ["New", "Open", "Save", "Close"], "c", "Save asks for a name the first time."),
        ("Which command keeps the original and makes a copy with a new name?", ["Save", "Save As", "Open", "New"], "b", "Save As."),
        ("Which is used when the order of items matters?", ["Bullets", "Numbering", "WordArt", "Margin"], "b", "1, 2, 3 show the order."),
        ("Decorated letters for a poster title come from&hellip;", ["WordArt", "Spell-check", "Margins", "Line spacing"], "a", "Insert &rarr; WordArt."),
        ("Where do you set the margins of a page?", ["Home tab", "Page Layout tab", "Review tab", "View tab"], "b", "Page Layout &rarr; Margins."),
        ("With American English selected, which word will be marked wrong?", ["color", "center", "colour", "program"], "c", "Colour is the British spelling."),
        ("A cell in the third column and fifth row is named&hellip;", ["5C", "C5", "E3", "3E"], "b", "Column letter first, then row number."),
        ("Every spreadsheet formula begins with&hellip;", ["+", "#", "=", "%"], "c", "The equals sign."),
        ("Which formula multiplies the values in B2 and C2?", ["=B2+C2", "=B2*C2", "=B2/C2", "=B2xC2"], "b", "The star * means multiply."),
        ("=PRODUCT(A2:C2) multiplies&hellip;", ["only A2 and C2", "A2, B2 and C2", "A2 by 2", "nothing"], "b", "The colon means the whole range."),
        ("A2 = 400, B2 = 15. What does =A2*B2% give?", ["6000", "60", "415", "26.7"], "b", "15% of 400 = 60."),
        ("Cost price in A2, profit percent in B2. Selling price formula?", ["=A2*B2", "=A2*B2%+A2", "=A2/B2%", "=A2-B2"], "b", "Profit plus cost."),
        ("Spreadsheets help with&hellip; (i) using formulas (ii) analysing data (iii) making charts", ["i and ii", "i and iii", "ii and iii", "i, ii and iii"], "d", "All three."),
        ("Soumitra writes nature articles with pictures as a hobby. Which software does he need?", ["Word processor", "Spreadsheet", "Database", "Browser"], "a", "For writing and adding pictures."),
    ],
    short=[
        ("What is a word processor? Mention one advantage.", "Software for writing, editing and formatting documents, such as Microsoft Word. Advantage: mistakes can be corrected without rewriting the whole page."),
        ("What is a font? How is a font selected?", "A font is a style of letters, such as Arial or SutonnyMJ. Select the text, then choose the font from the font box in the Home tab."),
        ("Describe how to add a picture to a document.", "Click where the picture should go, open the Insert tab, click Picture, choose the image file, and click Insert."),
        ("What is a spreadsheet? Mention one use.", "Software that stores and calculates data in rows and columns of cells, such as Microsoft Excel. Use: preparing exam results or a family budget."),
        ("What is a cell address?", "The name of a cell: its column letter followed by its row number, for example D4."),
    ],
    creative=[
        ("Soumitra writes for a newspaper about nature as a hobby, sometimes with pictures of rivers and flowers. At work he is an accounts officer who prepares employees' salaries every month.<br>(a) What is a template? (b) Why is a spell-checker useful to Soumitra? (c) Explain how he can add a photo of a river to his article. (d) Which software helps him more at work, and why?",
         ["(a) A saved document model used again and again, such as a ready report format.", "(b) It finds and suggests corrections for spelling mistakes, so his article is correct before it goes to the newspaper; but he must still check names of places himself.",
          "(c) Place the cursor where the photo should go, choose Insert &rarr; Picture, select the photo and click Insert; then resize it and set text wrapping.",
          "(d) A spreadsheet: he can keep all salaries in a table, use formulas for allowances and deductions, and when one amount changes every total updates automatically, with less chance of mistakes than a calculator."]),
        ("Tania keeps her family's monthly shopping in a spreadsheet. Row 2: Rice, price 70, quantity 25. Row 3: Oil, price 180, quantity 5. Row 4: Sugar, price 130, quantity 3.<br>(a) What is a cell? (b) Why does every formula start with =? (c) Write the formulas for each item's cost and the total. (d) Prices rise by 10%. Show how Tania can find the new total quickly, and explain the benefit over a calculator.",
         ["(a) A single box where a column and a row meet, named like B2.", "(b) The = tells the spreadsheet that what follows is a calculation, not ordinary text.",
          "(c) D2 =B2*C2 (1750), D3 =B3*C3 (900), D4 =B4*C4 (390); total D5 =SUM(D2:D4) gives 3040.",
          "(d) Put 10 in E1 and in E5 write =D5*E1%+D5, giving 3344. Or change each price and all totals update by themselves. Unlike a calculator, nothing must be typed twice, the working is saved, and a change anywhere updates everything."]),
    ],
    faq=[
        ("My Bangla text looks like strange symbols. Why?", "The font does not support Bangla, or the text was typed with a different keyboard system. Select the text and choose a Bangla font such as Nikosh or SutonnyMJ (for Bijoy typing)."),
        ("I clicked Save but cannot find my file.", "Use Save As to see the folder it is saving to, and choose a place you remember, such as Documents. The recent files list under File also shows it."),
        ("What is the difference between Ctrl + Z and Ctrl + Y?", "Ctrl + Z undoes the last action; Ctrl + Y redoes what you undid."),
        ("Why does my formula show as text instead of the answer?", "It probably does not start with =, or there is a space before the =. Make sure the first character is =."),
        ("Why does a cell show ####?", "The answer is too wide for the column. Drag the column border to make it wider."),
        ("What does #DIV/0! mean?", "The formula is dividing by zero or by an empty cell. Check the cell you are dividing by."),
        ("Is B2*C2 the same as C2*B2?", "Yes. Multiplication gives the same answer in either order. Division does not: A2/B2 and B2/A2 are different."),
        ("Do I need Microsoft Office?", "No. Free programs such as LibreOffice, and Google Docs and Sheets in a browser, do the same things with almost the same buttons."),
    ],
)
