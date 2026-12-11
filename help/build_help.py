# Builds bug-clinic.qmd: every problem we've met so far, with its fix.
# ✏️ To add a problem: add a dict to BUGS below, then
#    python3 build_help.py && quarto render bug-clinic.qmd
import pathlib, html
HERE = pathlib.Path(__file__).parent

GROUPS = [
    ('setup', '🛠️ Installing & setting up'),
    ('loop',  '🔁 My changes don’t show'),
    ('qml',   '🎛️ The window (QML)'),
    ('r',     '🧠 The R code'),
]

# where: 'Windows', 'Mac' or 'All'.  Text is HTML.
BUGS = [
 # ── setup ────────────────────────────────────────────────────────────
 dict(g='setup', where='All', title='“Error evaluating jaspBase…” (maybe with a pop-up about <em>rlang.dll</em>)',
  why='JASP runs its own R, version <b>4.5.2</b>. If your R is <b>4.6</b>, renv installs packages built for R 4.6, and JASP can’t load them. Every Windows laptop had this, and some Macs too.',
  fix='''<p>Type <code>R.version.string</code> in the RStudio Console. It must say <b>4.5.2</b>. If it says 4.6:</p><ol>
<li>Install R 4.5.2 (you can keep R 4.6):<ul>
<li><b>Windows:</b> <a href="https://cran.r-project.org/bin/windows/base/old/4.5.2/" target="_blank">R-4.5.2 for Windows (CRAN)</a></li>
<li><b>Mac with Apple silicon</b> (M1, M2, …): <a href="https://cran.r-project.org/bin/macosx/big-sur-arm64/base/R-4.5.2-arm64.pkg">R-4.5.2-arm64.pkg</a></li>
<li><b>Older Intel Mac:</b> <a href="https://cran.r-project.org/bin/macosx/big-sur-x86_64/base/R-4.5.2-x86_64.pkg">R-4.5.2-x86_64.pkg</a></li></ul></li>
<li>Make RStudio use it, then restart RStudio. <b>Windows:</b> Tools → Global Options → General → R version: pick 4.5.2. <b>Mac:</b> nothing to pick: the R you installed last becomes your default.</li>
<li>Open <code>jaspDataWrangling.Rproj</code>, check that <code>R.version.string</code> says 4.5.2, and run <code>renv::install(".")</code>. The first time takes a while.</li>
<li>Run <code>.libPaths()</code> and copy the <b>new</b> first path: it now says <code>R-4.5</code>. Paste it into JASP → Preferences → Advanced → <b>Project library</b>, and click <b>Install Developer Module</b>.</li></ol>'''),
 dict(g='setup', where='All', title='<code>renv::install(".")</code> fails while downloading <code>jaspBase</code> or <code>jaspGraphs</code> (“rate limit”, “HTTP error 403”)',
  why='These two packages come from GitHub. Without your own token, GitHub allows only 60 downloads per hour, shared by everyone on the same Wi-Fi.',
  fix='''<p>Check that R can see your token: <code>Sys.getenv("GITHUB_PAT")</code> should print something starting with <code>ghp_</code>.</p><ul>
<li>It prints <code>""</code>? Your token isn’t in <code>~/.Renviron</code> yet: follow <a href="../session-01/session-01.html#install">Session 1</a> to make one and save it there.</li>
<li>You just saved it? R only reads <code>.Renviron</code> when it starts: <b>Session → Restart R</b>, then try again.</li></ul>'''),
 dict(g='setup', where='All', title='A red <b>ERROR</b> somewhere during <code>renv::install(".")</code>',
  why='The last error is usually just a consequence: <code>dependency ‘X’ is not available</code> only means X failed earlier. The real cause is the <b>first</b> red error.',
  fix='''<ul><li>Scroll <b>up</b> to the <em>first</em> red ERROR and read that one.</li>
<li>Does it mention a compiler, <code>make</code> or <code>gcc</code>? R can’t build packages yet. <b>Windows:</b> install <a href="https://cran.r-project.org/bin/windows/Rtools/" target="_blank">Rtools45</a>. <b>Mac:</b> open Terminal and run <code>xcode-select --install</code>.</li>
<li>Something else? Screenshot that first error and send it to Leo.</li></ul>'''),
 dict(g='setup', where='All', title='The Console doesn’t say <em>Project ‘…/jaspDataWrangling’ loaded</em>',
  why='RStudio opened the files, but not as a project, so renv isn’t switched on.',
  fix='<p>Use <b>File → Open Project…</b> and pick <code>jaspDataWrangling.Rproj</code>. Or double-click the <code>.Rproj</code> file itself.</p>'),
 dict(g='setup', where='Windows', title='There’s a <code>jaspDataWrangling</code> folder inside a <code>jaspDataWrangling</code> folder',
  why='The zip already contains a <code>jaspDataWrangling</code> folder, and Windows’ <em>Extract All</em> wraps it in one more.',
  fix='<p>Always work in the folder that <b>directly</b> contains <code>jaspDataWrangling.Rproj</code>. Open that <code>.Rproj</code>, and nothing else.</p>'),
 dict(g='setup', where='All', title='I clicked <b>Install Developer Module</b>, but there’s no <b>Data Wrangling</b> button on the ribbon',
  why='JASP is looking in the wrong place, or for the wrong name.',
  fix='''<p>In JASP: Menu (☰) → Preferences → Advanced → <b>Development module</b>. Check all three:</p><ul>
<li><b>Enable renv mode</b> is ticked.</li>
<li><b>Project library</b> is the <b>first</b> path from <code>.libPaths()</code>, run with the project open: no <code>[1]</code>, no quotes.</li>
<li><b>Module name</b> is exactly <code>jaspDataWrangling</code>.</li></ul><p>Then click <b>Install Developer Module</b> again.</p>'''),
 # ── edit loop ────────────────────────────────────────────────────────
 dict(g='loop', where='All', title='I changed a file, but JASP still shows the old version',
  why='JASP doesn’t read your files directly: it reads the <em>installed</em> module. A change only arrives after the whole edit loop.',
  fix='''<ol><li><b>Save</b> the file (<code>.qml</code> or <code>.R</code>).</li>
<li>In RStudio: <code>renv::install(".")</code></li>
<li>In JASP: <b>Install Developer Module</b>.</li>
<li><b>Close and reopen</b> the analysis.</li></ol>'''),
 dict(g='loop', where='All', title='I did the whole edit loop, and it <em>still</em> shows the old version',
  why='You may have two copies of the module (say one in Downloads, one on your Desktop), and you’re editing the copy JASP doesn’t use.',
  fix='''<ul><li>Run <code>getwd()</code> in RStudio: is that the folder you’re editing in?</li>
<li>Open files only from RStudio’s <b>Files</b> pane, never from Finder or Explorer.</li>
<li>Delete or rename the other copies, so there’s only one.</li></ul>'''),
 # ── QML ──────────────────────────────────────────────────────────────
 dict(g='qml', where='All', title='The window won’t open, or JASP complains about the QML',
  why='A small typo in the <code>.qml</code> file. QML is strict!',
  fix='''<p>Check the part you changed last:</p><ul>
<li>Every <code>{</code> has its own <code>}</code>.</li>
<li>Text the user reads sits in quotes, inside <code>qsTr("…")</code>.</li>
<li>Building blocks start with a capital: <code>CheckBox</code>, not <code>checkBox</code>.</li>
<li>Two settings on <b>one</b> line need a <code>;</code> between them.</li>
<li>Straight quotes <code>" "</code>, not curly ones <code>“ ”</code> (those sneak in when you copy from a document).</li></ul>'''),
 dict(g='qml', where='All', title='The menu opens the wrong window, or no window at all',
  why='In <code>inst/Description.qml</code>, the <code>qml:</code> line decides which window opens.',
  fix='<p>Check that <code>qml: "missingValues.qml"</code> matches the file name in <code>inst/qml/</code> exactly, capitals included.</p>'),
 dict(g='qml', where='All', title='A control doesn’t turn grey when its parent checkbox is unticked',
  why='It sits <b>next to</b> its parent, not <b>inside</b> it.',
  fix='<p>Move the control inside the parent CheckBox’s <code>{ }</code>, before its closing <code>}</code>.</p>'),
 # ── R ────────────────────────────────────────────────────────────────
 dict(g='r', where='All', title='An error about a function JASP can’t find',
  why='JASP looks for the R function named in <code>func:</code> in <code>Description.qml</code>, spelled <b>exactly</b> the same.',
  fix='''<ul><li>Compare <code>func: "missingValues"</code> with <code>missingValues &lt;- function(…)</code>: capitals included!</li>
<li>A brand-new analysis? Its function must also be listed in the file <code>NAMESPACE</code>, e.g. <code>export(missingValues)</code>.</li></ul>'''),
 dict(g='r', where='All', title='<em>Error in if (…): argument is of length zero</em>',
  why='You ask <code>options$</code> for a name that doesn’t exist, so R gets <code>NULL</code>: nothing. And <code>if</code> can’t decide about nothing.',
  fix='<p>Compare the name after <code>options$</code> with the <code>name:</code> in your QML, letter by letter. Look it up in the <em>What R received</em> table in JASP.</p>'),
 dict(g='r', where='All', title='A box stays empty, or shows nothing after <em>You chose:</em>, without any error',
  why='Same cause as above: the name after <code>options$</code> doesn’t match the QML, so R gets <code>NULL</code> and quietly prints nothing.',
  fix='<p>Compare the name in R with the <code>name:</code> in QML, letter by letter. Change one side? Change the other too.</p>'),
 dict(g='r', where='All', title='<em>object ‘…’ not found</em>',
  why='R looks for something with that name and can’t find it. Two usual suspects:',
  fix='''<ul><li>A label without quotes: <code>jaspResults[[welcome]]</code> should be <code>jaspResults[["welcome"]]</code>.</li>
<li>The wrong order: you use something before the line that makes it. R reads from top to bottom.</li></ul>'''),
 dict(g='r', where='All', title='<em>unexpected input</em>, but every line looks fine',
  why='Curly quotes <code>“ ”</code> or <code>‘ ’</code>, usually from copying code out of a document or a chat.',
  fix='<p>Retype the quotes in RStudio: R only understands straight quotes <code>" "</code>.</p>'),
 dict(g='r', where='All', title='My box never shows up, and there’s no error',
  why='Making a box isn’t enough: it only appears once it’s on the shelf. Or R never gets there.',
  fix='''<ul><li>Did you put it on the shelf? <code>jaspResults[["myLabel"]] &lt;- myBox</code></li>
<li>Is there a <code>return()</code> <b>above</b> it? Everything after <code>return()</code> is skipped. It belongs on the last line.</li>
<li>Is it inside an <code>if</code>? Then it only appears when that checkbox is ticked.</li></ul>'''),
 dict(g='r', where='All', title='I untick the checkbox, but the box stays',
  why='Before every run, JASP only clears boxes that carry a <b>tag</b>. A box without one stays on the shelf.',
  fix='<p>Give it a tag between making it and putting it on the shelf: <code>myBox$dependOn("showPercentage")</code>, with the <code>name</code> of your checkbox.</p>'),
 dict(g='r', where='All', title='Two boxes, but only one shows up (or one too many)',
  why='Labels decide it: the same label swaps the old box out, a different label adds a new box. <code>welcome</code> and <code>Welcome</code> are <b>different</b> labels!',
  fix='<p>One label per box, spelled exactly the same every time you mean that box.</p>'),
 dict(g='r', where='All', title='A percentage says <code>NaN</code>',
  why='<code>0 / 0</code> isn’t a number, so R says <code>NaN</code> (“Not a Number”).',
  fix='<p>Check before you divide: <code>if (total &gt; 0) { … } else { text &lt;- "Nothing to count yet!" }</code></p>'),
]

