CH = dict(
    slug="ssc-5", level="SSC", num=5, repo="ssc/ch5", pages="69&ndash;114",
    title="Multimedia and Graphics",
    tagline="What multimedia is and where it is used, how to build a slide presentation with pictures, transitions, animation, sound and video, and how to edit photos in Photoshop and draw designs in Illustrator.",
    extra_js=["demos.js"],
    topics=[
        dict(id="t-mm", video="mm", title="What is multimedia?",
             simple="Multimedia is telling something with many kinds of media at once: words, pictures, sound, moving pictures. A video lesson with speech and animation is multimedia; a page of plain text is not.",
             notes="""<ul><li>People have always expressed themselves with different media: writing, sound, pictures. <b>Multimedia</b> combines several of them, such as text, graphics, sound, video and animation.</li>
        <li>Paper, radio, TV and cinema each used one or two media. A computer can join them all, and also let the user take part: that is <b>interactive multimedia</b>.</li>
        <li>Multimedia is shown on devices: computers, phones, tablets, projectors.</li></ul>"""),
        dict(id="t-media", video="media", title="The media of multimedia",
             simple="Think of six ingredients in a recipe: text, pictures, sound, video, animation and interaction. Multimedia mixes them to make a dish that is easier to enjoy and understand.",
             notes="""<table class="tt"><tr><th>Medium</th><th>In short</th></tr>
      <tr><td>Text</td><td>Written words; once typed on typewriters, now on computers.</td></tr>
      <tr><td>Graphics</td><td>Pictures, drawings, designs; used in printing, packaging and design.</td></tr>
      <tr><td>Video</td><td>Moving pictures; used in TV, films and multimedia software.</td></tr>
      <tr><td>Animation</td><td>Drawn pictures made to move, in 2D or 3D; usually combined with sound and text.</td></tr>
      <tr><td>Sound (audio)</td><td>Speech, music and effects; recorded and edited on computers.</td></tr>
      <tr><td>Interactivity</td><td>The user controls what happens: clicking, choosing, answering. Made with authoring software.</td></tr></table>"""),
        dict(id="t-use", video="use", title="Where multimedia is used",
             simple="Wherever we want people to understand quickly or enjoy something, from a classroom lesson to a TV advert to a game, multimedia is at work.",
             notes="""<ul><li><b>Education</b>: lessons with pictures, sound and animation are easier to understand. Bangladesh has its own multimedia learning software.</li>
        <li><b>Digital publication</b>: books, magazines and newspapers published with video and sound.</li>
        <li><b>Entertainment</b>: films, drama and music with special effects.</li>
        <li><b>Advertisement</b>: real and imaginary scenes make adverts attractive.</li>
        <li><b>Games</b>: realistic computer and video games.</li>
        <li><b>Animation</b>: cartoons and animated adverts.</li>
        <li>People who make multimedia content are <b>multimedia developers</b>; those who add interactivity are <b>multimedia programmers</b>. Software such as Photoshop, Premiere, 3D Studio Max and Maya is used.</li></ul>"""),
        dict(id="t-ppt", video="ppt", title="Presentation software",
             simple="A presentation is a set of large picture cards (slides) that you show one by one while you speak, so the audience sees what you are saying.",
             notes="""<ul><li><b>Presentation software</b> makes slides to present information attractively in meetings, seminars, classes and workshops. Examples: Microsoft PowerPoint, Google Slides, LibreOffice Impress.</li>
        <li>Each page is a <b>slide</b>. A printed copy of the slides for the audience is a <b>handout</b>. A slide's arrangement of title and content boxes is its <b>layout</b>.</li>
        <li>Slides can hold text, pictures, charts, sound and video.</li></ul>"""),
        dict(id="t-slides", video="slides", title="Making and showing slides",
             simple="Making slides is like filling a scrapbook: a title page first, then one page for each idea, then you flip through them in front of the class.",
             notes="""<ol><li>Open PowerPoint. The first slide has two boxes: &lsquo;Click to add title&rsquo; and &lsquo;Click to add subtitle&rsquo;. Click and type.</li>
        <li>Add more text with Home (or Insert) &rarr; Text Box. Choose font, size and colour as in a word processor. For Bangla, switch the keyboard to Bangla and choose a Bangla font.</li>
        <li><b>New slide</b>: Home &rarr; New Slide, or Ctrl + M. Small copies of all slides appear on the left as thumbnails.</li>
        <li><b>Save</b>: File &rarr; Save, give a name such as &lsquo;My Country&rsquo;.</li>
        <li><b>Show</b>: press <b>F5</b> to start from the first slide, <b>Shift + F5</b> from the current slide. Use the arrow keys to move; <b>Esc</b> ends the show.</li></ol>"""),
        dict(id="t-effects", video="effects", title="Backgrounds, pictures, transitions, animation, sound and video",
             simple="A transition is how one slide changes into the next, like turning a page or a curtain opening. An animation is how one thing on a slide arrives, like a word flying in.",
             notes="""<ul><li><b>Background</b>: Design &rarr; Background Styles &rarr; Format Background: a solid colour, gradient, texture or picture.</li>
        <li><b>Picture</b>: Insert &rarr; Picture; drag the corner handles to resize.</li>
        <li><b>Transition</b>: the effect between slides. Animations (or Transitions) tab &rarr; choose an effect; &lsquo;Apply to All&rsquo; uses it for every slide. A transition sound can be added too.</li>
        <li><b>Custom animation</b>: select a text box or picture &rarr; Animations &rarr; Custom Animation &rarr; Add Effect (Entrance: Blinds, Fly In, Diamond&hellip;). Each object can have its own effect.</li>
        <li><b>Video</b>: Insert &rarr; Movie (Video) &rarr; choose a file; decide whether it plays automatically or when clicked.</li>
        <li>Use effects to help the message. Too many effects distract the audience.</li></ul>"""),
        dict(id="t-graphics", video="graphics", title="Graphics and Photoshop basics",
             simple="A digital photo is a mosaic of tiny coloured squares called pixels. Photoshop is the tool for changing those squares: brighter, darker, cut, joined.",
             notes="""<ul><li>Photos, drawings and designs are brought into the computer by scanning or a digital camera, edited, and then used in invitations, posters, banners and adverts.</li>
        <li><b>Adobe Photoshop</b> is the most popular photo-editing program. File &rarr; New: give a name, width and height (inches, cm, pixels), resolution and colour mode.</li>
        <li><b>Pixel</b>: the smallest square of a picture. <b>Resolution</b>: pixels per inch. At 100 pixels per inch, one square inch holds 100 &times; 100 = 10,000 pixels. When a low-resolution picture is enlarged, the squares show: it looks <b>pixelated</b>.</li>
        <li><b>Colour mode</b>: <b>RGB</b> (red, green, blue) for screens; <b>CMYK</b> (cyan, magenta, yellow, black) for printing.</li>
        <li>The <b>toolbox</b> is on the left, the canvas in the middle and the <b>palettes</b> (colour, layers, history) on the right.</li></ul>"""),
        dict(id="t-select", video="select", title="Selecting, moving, filling and stroking",
             simple="Selecting is drawing a fence around part of the picture: whatever is inside the fence is what you change, move or colour.",
             notes="""<ul><li><b>Marquee tools</b>: rectangular and elliptical selections. Hold <b>Shift</b> for a perfect square or circle; <b>Alt</b> draws from the centre.</li>
        <li><b>Lasso tools</b>: free-hand and polygonal (straight-sided) selections for odd shapes.</li>
        <li><b>Move tool</b>: drags the selection. Ctrl + Alt while dragging makes a copy. Select &rarr; Deselect (Ctrl + D) removes the selection.</li>
        <li><b>Fill</b>: Alt + Backspace fills with the foreground colour; Ctrl + Backspace with the background colour. Edit &rarr; Fill also lets you set <b>opacity</b> (50% = half see-through).</li>
        <li><b>Stroke</b>: Edit &rarr; Stroke draws a border of chosen width (1&ndash;16 px) inside, centre or outside the selection.</li>
        <li><b>Feather</b> (0&ndash;250 px) softens the edge of a selection so it fades smoothly.</li></ul>"""),
        dict(id="t-layers", video="layers", title="Layers",
             simple="Layers are like sheets of clear plastic stacked on a photo. You can draw on one sheet without touching the others, hide a sheet, or make it half see-through.",
             notes="""<ul><li>A <b>layer</b> is a transparent sheet in the picture. Objects on different layers can be edited separately.</li>
        <li>The bottom layer of a new file is <b>Background</b>, which is locked; double-click it to turn it into &lsquo;Layer 0&rsquo; so it can be edited.</li>
        <li><b>New layer</b>: click the &lsquo;Create a new layer&rsquo; icon below the Layers palette. Drag layers up or down to change which is in front.</li>
        <li>The <b>eye</b> icon hides or shows a layer. The <b>thumbnail</b> shows a small picture of the layer. <b>Opacity</b> sets how see-through it is.</li>
        <li>The Type tool makes a <b>text layer</b> automatically.</li>
        <li><b>Merge Down</b>, <b>Merge Visible</b> and <b>Flatten Image</b> join layers into one, making the file smaller for printing.</li>
        <li>The layer you are working on is the <b>target layer</b>.</li></ul>"""),
        dict(id="t-edit", video="edit", title="Editing photos: crop, erase, gradient, brightness",
             simple="Photo editing is tidying a picture: trimming the edges, rubbing out a spot, adding a smooth colour blend, and making a dark photo brighter.",
             notes="""<ul><li><b>Crop tool</b>: drag a box around the part to keep and press Enter; the rest is cut off. File &rarr; Automate &rarr; Crop and Straighten Photos fixes tilted scans.</li>
        <li><b>Eraser tool</b>: rubs out colour; on the Background it shows the background colour, on other layers it becomes transparent. Background Eraser removes backgrounds.</li>
        <li><b>Gradient tool</b>: a smooth blend from one colour to another; five kinds: linear, radial, angle, reflected and diamond. Drag across the selection to apply.</li>
        <li><b>Brightness/Contrast</b>: Image &rarr; Adjustments &rarr; Brightness/Contrast; move the sliders and preview.</li>
        <li>Cut, copy and paste: a pasted object arrives on a new layer.</li></ul>"""),
        dict(id="t-ai", video="ai", title="Drawing with Illustrator",
             simple="Photoshop paints with pixels; Illustrator draws with lines and curves that stay sharp at any size, so a logo looks perfect on a visiting card and on a billboard.",
             notes="""<ul><li><b>Adobe Illustrator</b> is for drawing: logos, designs, book covers, invitation cards, posters and billboards. Its pictures are <b>vector</b> graphics made of paths, so they never become pixelated when enlarged. Photoshop's pictures are <b>raster</b> (pixel) graphics.</li>
        <li>New file: name, size, orientation (portrait or landscape) and colour mode (RGB for screen, CMYK for print).</li>
        <li><b>Shapes</b>: Rectangle, Ellipse, Polygon, Star tools; hold Shift for a perfect square or circle.</li>
        <li><b>Fill and stroke</b>: the inside colour and the border colour; Stroke palette sets border thickness.</li>
        <li><b>Selection tool</b> (black arrow) selects whole objects; <b>Direct Selection</b> (white arrow) selects one anchor point.</li>
        <li><b>Pen tool</b>: click to make straight lines between <b>anchor points</b>; drag to make curves. Add or delete anchor points to change a path. A closed path (circle) has no ends; an open path does.</li>
        <li><b>Type tool</b>: point text, area text (inside a shape) and text on a path (for example around a circle in a monogram). <b>Create Outlines</b> turns letters into shapes you can reshape.</li>
        <li>Group, lock, layers, zoom and the hand tool help when there are many objects.</li></ul>
      <div class="tip"><b>Group work:</b> edit any photo in Photoshop; draw a monogram for your school in Illustrator.</div>"""),
    ],
    demos="""      <div class="demo">
        <h3>Pixels and resolution</h3>
        <p class="note">Move the slider to change how many pixels make up the picture. Fewer pixels: blocky (pixelated). More pixels: smooth.</p>
        <input type="range" id="pxR" min="4" max="128" value="12" style="width:100%;max-width:420px">
        <div class="out" id="pxOut"></div>
        <canvas id="pxC" width="320" height="320" style="border:1px solid #d7e0ea;border-radius:8px;image-rendering:pixelated;max-width:100%"></canvas>
      </div>
      <div class="demo">
        <h3>Layers playground</h3>
        <p class="note">Three layers are stacked: sky at the bottom, a sun, and text at the top. Hide a layer, change its opacity, or move it up and down.</p>
        <div style="display:flex;gap:18px;flex-wrap:wrap;align-items:flex-start">
          <svg id="lyS" viewBox="0 0 320 220" style="width:320px;max-width:100%;border:1px solid #d7e0ea;border-radius:8px;background:repeating-conic-gradient(#eee 0 25%,#fff 0 50%) 0 0/20px 20px"></svg>
          <div id="lyP" style="min-width:260px"></div>
        </div>
      </div>""",
    examples=[
        ("Is a printed newspaper multimedia? Is a news website with video and a quiz multimedia? Explain.",
         ["The printed newspaper uses text and pictures only and cannot move or respond, so it is not usually called multimedia.",
          "The news website combines text, pictures, video and sound, and the reader can click and answer the quiz, so it is interactive multimedia."]),
        ("Rakib must present his company to foreign visitors. Which software should he use, and what can it do for him?",
         ["Presentation software such as Microsoft PowerPoint.", "He can make slides with text, pictures and charts, add animation, sound and a company video, and show them on a projector one by one while he speaks."]),
        ("Write the steps to make a two-slide presentation called &lsquo;My Country&rsquo; and show it.",
         ["Open PowerPoint; type the title and subtitle on the first slide.", "Press Ctrl + M for a new slide; add a title and a text box with three facts.",
          "File &rarr; Save, name it My Country.", "Press F5 to show; use the right arrow to go forward and Esc to finish."]),
        ("What is the difference between a transition and an animation in PowerPoint?",
         ["A transition is the effect when one slide changes to the next (for example Fade or Push).", "An animation is the effect on one object inside a slide (for example a title flying in)."]),
        ("A picture is 3 inches by 2 inches at 100 pixels per inch. How many pixels does it have?",
         ["Width: 3 &times; 100 = 300 pixels; height: 2 &times; 100 = 200 pixels.", "Total: 300 &times; 200 = <b>60,000 pixels</b>."]),
        ("Mina wants to print a poster and also show it on the school website. Which colour mode for each?",
         ["Printing: CMYK, because printers mix cyan, magenta, yellow and black ink.", "Website: RGB, because screens make colours from red, green and blue light."]),
        ("How do you draw a perfect red circle with a blue border in Photoshop?",
         ["Choose the Elliptical Marquee tool; hold Shift and drag to make a circle selection.", "Set the foreground colour to red; press Alt + Backspace to fill.",
          "Edit &rarr; Stroke; choose a width such as 5 px and blue colour; OK.", "Ctrl + D to deselect."]),
        ("Why should a school logo be drawn in Illustrator rather than Photoshop?",
         ["Illustrator makes vector graphics from paths, which stay sharp at any size.", "The same logo can then be printed small on an ID card and huge on a banner without becoming blocky (pixelated)."]),
    ],
    mcq=[
        ("Multimedia combines&hellip;", ["one medium", "two media only", "several media", "only sound"], "c", "Text, graphics, sound, video, animation and interaction."),
        ("Where is multimedia used?", ["Preparing school results", "Calculating market accounts", "Keeping cricket scores", "Creating animated films"], "d", "Animation is a multimedia medium."),
        ("Which is a multimedia (presentation) software?", ["Microsoft Word", "Microsoft PowerPoint", "Microsoft Excel", "Microsoft Access"], "b", "PowerPoint combines text, pictures, sound and video."),
        ("A printed copy of slides given to the audience is called a&hellip;", ["layout", "handout", "thumbnail", "template"], "b", "Handouts help the audience follow."),
        ("Which key starts a slide show from the first slide?", ["F1", "F5", "Esc", "Ctrl + M"], "b", "Shift + F5 starts from the current slide."),
        ("The effect when one slide changes to the next is a&hellip;", ["transition", "stroke", "layer", "feather"], "a", "Animation is for objects within a slide."),
        ("The smallest square of a digital picture is a&hellip;", ["pixel", "layer", "slide", "vector"], "a", "Picture element."),
        ("Which colour mode is used for printing?", ["RGB", "CMYK", "Grayscale only", "Bitmap only"], "b", "Cyan, magenta, yellow and black inks."),
        ("To draw a perfect circle with the Elliptical Marquee, hold&hellip;", ["Ctrl", "Shift", "Tab", "Esc"], "b", "Shift keeps width and height equal."),
        ("Which softens the edge of a selection?", ["Feather", "Stroke", "Crop", "Lasso"], "a", "Feather blends the edge."),
        ("Which icon hides a layer in Photoshop?", ["Lock", "Eye", "Thumbnail", "Brush"], "b", "Click the eye to hide or show."),
        ("Which command joins all layers into one?", ["Flatten Image", "New Layer", "Deselect", "Feather"], "a", "Flatten Image merges everything."),
        ("Which tool cuts away the unwanted edges of a photo?", ["Eraser", "Crop", "Gradient", "Move"], "b", "Crop keeps only the selected area."),
        ("Illustrator graphics stay sharp when enlarged because they are&hellip;", ["raster", "vector", "pixelated", "scanned"], "b", "Made of paths, not pixels."),
        ("In Illustrator, the points that shape a path are called&hellip;", ["anchor points", "pixels", "layers", "handouts"], "a", "Add or delete them to change the path."),
    ],
    short=[
        ("What is multimedia? Mention one use in education.", "Combining several media (text, graphics, sound, video, animation, interaction). In education, an animated video of the water cycle helps students understand quickly."),
        ("What is animation? Where is it popular?", "Pictures made to look as if they move, in 2D or 3D. It is popular in cartoons, films, games and advertisements."),
        ("What is the purpose of PowerPoint?", "To make and show slides that present information clearly and attractively in classes, meetings and seminars."),
        ("How do you insert a picture into a slide?", "Open the slide, choose Insert &rarr; Picture, select the image file and click Insert; then drag its corners to resize."),
        ("What is Illustrator? Mention one use.", "Adobe's drawing program for vector graphics. Use: designing a logo, book cover or poster."),
        ("What is a layer in Photoshop?", "A transparent sheet in a picture; objects on different layers can be edited, hidden or moved separately."),
    ],
    creative=[
        ("Rakib, head of a company, sits with his laptop to prepare for a team of foreign visitors. He wants to show the company's history with photos, a short video of the factory and a chart of sales.<br>(a) What is multimedia? (b) Why is PowerPoint called multimedia software? (c) Explain how Rakib can add the factory video and a transition. (d) &ldquo;Using too many effects can spoil a presentation.&rdquo; Evaluate.",
         ["(a) Using several media together, such as text, graphics, sound, video and animation.", "(b) Because it can combine text, pictures, charts, sound, video and animation in one presentation, and the presenter controls it interactively.",
          "(c) Insert &rarr; Movie (Video) &rarr; choose the file &rarr; set it to play automatically or on click; resize it on the slide. For a transition, open the Animations (Transitions) tab, choose an effect such as Fade, and click Apply to All if wanted.",
          "(d) Agree: effects can draw attention and make slides lively, but too many flying words, sounds and colours distract the visitors from the message and look unprofessional. A few simple, consistent effects are best."]),
        ("For the school magazine, Nila scans an old tilted photo of the school building. It is dark and has a stain in one corner. She also needs the school name in decorative letters and a new logo.<br>(a) What is a pixel? (b) Why does a small photo look blocky when enlarged? (c) Describe how Nila can fix the photo in Photoshop. (d) Should she make the logo in Photoshop or Illustrator? Give reasons.",
         ["(a) The smallest coloured square that makes up a digital picture.", "(b) It has few pixels; enlarging makes each pixel bigger, so the squares become visible (pixelation).",
          "(c) Use Crop (or Crop and Straighten) to straighten the tilted scan and cut uneven edges; remove the stain with the Eraser or by painting over it; brighten with Image &rarr; Adjustments &rarr; Brightness/Contrast; save the file.",
          "(d) Illustrator, because a logo must be sharp at every size, on a badge or a banner. Illustrator's vector paths can be enlarged without losing quality, and its Type and Pen tools make shaped lettering easy."]),
    ],
    faq=[
        ("Do I need Adobe software to practise?", "No. Free programs such as GIMP or Photopea (photos), Inkscape (vector drawing), and LibreOffice Impress or Google Slides (presentations) do the same jobs with similar tools."),
        ("What is the difference between a slide's design and its layout?", "Design is the look: colours, background and fonts. Layout is the arrangement of boxes on the slide: title only, title and content, two columns, and so on."),
        ("My Bangla text looks broken in PowerPoint. What should I do?", "Use a Unicode Bangla font such as Nikosh or Kalpurush, and type with a Unicode keyboard (for example Avro). Old ANSI fonts such as SutonnyMJ need the Bijoy keyboard."),
        ("Why can't I move the Background layer?", "It is locked. Double-click it in the Layers palette and click OK to turn it into Layer 0."),
        ("What is the difference between opacity and fill?", "Fill colours the inside of a selection. Opacity is how see-through something is: 100% solid, 0% invisible."),
        ("Why does my enlarged photo look blurry or blocky?", "It does not have enough pixels for that size. Start with a higher-resolution picture; you cannot really add detail that was never captured."),
        ("Is a 3D cartoon multimedia?", "Yes: it combines animation, sound, music and often text, which is multimedia."),
    ],
)