def card(b, i):
    where = {'All': '', 'Windows': '<span class="bc-os">Windows</span>', 'Mac': '<span class="bc-os">Mac</span>'}[b['where']]
    return (f'<details class="bc-card" id="bug-{i}"><summary><span class="bc-sym">{b["title"]}</span>{where}</summary>'
            f'<div class="bc-body"><p class="bc-why"><b>Why?</b> {b["why"]}</p><div class="bc-fix"><b>Fix</b>{b["fix"]}</div></div></details>')

sections, n = [], 0
for gid, gtitle in GROUPS:
    cards = []
    for b in BUGS:
        if b['g'] == gid:
            n += 1; cards.append(card(b, n))
    sections.append(f'<section class="bc-group" data-group="{gid}"><h3>{gtitle}</h3>' + ''.join(cards) + '</section>')

clinic = ('<div class="bc-search"><span>🔎</span><input type="search" id="bc-q" placeholder="Type a word from your error, e.g. jaspBase, NULL, grey…" aria-label="Search the bug clinic"></div>'
          '<p class="bc-none" id="bc-none" hidden>Nothing found. Try another word from the error, or see <a href="#stuck">Still stuck?</a></p>'
          + ''.join(sections))

doc = f'''---
title: "Bug Clinic"
format:
  html:
    title-block-style: none
    toc: false
    embed-resources: true
    theme: cosmo
    css: [style.css, help.css]
    include-in-header: head.html
    include-before-body: ribbon.html
    grid:
      body-width: 900px
---

```{{=html}}
<!-- ✏️ HOW TO EDIT (for Leo): generated by build_help.py. Add a problem to BUGS there, then
     python3 build_help.py && quarto render bug-clinic.qmd -->
```

## First aid 🩹 {{#first}}

Most problems are one of these three. Check them first:

```{{=html}}
<div class="bc-first">
  <div><span>1</span><strong>Right R?</strong><p><code>R.version.string</code> says <b>4.5.2</b></p></div>
  <div><span>2</span><strong>Right folder?</strong><p><code>getwd()</code> is the folder that <b>directly</b> contains <code>jaspDataWrangling.Rproj</code></p></div>
  <div><span>3</span><strong>Whole edit loop?</strong><p>Save → <code>renv::install(".")</code> → Install Developer Module → reopen</p></div>
</div>
```

## Find your problem 🔎 {{#find}}

Click a problem to see why it happens and how to fix it.

```{{=html}}
{clinic}
```

## Still stuck? 🆘 {{#stuck}}

```{{=html}}
<div class="bc-help"><p>Send Leo (or the group chat) these three things, and we’ll figure it out together:</p><ol>
<li>A screenshot of the <b>first</b> red error (scroll up!)</li>
<li>What you did right before it went wrong</li>
<li>Your computer (Windows or Mac) and what <code>R.version.string</code> says</li></ol>
<p class="bc-new">🐛 Found a new bug and fixed it? Tell Leo: it goes on this page, so the next person doesn’t get stuck.</p></div>
<script>
(function(){{
  var q=document.getElementById('bc-q'), none=document.getElementById('bc-none');
  var cards=[].slice.call(document.querySelectorAll('.bc-card')), groups=[].slice.call(document.querySelectorAll('.bc-group'));
  q.addEventListener('input',function(){{
    var t=q.value.trim().toLowerCase(), any=false;
    cards.forEach(function(c){{ var hit=!t||c.textContent.toLowerCase().indexOf(t)>-1; c.hidden=!hit; if(hit) any=true; if(t&&hit) c.open=true; if(!t) c.open=false; }});
    groups.forEach(function(g){{ g.hidden=!g.querySelector('.bc-card:not([hidden])'); }});
    none.hidden=any;
  }});
  if(location.hash.indexOf('#bug-')===0){{ var c=document.querySelector(location.hash); if(c) c.open=true; }}
}})();
</script>
```
'''
(HERE / 'bug-clinic.qmd').write_text(doc)
print('wrote bug-clinic.qmd with', n, 'problems')
