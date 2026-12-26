<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>PYUTOR! Career & Learn Python</title>
<style>
:root{color-scheme:light;--bg:#f2f8ff;--card:#fff;--ink:#14304a;--line:#c5d8ea;--blue:#2f7fc4;--yellow:#ffd43b;--good:#d9f5df;--bad:#ffe0e0}
@media(prefers-color-scheme:dark){:root{color-scheme:dark;--bg:#10202e;--card:#193044;--ink:#eef6ff;--line:#35536d;--good:#1d4a2e;--bad:#55262c}}
body{margin:0;background:var(--bg);color:var(--ink);font:18px/1.5 "Trebuchet MS",Verdana,sans-serif}
main{max-width:520px;margin:auto;padding:16px;text-align:center}
h1{letter-spacing:4px;margin:8px 0}
img{width:130px}
button,input{font:inherit;color:var(--ink);background:var(--card);border:2px solid var(--line);border-radius:14px;padding:12px 16px}
button{cursor:pointer;border-bottom-width:5px}
button:focus-visible,input:focus-visible{outline:3px solid var(--blue)}
button:disabled{opacity:.45;cursor:default}
.wide{display:block;width:100%;margin:10px 0;box-sizing:border-box}
.go{background:var(--yellow);color:#14304a;border-color:#c99a00;font-weight:bold}
.sel{border-color:var(--blue);box-shadow:0 0 0 2px var(--blue) inset}
.node{width:92px;height:92px;border-radius:50%;margin:8px;font-size:28px;font-weight:bold}
.bar{height:14px;background:var(--line);border-radius:8px;overflow:hidden}
.bar i{display:block;height:100%;background:var(--blue)}
.top{display:flex;justify-content:space-between}
.box{padding:12px;border-radius:14px;margin:10px 0}
pre{background:var(--card);border-radius:12px;padding:12px;text-align:left;overflow-x:auto}
.line{min-height:56px;border-bottom:2px solid var(--line);margin:10px 0}
.line button,.bank button{margin:4px}
.stats{display:flex;justify-content:space-around;font-weight:bold;position:sticky;top:0;background:var(--bg);padding:10px 0;z-index:2}
.chapter{background:var(--blue);color:#fff;border-radius:6px 24px;padding:12px 18px;margin:18px 0;text-align:left;font-weight:bold}
.trail{position:relative;width:300px;height:280px;margin:auto}
.trail svg{position:absolute;inset:0}
.stop{position:absolute;width:140px;margin-left:-70px}
.stop .node{display:block;margin:0 auto;width:80px;height:80px;border-radius:30px}
.stop span{display:inline-block;background:var(--bg);font-size:15px;padding:0 6px;border-radius:8px}
.buddy{display:none}
button{transition:transform .08s,border-bottom-width .08s}
button:not(:disabled):active{transform:translateY(4px);border-bottom-width:2px}
.node:not(:disabled):active{transform:translateY(6px) scale(.95)}
.tutor{display:flex;align-items:center;gap:10px;text-align:left}
.tutor img{width:96px;height:96px;object-fit:contain;flex:0 0 96px}
.tutor div{flex:1;margin:0}
.buddy{display:none}
main{padding-bottom:110px}
.scroll-meter{position:fixed;top:0;left:0;width:100%;height:5px;background:var(--line);z-index:10}.scroll-meter i{display:block;height:100%;width:0;background:var(--yellow)}
.career-hero,.career-section,.theory-card,.theory-section{background:var(--card);border:2px solid var(--line);border-radius:18px;padding:14px;margin:14px 0;box-shadow:0 5px 0 rgba(20,48,74,.06)}
.career-hero{text-align:left}.career-hero h2{margin:6px 0}.career-hero p,.theory-card p,.theory-section p{text-align:left}
.career-section{opacity:.55;transform:translateY(16px);transition:opacity .4s,transform .4s}.career-section.in-view{opacity:1;transform:translateY(0)}
.career-section .chapter{margin:0 0 8px}.chapter-meta{display:flex;justify-content:space-between;font-size:14px;opacity:.8}.jump-btn{width:100%;margin-top:10px}
.theory-card{text-align:left;cursor:pointer;transition:transform .15s,border-color .15s}.theory-card:hover{transform:translateY(-3px);border-color:var(--blue)}.theory-card h3{margin:4px 0}.theory-card p{margin:4px 0;opacity:.8}.theory-section{text-align:left}.theory-section h3{margin-top:0}.theory-section pre{white-space:pre-wrap}
nav{position:fixed;bottom:0;left:0;right:0;display:flex;justify-content:center;gap:8px;padding:8px;background:var(--bg);border-top:2px solid var(--line);z-index:3}
nav[hidden]{display:none}
nav button{flex:1;min-width:0;max-width:170px;padding:8px 5px;font-size:14px}
.row{display:flex;justify-content:space-between;padding:8px 14px;border-bottom:1px solid var(--line)}
.row.you{background:var(--yellow);color:#14304a;border-radius:10px}

/* Career world: layered parallax atmosphere and a raised, winding learning path */
body{background:var(--bg);isolation:isolate;overflow-x:hidden}
body:before,body:after{content:"";position:fixed;inset:-18vh -12vw;pointer-events:none;z-index:-1;will-change:transform}
body:before{background:radial-gradient(ellipse at 18% 20%,rgba(47,127,196,.16),transparent 38%),radial-gradient(ellipse at 82% 68%,rgba(255,212,59,.18),transparent 34%),linear-gradient(135deg,transparent 35%,rgba(47,127,196,.06));transform:translate3d(0,var(--depth-y,0px),0) rotateX(5deg) scale(1.08)}
body:after{background-image:radial-gradient(rgba(47,127,196,.14) 1px,transparent 1.5px);background-size:28px 28px;opacity:.38;transform:translate3d(0,var(--dots-y,0px),0) perspective(700px) rotateX(12deg) scale(1.12)}
.career-hero{position:relative;overflow:hidden;transform:perspective(900px) rotateX(1deg);box-shadow:0 12px 28px rgba(20,48,74,.12)}
.career-section{position:relative;overflow:hidden;box-shadow:0 12px 26px rgba(20,48,74,.10);transform:perspective(900px) rotateX(2deg) translateY(20px);transform-origin:center top}
.career-section.in-view{transform:perspective(900px) rotateX(0deg) translateY(0)}
.trail{height:310px;filter:drop-shadow(0 9px 7px rgba(20,48,74,.16));perspective:700px}
.trail svg{overflow:visible;transform:rotateX(7deg);transform-origin:center}
.trail .tail-base{fill:none;stroke:var(--line);stroke-width:19;stroke-linecap:round}
.trail .tail-progress{fill:none;stroke:var(--yellow);stroke-width:15;stroke-linecap:round;stroke-dasharray:520;transition:stroke-dashoffset .9s cubic-bezier(.2,.8,.2,1);filter:drop-shadow(0 3px 2px rgba(160,115,0,.25))}
.stop .node{box-shadow:0 9px 0 rgba(20,48,74,.13),0 14px 24px rgba(20,48,74,.12);transition:transform .25s,box-shadow .25s}
.stop .node:not(:disabled):hover{transform:translateY(-7px) scale(1.05);box-shadow:0 14px 0 rgba(20,48,74,.10),0 20px 28px rgba(20,48,74,.16)}
.stop span{box-shadow:0 3px 10px rgba(20,48,74,.08)}
.career-extra{background:linear-gradient(135deg,var(--card),rgba(47,127,196,.08));border:1px solid var(--line);border-radius:16px;padding:13px;margin:12px 0;text-align:left;box-shadow:0 8px 18px rgba(20,48,74,.07)}
.setting-row{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:12px 0;border-bottom:1px solid var(--line);text-align:left}
.toggle{min-width:76px}
.shop-card{display:flex;align-items:center;gap:12px;text-align:left;background:var(--card);border:2px solid var(--line);border-radius:18px;padding:13px;margin:12px 0;box-shadow:0 8px 20px rgba(20,48,74,.08)}
.shop-card .shop-art{width:62px;height:62px;flex:0 0 62px;object-fit:contain}
.shop-card .shop-copy{flex:1;min-width:0}.shop-card h3{margin:0 0 4px}.shop-card p{margin:3px 0;font-size:14px;opacity:.82;text-align:left}
.shop-price{font-weight:bold;white-space:nowrap}.shop-balance{display:flex;align-items:center;justify-content:center;gap:8px;background:var(--card);border:2px solid var(--line);border-radius:16px;padding:12px;margin:12px 0}
.shop-card button{font-size:14px;padding:9px 12px;white-space:nowrap}.shop-card button:disabled{opacity:.55}
.quiz-topic{display:flex;align-items:center;justify-content:center;gap:10px;margin:10px auto;padding:8px 12px;background:var(--card);border:1px solid var(--line);border-radius:14px;font-weight:bold}
.quiz-topic img{width:42px;height:42px;object-fit:contain}
.finish-art{display:flex;align-items:center;justify-content:center;gap:12px;margin:18px auto 8px;min-height:105px}
.finish-art img{width:76px;height:76px;object-fit:contain;animation:finish-pop .55s ease both}
.finish-art img:nth-child(2){animation-delay:.12s}.finish-art img:nth-child(3){animation-delay:.24s}
@keyframes finish-pop{0%{transform:scale(.4) rotate(-15deg);opacity:0}75%{transform:scale(1.12) rotate(4deg)}100%{transform:scale(1);opacity:1}}
.finish-card{background:var(--card);border:2px solid var(--line);border-radius:20px;padding:15px;margin:14px 0;box-shadow:0 10px 24px rgba(20,48,74,.09)}
.finish-card p{text-align:center}.finish-result{display:flex;align-items:center;justify-content:center;gap:8px;flex-wrap:wrap;font-weight:bold;margin:10px 0}
.finish-result img{width:28px;height:28px}.profile-banner{border-radius:16px;padding:17px 12px;margin:12px 0;color:#fff;background:linear-gradient(120deg,#17385c,#286da8 55%,#d7a800);box-shadow:0 9px 22px rgba(20,48,74,.2);text-align:center}.profile-banner strong{display:block;font-size:18px;letter-spacing:1px}.profile-banner span{font-size:12px;opacity:.9}
.shop-owned{display:inline-block;font-size:12px;font-weight:bold;padding:3px 8px;border-radius:20px;background:var(--good);margin-top:5px}
@media(max-width:390px){nav{gap:3px;padding:6px 3px}nav button{font-size:12px;padding:7px 2px}.shop-card{gap:8px;padding:9px}.shop-card .shop-art{width:48px;height:48px;flex-basis:48px}.shop-card button{padding:8px;font-size:12px}}
body.dark-mode{color-scheme:dark;--bg:#0c1824;--card:#152a3c;--ink:#eef6ff;--line:#35536d;--good:#1d4a2e;--bad:#55262c;--blue:#398dce}
body.dark-mode .career-hero,body.dark-mode .career-section,body.dark-mode .theory-card,body.dark-mode .theory-section{box-shadow:0 12px 26px rgba(0,0,0,.24)}
@media(prefers-reduced-motion:reduce){*,*:before,*:after{scroll-behavior:auto!important;transition:none!important;animation:none!important}}

</style>
</head>
<body>
<main id="app"></main>
<nav id="nav"></nav>
<script>
// Question types: c = choose, t = type the answer, o = put the pieces in order.
// For "c" the FIRST option is the right one; options are shuffled on screen.
const LESSONS = [
 ["Printing", [
  {k:"c",q:"Which one shows text on the screen?",o:["print()","echo()","show()"],why:"print() displays what is inside the brackets."},
  {k:"o",q:"Build the code that prints Hi",a:["print","(",'"Hi"',")"],why:"Text goes in quotes, inside the brackets."},
  {k:"t",q:"What does this show?",code:"print(2 + 3)",a:"5",why:"Python adds first, then prints."},
  {k:"c",q:"What starts a comment?",o:["#","//","<!--"],why:"Python ignores the rest of the line after #."}]],
 ["Variables", [
  {k:"c",q:"Which is a valid variable name?",o:["my_age","2age","my-age"],why:"No digit at the start and no hyphens."},
  {k:"t",q:"What does this show?",code:"x = 4\nx = x + 1\nprint(x)",a:"5",why:"x + 1 is worked out, then stored in x."},
  {k:"o",q:"Store 10 in score",a:["score","=","10"],why:"The name goes on the left of =."},
  {k:"c",q:"What type is '5'?",o:["str","int","float"],why:"Anything in quotes is a string."}]],
 ["Maths", [
  {k:"t",q:"What does this show?",code:"print(7 // 2)",a:"3",why:"// divides and rounds down."},
  {k:"t",q:"What does this show?",code:"print(7 % 2)",a:"1",why:"% gives the remainder."},
  {k:"c",q:"What is 2 ** 3?",o:["8","6","5"],why:"** means power: 2 x 2 x 2."},
  {k:"c",q:"Which checks if two values are equal?",o:["==","=","=>"],why:"= stores, == compares."}]],
 ["If and else", [
  {k:"c",q:"Which keyword means 'else if'?",o:["elif","elseif","elsif"],why:"Python shortens it to elif."},
  {k:"t",q:"What does this show?",code:"x = 3\nif x > 5:\n    print('A')\nelse:\n    print('B')",a:"B",why:"3 > 5 is False, so else runs."},
  {k:"o",q:"Check if age is at least 13",a:["if","age",">=","13",":"],why:">= means greater than or equal to."},
  {k:"c",q:"What is 5 > 3 and 2 > 4?",o:["False","True","Error"],why:"and needs both sides to be True."}]],
 ["Lists", [
  {k:"c",q:"Which one is a list?",o:["[1, 2]","(1, 2)","{1, 2}"],why:"Lists use square brackets."},
  {k:"t",q:"What does this show?",code:"a = [10, 20, 30]\nprint(a[0])",a:"10",why:"Positions start at 0."},
  {k:"t",q:"What does this show?",code:"print(len('snake'))",a:"5",why:"len() counts the characters."},
  {k:"o",q:"Add 4 to the end of nums",a:["nums",".","append","(","4",")"],why:"append adds to the end of a list."}]],
 ["Loops", [
  {k:"c",q:"What numbers does range(3) give?",o:["0, 1, 2","1, 2, 3","0, 1, 2, 3"],why:"It starts at 0 and stops before 3."},
  {k:"o",q:"Loop 5 times",a:["for","i","in","range(5)",":"],why:"for repeats once for each value."},
  {k:"c",q:"Which keyword stops a loop early?",o:["break","stop","exit"],why:"break leaves the loop at once."},
  {k:"c",q:"Which keyword makes a function?",o:["def","func","function"],why:"def, then the name, brackets and a colon."}]],
 ["Strings", [
  {k:"t",q:"What does this show?",code:'print("Hello"[0])',a:"H",why:"Positions start at 0."},
  {k:"t",q:"What does this show?",code:'print("py" + "thon")',a:"python",why:"+ joins strings."},
  {k:"c",q:"Which makes text CAPITAL?",o:[".upper()",".big()",".caps()"],why:"upper() returns an upper-case copy."}]],
 ["Input", [
  {k:"c",q:"What type does input() give back?",o:["str","int","bool"],why:"input() always gives text."},
  {k:"t",q:"What does this show?",code:'print(int("5") + 2)',a:"7",why:"int() turns text into a whole number."},
  {k:"o",q:"Ask for a name and store it",a:["name","=","input","(",")"],why:"The answer is stored in name."}]],
 ["While loops", [
  {k:"c",q:"When does a while loop run?",o:["While its condition is True","Exactly once","Only when False"],why:"It repeats until the condition is False."},
  {k:"t",q:"What does this show?",code:"x = 0\nwhile x < 3:\n    x += 1\nprint(x)",a:"3",why:"The loop stops when x reaches 3."},
  {k:"c",q:"Which skips to the next round?",o:["continue","skip","pass"],why:"continue jumps to the next repeat."}]],
 ["Dictionaries", [
  {k:"c",q:"Which one is a dictionary?",o:['{"a": 1}','["a", 1]','("a", 1)'],why:"Dictionaries hold key: value pairs."},
  {k:"t",q:"What does this show?",code:'d = {"a": 5}\nprint(d["a"])',a:"5",why:"Use the key to get its value."},
  {k:"c",q:"Which gives all the keys?",o:["d.keys()","d.names()","d.all()"],why:"keys() lists the keys."}]],
 ["Functions", [
  {k:"c",q:"Which sends a value back?",o:["return","give","send"],why:"return hands the result to the caller."},
  {k:"t",q:"What does this show?",code:"def double(n):\n    return n * 2\nprint(double(4))",a:"8",why:"4 goes in as n, and 8 comes back."},
  {k:"o",q:"Start a function called greet",a:["def","greet","(",")",":"],why:"def, name, brackets, colon."}]],
 ["Errors", [
  {k:"c",q:"A missing colon causes a...",o:["SyntaxError","NameError","ValueError"],why:"The code is not written correctly."},
  {k:"c",q:"What does 1 / 0 raise?",o:["ZeroDivisionError","TypeError","KeyError"],why:"You can't divide by zero."},
  {k:"c",q:"Which block handles an error from try?",o:["except","catch","error"],why:"Python uses try and except."}]]
];
// Extended roadmap: data structures, advanced Python, tooling, testing and real-world paths.
LESSONS.push(
 ["Tuples and Sets", [
  {k:"c",q:"Which collection cannot be changed after creation?",o:["tuple","list","set"],why:"Tuples are immutable sequences."},
  {k:"t",q:"What does len({1, 1, 2}) return?",code:"print(len({1, 1, 2}))",a:"2",why:"A set stores unique values only."},
  {k:"o",q:"Create a tuple named point",a:["point","=","(","3",",","4",")"],why:"Tuples commonly use parentheses."}]],
 ["Nested Data and Comprehensions", [
  {k:"t",q:"What is the value of data[1][0]?",code:'data = [["a", "b"], ["c", "d"]]\nprint(data[1][0])',a:"c",why:"The first index selects the inner list; the second selects its first item."},
  {k:"c",q:"Which is a list comprehension?",o:["[n*n for n in nums]","(n*n for n in nums)","{n*n: nums}"],why:"A list comprehension builds a list using an expression and a for clause."},
  {k:"t",q:"What list is created?",code:"print([n * 2 for n in [1, 2, 3]])",a:"[2, 4, 6]",why:"The expression runs once for each item."}]],
 ["Modules and Imports", [
  {k:"c",q:"Which keyword loads a module?",o:["import","include","using"],why:"import makes a module available to your code."},
  {k:"t",q:"What does this print?",code:"import math\nprint(math.sqrt(25))",a:"5.0",why:"math.sqrt() calculates a square root."},
  {k:"o",q:"Import only randint from random",a:["from","random","import","randint"],why:"from module import name selects a specific object."}]],
 ["Working with Files", [
  {k:"c",q:"Which mode opens a file for reading?",o:['"r"','"w"','"a"'],why:"The r mode reads; w writes and replaces; a appends."},
  {k:"c",q:"Why use with open(...) as file?",o:["It closes the file automatically","It encrypts the file","It makes the file faster"],why:"A context manager safely closes the file after the block."},
  {k:"t",q:"Which method reads the whole file as text?",code:"with open('notes.txt') as f:\n    text = f.read()",a:"read()",why:"read() returns the file contents."}]],
 ["Object-Oriented Python", [
  {k:"c",q:"Which keyword defines a class?",o:["class","object","struct"],why:"class begins a class definition."},
  {k:"o",q:"Start a class named Dog",a:["class","Dog",":"],why:"A class header ends with a colon."},
  {k:"c",q:"What does self refer to?",o:["The current instance","The parent class only","A global variable"],why:"self gives an instance method access to that object's attributes."}]],
 ["Inheritance and Polymorphism", [
  {k:"c",q:"What does inheritance allow?",o:["A class to reuse another class's behaviour","A list to sort itself","A file to close itself"],why:"A child class can inherit and extend a parent class."},
  {k:"t",q:"What is printed?",code:"class Animal:\n    def speak(self): return 'sound'\nclass Dog(Animal): pass\nprint(Dog().speak())",a:"sound",why:"Dog inherits speak() from Animal."},
  {k:"c",q:"Polymorphism means...",o:["Different objects can share an interface","Every variable has one type forever","A function cannot be reused"],why:"Different object types can respond to the same operation in their own way."}]],
 ["Iterators and Generators", [
  {k:"c",q:"Which keyword produces a generator value?",o:["yield","return","break"],why:"yield pauses a generator and produces a value."},
  {k:"t",q:"What values are produced?",code:"g = (n*n for n in range(3))\nprint(list(g))",a:"[0, 1, 4]",why:"The generator expression calculates values as it is iterated."},
  {k:"c",q:"What does iter(items) return?",o:["An iterator","A copy of the list","The list length"],why:"iter() obtains an iterator from an iterable."}]],
 ["Decorators and Context Managers", [
  {k:"c",q:"A decorator is commonly used to...",o:["Wrap or extend a function","Create a list","Install Python"],why:"Decorators modify or extend callable behaviour."},
  {k:"c",q:"Which keyword begins a context-managed block?",o:["with","manage","using"],why:"with asks an object to manage setup and cleanup."},
  {k:"t",q:"Which symbol is used above a function to apply a decorator?",code:"@timer\ndef work():\n    pass",a:"@",why:"The @ syntax applies a decorator."}]],
 ["Lambda and Functional Tools", [
  {k:"c",q:"A lambda creates a...",o:["small anonymous function","class","module"],why:"lambda defines a short function expression."},
  {k:"t",q:"What does this produce?",code:"print(list(map(lambda x: x+1, [1, 2])))",a:"[2, 3]",why:"map applies the function to each item."},
  {k:"c",q:"filter() is used to...",o:["keep items matching a condition","sort every item","write a file"],why:"filter selects items for which the function is true."}]],
 ["Regular Expressions", [
  {k:"c",q:"Which module supports regular expressions?",o:["re","regexes","text"],why:"Python's standard re module works with regular expressions."},
  {k:"c",q:"What does the pattern \\d match?",o:["A digit","A letter","A whitespace only"],why:"\\d matches a decimal digit."},
  {k:"t",q:"Which re function searches for a match anywhere in text?",code:"re.search(r'cat', text)",a:"search()",why:"re.search() scans through the string for a match."}]],
 ["JSON and APIs", [
  {k:"c",q:"JSON is commonly used to...",o:["exchange structured data","style web pages","compile Python"],why:"JSON represents structured data for storage and communication."},
  {k:"c",q:"Which standard module handles JSON?",o:["json","api","httpjson"],why:"The json module encodes and decodes JSON."},
  {k:"t",q:"Which function converts JSON text into Python values?",code:"json.loads('{\"score\": 5}')",a:"loads()",why:"loads() parses a JSON string."}]],
 ["Automation and Web Scraping", [
  {k:"c",q:"Automation is useful for...",o:["repeating routine tasks","changing Python syntax","removing all errors"],why:"Scripts can perform repeatable tasks consistently."},
  {k:"c",q:"Which library is often used to parse HTML?",o:["Beautiful Soup","NumPy","pytest"],why:"Beautiful Soup helps extract information from HTML and XML."},
  {k:"c",q:"Before scraping a website, you should...",o:["check its terms and robots guidance","ignore its rules","send unlimited requests"],why:"Responsible scraping respects site rules, privacy and server load."}]],
 ["Testing and Debugging", [
  {k:"c",q:"A unit test checks...",o:["a small piece of code","the entire internet","only screen colours"],why:"Unit tests focus on individual functions or components."},
  {k:"c",q:"Which is a popular third-party testing framework?",o:["pytest","pip","venv"],why:"pytest is widely used for Python testing."},
  {k:"c",q:"A debugger helps you...",o:["inspect execution step by step","publish a package","create a virtual environment"],why:"Debuggers help inspect state and follow program execution."}]],
 ["Packages and Virtual Environments", [
  {k:"c",q:"What does pip commonly do?",o:["Install Python packages","Run unit tests","Format images"],why:"pip installs and manages Python packages."},
  {k:"c",q:"Why create a virtual environment?",o:["Keep project dependencies isolated","Make code run without Python","Share passwords"],why:"Each project can have its own package versions."},
  {k:"t",q:"Which command creates a venv named .venv?",code:"python -m venv .venv",a:"python -m venv .venv",why:"The venv module creates an isolated environment."}]],
 ["Async and Concurrent Python", [
  {k:"c",q:"Which keyword declares a coroutine function?",o:["async","await","yield"],why:"async def declares a coroutine function."},
  {k:"c",q:"What does await do?",o:["Waits for an awaitable result","Starts a new class","Stops Python permanently"],why:"await suspends the coroutine until the awaitable completes."},
  {k:"c",q:"Async code is especially useful for...",o:["many I/O waits","every arithmetic operation","replacing variables"],why:"Async helps coordinate tasks that spend time waiting for I/O."}]],
 ["Python Style and PEP 8", [
  {k:"c",q:"PEP 8 is mainly about...",o:["Python style conventions","database design","machine learning"],why:"PEP 8 recommends readable, consistent Python formatting."},
  {k:"c",q:"Which variable name follows common style?",o:["student_score","StudentScore","student-score"],why:"snake_case is the usual style for variables and functions."},
  {k:"c",q:"Why write readable code?",o:["It is easier to maintain and review","It always runs faster","It removes the need for tests"],why:"Clear style helps people understand and maintain programs."}]],
 ["Python Libraries and Data Science", [
  {k:"c",q:"NumPy is commonly used for...",o:["numerical arrays and computing","web page layouts","GUI buttons"],why:"NumPy provides efficient multidimensional arrays and numerical tools."},
  {k:"c",q:"Pandas is especially useful for...",o:["tabular data analysis","game sound effects","password storage"],why:"Pandas provides Series and DataFrame data structures."},
  {k:"c",q:"Matplotlib is used to...",o:["create plots and charts","install Python","define classes"],why:"Matplotlib creates visualisations from data."}]],
 ["Web Development Frameworks", [
  {k:"c",q:"Django and Flask are used for...",o:["building web applications","training only neural networks","editing audio"],why:"They are Python web frameworks with different design approaches."},
  {k:"c",q:"FastAPI is commonly used to build...",o:["APIs","spreadsheets","desktop wallpapers"],why:"FastAPI is a framework for building APIs."},
  {k:"c",q:"What does an HTTP request usually do?",o:["Ask a server for a resource or action","Compile Python code","Create a tuple"],why:"HTTP defines request and response communication on the web."}]],
 ["Machine Learning Foundations", [
  {k:"c",q:"Machine learning systems learn patterns from...",o:["data","CSS selectors","file names only"],why:"Models use data to learn patterns for predictions or decisions."},
  {k:"c",q:"Which is a common machine learning library?",o:["scikit-learn","Beautiful Soup","Flask"],why:"scikit-learn provides classical machine learning tools."},
  {k:"c",q:"Why keep test data separate?",o:["To evaluate performance on unseen examples","To make the training set larger","To hide errors"],why:"Separate test data helps estimate how well a model generalises."}]]
);
// pictures drawn as SVG, so no extra files are needed
const dark = 'stroke="#14304a" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"';
const eyes = '<circle cx="15" cy="20" r="3"/><circle cx="33" cy="20" r="3"/>';
const smile = `<path d="M14 30Q24 40 34 30" fill="none" ${dark}/>`;
const IMG = {
  egg:`<path d="M24 4C14 4 8 20 8 29a16 15 0 0 0 32 0C40 20 34 4 24 4Z" fill="#fff3d1" ${dark}/><ellipse cx="18" cy="18" rx="4" ry="7" fill="#fff"/>`,
  fire:`<path d="M24 3C28 14 40 18 39 31a15 14 0 0 1-30 0C9 22 17 19 16 12c6 3 7 7 7 10 4-5 4-12 1-19Z" fill="#ff8a1f" ${dark}/><circle cx="24" cy="34" r="7" fill="#ffd43b"/>`,
  book:`<path d="M5 9q11-4 19 3q8-7 19-3v30q-11-3-19 3q-8-6-19-3Z" fill="#6fb6ee" ${dark}/><path d="M24 12v30" ${dark}/>`,
  settings:`<circle cx="24" cy="24" r="8" fill="#ffd43b" ${dark}/><path d="M24 4v7M24 37v7M4 24h7M37 24h7M10 10l5 5M33 33l5 5M38 10l-5 5M15 33l-5 5" fill="none" ${dark}/>`,
  duel:`<path d="M7 7l27 27M41 7L14 34" stroke="#14304a" stroke-width="8" stroke-linecap="round"/><path d="M7 7l27 27M41 7L14 34" stroke="#d5e3ee" stroke-width="3"/><path d="M28 40l12-12M8 28l12 12" stroke="#ffb300" stroke-width="6" stroke-linecap="round"/>`,
  person:`<circle cx="24" cy="15" r="10" fill="#ffd43b" ${dark}/><path d="M7 43a17 16 0 0 1 34 0Z" fill="#3f8fd2" ${dark}/>`,
  heart:`<path d="M24 42C6 30 3 21 6 14c4-9 15-8 18 0 3-8 14-9 18 0 3 7 0 16-18 28Z" fill="#ff5468" ${dark}/>`,
  lock:`<path d="M15 22v-7a9 9 0 0 1 18 0v7" fill="none" ${dark}/><rect x="9" y="21" width="30" height="22" rx="5" fill="#b9c6d3" ${dark}/>`,
  play:`<path d="M14 8l28 16-28 16Z" fill="#14304a" ${dark}/>`,
  glasses:`<g fill="#fff" ${dark}><circle cx="14" cy="20" r="9"/><circle cx="34" cy="20" r="9"/></g><path d="M23 20h2" ${dark}/>${eyes}${smile}`,
  shades:`<path d="M4 14h40l-3 12H28l-3-8h-2l-3 8H7Z" fill="#14304a" ${dark}/>${smile}`,
  happy:`${eyes}<path d="M12 28h24q-12 18-24 0Z" fill="#14304a" ${dark}/>`,
  cap:`<path d="M13 22v12q11 8 22 0V22Z" fill="#14304a"/><path d="M24 8l22 11-22 11L2 19Z" fill="#2b3f55" ${dark}/><path d="M40 22v14" stroke="#ffb300" stroke-width="4"/>`,
  crown:`<path d="M6 38V12l11 10 7-15 7 15 11-10v26Z" fill="#ffd43b" ${dark}/>`,
  beanie:`<path d="M7 36a17 22 0 0 1 34 0Z" fill="#e8435a" ${dark}/><rect x="6" y="33" width="36" height="9" rx="3" fill="#fff" ${dark}/><circle cx="24" cy="12" r="6" fill="#fff" ${dark}/>` ,
  freeze:`<g fill="none" stroke="#45a8df" stroke-width="4" stroke-linecap="round"><path d="M24 5v38M7.5 14.5l33 19M7.5 33.5l33-19M18 10l6 6 6-6M18 38l6-6 6 6M9 22l8 1-2-8M39 26l-8-1 2 8M9 26l8-1-2 8M39 22l-8 1 2-8"/></g>`,
  boost:`<path d="M27 3 10 27h12l-2 18 18-26H26Z" fill="#ffb300" ${dark}/>`,
  trophy:`<path d="M14 6h20v11c0 10-5 15-10 15s-10-5-10-15Z" fill="#ffd43b" ${dark}/><path d="M14 10H6v5c0 7 4 10 11 10M34 10h8v5c0 7-4 10-11 10M24 32v7M15 42h18" fill="none" ${dark}/><path d="m24 11 2.5 5 5.5.8-4 3.8 1 5.4-5-2.6-5 2.6 1-5.4-4-3.8 5.5-.8Z" fill="#fff3b0"/>`,
  star:`<path d="m24 3 6.4 13 14.3 2.1-10.3 10 2.4 14.2L24 35.6 11.2 42.3l2.4-14.2-10.3-10L17.6 16Z" fill="#ffd43b" ${dark}/>`,
  banner:`<path d="M10 5v39" stroke="#14304a" stroke-width="4" stroke-linecap="round"/><path d="M13 7h29l-7 10 7 10H13Z" fill="#ffd43b" ${dark}/><path d="m27 10 2 4 4 .6-3 3 .7 4-3.7-2-3.7 2 .7-4-3-3 4-.6Z" fill="#fff"/>`,
  wink:`<circle cx="15" cy="20" r="3"/><path d="M29 20q6-6 12 0M13 30q11 12 23 0" fill="none" ${dark}/><path d="M7 13q7-8 14-3" fill="none" ${dark}/>` ,
  robot:`<rect x="7" y="9" width="34" height="31" rx="8" fill="#9bd8e8" ${dark}/><circle cx="17" cy="22" r="4" fill="#14304a"/><circle cx="31" cy="22" r="4" fill="#14304a"/><path d="M16 31h16M24 9V4M21 4h6" fill="none" ${dark}/>` ,
  wizard:`<path d="m5 24 19-21 19 21Z" fill="#7256b8" ${dark}/><path d="M8 23h32v8H8Z" fill="#ffd43b" ${dark}/><circle cx="24" cy="13" r="3" fill="#ffd43b"/>`,
  halo:`<ellipse cx="24" cy="10" rx="15" ry="5" fill="none" stroke="#ffd43b" stroke-width="4"/><path d="M9 24q0-13 15-13t15 13v18H9Z" fill="#f3d67a" ${dark}/>`
};
function pic(name, size = 26) {
  const n = document.createElement("img");
  n.src = "data:image/svg+xml," + encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48">${IMG[name]}</svg>`);
  n.alt = name; n.width = n.height = size;
  n.style.cssText = `width:${size}px;height:${size}px;vertical-align:middle;margin:0 3px`;
  return n;
}
const withPic = (node, name, size) => { node.prepend(pic(name, size)); return node; };
const app = document.getElementById("app");
let save = {done:0, xp:0};
try { save = JSON.parse(localStorage.getItem("pyutor")) || save; } catch (e) {}
let lesson, queue, total, solved, hearts, answer, picked, firstTryCorrect = 0, attemptedQuestions = new Set();

// lets the press effect show on phones
document.addEventListener("touchstart", () => {}, {passive:true});
const tutorPic = cls => {
  const n = document.createElement("img");
  n.src = "pyutor_tutors.png"; n.alt = "Pyutor snake tutor"; n.className = cls || "";
  n.onerror = () => {
    n.onerror = null;
    const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 100"><path d="M15 80c4-20 23-28 39-16 13 10 29 9 34-5 5-13-6-23-18-24-13-1-22-9-18-20 3-9 15-12 25-7" fill="none" stroke="#4caf6a" stroke-width="22" stroke-linecap="round"/><path d="M70 8c15-6 31 5 30 20-1 13-13 22-26 17-12-5-15-18-7-28" fill="#70c96d" stroke="#14304a" stroke-width="3"/><ellipse cx="80" cy="24" rx="4" ry="6" fill="#fff"/><ellipse cx="94" cy="23" rx="4" ry="6" fill="#fff"/><circle cx="81" cy="25" r="2.2" fill="#14304a"/><circle cx="95" cy="24" r="2.2" fill="#14304a"/><path d="M78 36q9 8 18 0" fill="none" stroke="#14304a" stroke-width="2.5" stroke-linecap="round"/><path d="M88 40q-2 7-8 8m8-8q5 6 10 5" fill="none" stroke="#e64e66" stroke-width="2.5" stroke-linecap="round"/><path d="M7 88q15-9 28 0" fill="none" stroke="#ffd43b" stroke-width="5" stroke-linecap="round"/></svg>`;
    n.src = "data:image/svg+xml," + encodeURIComponent(svg);
  };
  return n;
};
const tutorSays = node => {
  const row = document.createElement("div");
  row.className = "tutor"; row.append(tutorPic(), node);
  return row;
};
const el = (tag, text, cls, onclick) => {
  const n = document.createElement(tag);
  if (text !== undefined) n.textContent = text;
  if (cls) n.className = cls;
  if (onclick) n.onclick = onclick;
  return n;
};
const shuffle = a => a.map(v => [Math.random(), v]).sort((x, y) => x[0] - y[0]).map(v => v[1]);

const CHAPTERS = [
 "Chapter 1: Python foundations","Chapter 2: Decisions and logic","Chapter 3: Collections and loops",
 "Chapter 4: Text and input","Chapter 5: Reusable code","Chapter 6: Reliable programs",
 "Chapter 7: Data structures","Chapter 8: Advanced Python","Chapter 9: Functional Python",
 "Chapter 10: Data and the web","Chapter 11: Automation","Chapter 12: Professional workflow",
 "Chapter 13: Async Python","Chapter 14: Libraries and frameworks","Chapter 15: Machine learning"
];
const day = back => new Date(Date.now() - back * 864e5).toDateString();

const nav = document.getElementById("nav");
save = Object.assign({league:0, name:"You", color:"#ffd43b", face:"glasses", hat:"", theme:"light", passed:[], loggedIn:false, freezes:0, boostLessons:0, profilePack:false, bannerOwned:false, sound:true, streak:0, studied:[]}, save);
if (!Array.isArray(save.passed)) save.passed = [];
if (!Array.isArray(save.studied)) save.studied = [];
save.freezes = Number(save.freezes)||0; save.boostLessons = Number(save.boostLessons)||0;
if (!Array.isArray(save.passed)) save.passed = [];
document.body.classList.toggle("dark-mode", save.theme === "dark");
if (!IMG[save.face]) save.face = "glasses";
if (!IMG[save.hat]) save.hat = "";
save.freezes = Number.isFinite(save.freezes) ? Math.max(0, save.freezes) : 0;
save.boostLessons = Number.isFinite(save.boostLessons) ? Math.max(0, save.boostLessons) : 0;
save.profilePack = !!save.profilePack;
save.bannerOwned = !!save.bannerOwned;
save.sound = save.sound !== false;
const keep = () => { try { localStorage.setItem("pyutor", JSON.stringify(save)); } catch (e) {} };

// Small synthesized answer sounds; no external audio files are required.
let pyutorAudio = null;
function playAnswerSound(correct) {
  if (save.sound === false) return;
  try {
    const Audio = window.AudioContext || window.webkitAudioContext;
    if (!Audio) return;
    pyutorAudio ||= new Audio();
    if (pyutorAudio.state === "suspended") pyutorAudio.resume();
    const now = pyutorAudio.currentTime;
    const notes = correct ? [523.25, 659.25, 783.99] : [233.08, 174.61];
    notes.forEach((freq, index) => {
      const start = now + index * (correct ? 0.105 : 0.13);
      const oscillator = pyutorAudio.createOscillator();
      const gain = pyutorAudio.createGain();
      oscillator.type = correct ? "sine" : "triangle";
      oscillator.frequency.setValueAtTime(freq, start);
      gain.gain.setValueAtTime(0.0001, start);
      gain.gain.exponentialRampToValueAtTime(correct ? 0.12 : 0.10, start + 0.018);
      gain.gain.exponentialRampToValueAtTime(0.0001, start + (correct ? 0.19 : 0.24));
      oscillator.connect(gain); gain.connect(pyutorAudio.destination);
      oscillator.start(start); oscillator.stop(start + (correct ? 0.20 : 0.25));
    });
  } catch (e) { /* Audio is optional; the lesson must still work if blocked. */ }
}
[["play", "Career", () => career()], ["book", "Learn", () => learnHome()], ["duel", "PyDuels", () => league()], ["bag", "Shop", () => shop()], ["person", "Me", () => me()], ["settings", "Settings", () => settings()]]
  .forEach(([i, t, go]) => nav.append(withPic(el("button", t, "", go), i)));

function settings() {
  nav.hidden = false; window.onscroll = null;
  app.replaceChildren(el("h1", "Settings"), el("p", "Make PYUTOR feel right for you."));
  const themeRow=el("div",undefined,"setting-row");
  themeRow.append(el("div","Dark mode"),el("button",save.theme==="dark"?"On":"Off","toggle",()=>{save.theme=save.theme==="dark"?"light":"dark";document.body.classList.toggle("dark-mode",save.theme==="dark");keep();settings();}));
  app.append(themeRow);
  const soundRow=el("div",undefined,"setting-row");
  soundRow.append(el("div","Answer sounds"),el("button",save.sound!==false?"On":"Off","toggle",()=>{save.sound=save.sound===false;keep();settings();}));
  app.append(soundRow);
  const account=el("section",undefined,"career-extra");
  account.append(el("h3","Account"),el("p",save.loggedIn?"Signed in on this device as "+save.name+".":"You are using PYUTOR locally. Sign in here with a nickname to keep a named profile on this device."));
  if(save.loggedIn){account.append(el("button","Log out","wide",()=>{save.loggedIn=false;keep();settings();}));}
  else {
    const field=el("input",undefined,"wide");field.placeholder="Choose a nickname";field.maxLength=18;field.value=save.name==="You"?"":save.name;
    account.append(field,el("button","Log in","wide go",()=>{const n=field.value.trim();if(!n){field.focus();field.placeholder="Please enter a nickname";return;}save.name=n;save.loggedIn=true;keep();settings();}));
  }
  account.append(el("p","Note: this is a local demo login, not an online account. It does not use a password or sync between devices."));app.append(account);
  const tools=el("section",undefined,"career-extra");tools.append(el("h3","Learning data"),el("p",save.passed.length+" lessons passed · "+save.xp+" eggs earned"),el("button","Reset learning progress","wide",()=>{if(confirm("Reset lessons, XP, streak and Career progress on this device? Your nickname and theme will stay.")){save.done=0;save.xp=0;save.streak=0;save.day="";save.passed=[];keep();settings();}}));app.append(tools);
  app.append(el("button","Back to Career","wide go",career));
}

const SHOP_ITEMS = [
  {id:"freeze", name:"Streak Freeze", price:250, icon:"freeze", desc:"Protect your streak through one missed day. It is used automatically when you return.", repeat:true},
  {id:"boost", name:"Egg Boost", price:700, icon:"boost", desc:"Double the egg reward from your next 3 passed lessons.", repeat:true},
  {id:"profile", name:"Custom Profile Pack", price:1500, icon:"person", desc:"Unlock extra avatar colours, faces and headwear for your profile.", repeat:false},
  {id:"banner", name:"Legendary Profile + Banner", price:5000, icon:"banner", desc:"The ultimate PYUTOR prize: an exclusive profile banner and legendary profile styling.", repeat:false}
];
function shop() {
  nav.hidden=false; window.onscroll=null; app.replaceChildren();
  app.append(el("h1","PYUTOR Shop"),el("p","Spend the eggs you earn on helpful boosts and profile rewards."));
  const balance=el("div",undefined,"shop-balance");
  balance.append(pic("egg",36),el("strong",save.xp.toLocaleString()+" eggs"));
  app.append(balance);
  const inventory=el("section",undefined,"career-extra");
  inventory.append(el("strong","Your power-ups"),el("p",save.freezes+" streak freeze(s) · "+save.boostLessons+" boosted lesson(s) remaining"));
  app.append(inventory);
  SHOP_ITEMS.forEach(item=>{
    const owned=(item.id==="profile"&&save.profilePack)||(item.id==="banner"&&save.bannerOwned);
    const card=el("section",undefined,"shop-card");
    const art=pic(item.icon,60); art.className="shop-art";
    const copy=el("div",undefined,"shop-copy");
    copy.append(el("h3",item.name),el("p",item.desc));
    copy.append(el("div",undefined,"shop-price"));
    const price=el("span",item.price.toLocaleString()+" eggs","shop-price");
    const buy=el("button",owned?"Owned":"Buy","go",()=>buyShopItem(item.id));
    if(owned || save.xp<item.price) buy.disabled=true;
    if(owned) buy.className="";
    const action=el("div"); action.style.cssText="display:flex;flex-direction:column;align-items:center;gap:5px";
    action.append(price,buy);
    if(owned) action.append(el("span","Unlocked","shop-owned"));
    card.append(art,copy,action); app.append(card);
  });
  app.append(el("p","Purchases are saved on this device in your browser."),el("button","Back to Career","wide",career));
}
function buyShopItem(id) {
  const item=SHOP_ITEMS.find(x=>x.id===id); if(!item) return;
  if(save.xp<item.price) { shop(); return; }
  if(id==="profile"&&save.profilePack || id==="banner"&&save.bannerOwned) { shop(); return; }
  save.xp-=item.price;
  if(id==="freeze") save.freezes++;
  if(id==="boost") save.boostLessons+=3;
  if(id==="profile") save.profilePack=true;
  if(id==="banner") save.bannerOwned=true;
  keep(); shop();
}

function avatar(size) {
  const a = el("div");
  a.style.cssText = `width:${size}px;height:${size}px;border-radius:50%;background:${save.color};position:relative;margin:${size * .45}px auto 8px`;
  const face = pic(save.face, size * .75);
  face.style.marginTop = size * .12 + "px";
  a.append(face);
  if (save.hat) {
    const hat = pic(save.hat, size * .6);
    hat.style.cssText += `;position:absolute;left:${size * .2 - 3}px;top:${-size * .4}px`;
    a.append(hat);
  }
  return a;
}

function league() {
  nav.hidden = false;
  app.replaceChildren(el("h1", "PyDuels League"), el("p", "Win a 5-question duel to earn 20 league eggs. Your rivals are computer bots."));
  app.append(el("button", "Start a duel", "wide go", () => duel(0, 0, 0, shuffle(LESSONS.flatMap(l => l[1]).filter(q => q.k === "c")).slice(0, 5))));
  [["Byte Bot", 120], ["Loop Bot", 80], ["List Bot", 40], ["Bug Bot", 20], [save.name, save.league, true]]
    .sort((a, b) => b[1] - a[1]).forEach(([n, p, you], i) => {
      const r = el("div", undefined, you ? "row you" : "row");
      r.append(el("span", (i + 1) + ". " + n), withPic(el("span", String(p)), "egg", 20));
      app.append(r);
    });
}

function duel(i, mine, bot, qs) {
  nav.hidden = true;
  app.replaceChildren();
  if (i === qs.length) {
    if (mine > bot) { save.league += 20; keep(); }
    app.append(avatar(100), el("h1", mine > bot ? "You win!" : mine < bot ? "Bot wins" : "Draw"),
      el("p", "You " + mine + ", bot " + bot), el("button", "Back to league", "wide go", league));
    return;
  }
  const q = qs[i];
  app.append(el("button", "✕", "", league), el("p", "You " + mine + " : " + bot + " Bot"), tutorSays(el("h2", q.q)));
  shuffle(q.o).forEach(o => app.append(el("button", o, "wide", () => {
    const ok = o === q.o[0], botOk = Math.random() < .6;
    playAnswerSound(ok);
    app.querySelectorAll(".wide").forEach(b => b.disabled = true);
    app.append(el("p", (ok ? "Correct! " : "Answer: " + q.o[0] + ". ") + (botOk ? "The bot got it too." : "The bot missed.")),
      el("button", "Continue", "wide go", () => duel(i + 1, mine + ok, bot + botOk, qs)));
  })));
}

function me() {
  nav.hidden = false; window.onscroll = null;
  app.replaceChildren(el("h1", "My PYUTOR Profile"));
  if(save.bannerOwned){
    const banner=el("div",undefined,"profile-banner");
    banner.append(pic("banner",42),el("strong","PYUTOR LEGEND"),el("span","LEGENDARY MEMBER · 5,000-EGG REWARD"));
    app.append(banner);
  } else {
    const banner=el("div",undefined,"profile-banner");
    banner.style.background="linear-gradient(120deg,#24527b,#3f8fd2)";
    banner.append(el("strong","PYTHON EXPLORER"),el("span","YOUR LEARNING JOURNEY"));
    app.append(banner);
  }
  app.append(avatar(120),el("h2",save.name),el("p",save.loggedIn?"Signed in on this device":"Local learner profile"));
  const level=Math.floor((save.passed.length||0)/3)+1;
  const completion=Math.round((save.passed.length/LESSONS.length)*100);
  const stats=el("section",undefined,"career-extra");
  stats.append(el("h3","Your learning dashboard"));
  const statGrid=el("div");statGrid.style.cssText="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:9px";
  [
    ["🥚",save.xp.toLocaleString(),"Egg balance"],
    ["🏆",save.passed.length+"/"+LESSONS.length,"Lessons passed"],
    ["📚",completion+"%","Career completion"],
    ["📖",String(save.studied.length)+"/"+THEORY.length,"Theory topics read"],
    ["⭐","Level "+level,"Explorer level"],
    ["🔥",String(save.streak||0),"Current streak"],
    ["⚔️",String(save.league||0),"League eggs"]
  ].forEach(([icon,value,label])=>{
    const tile=el("div",undefined,"career-extra");
    tile.style.cssText="margin:0;padding:12px;text-align:center";
    tile.append(el("div",icon),el("strong",value),el("div",label));
    statGrid.append(tile);
  });
  stats.append(statGrid);
  const progress=el("div",undefined,"bar");const fill=el("i");fill.style.width=completion+"%";progress.append(fill);
  stats.append(el("p","Overall course progress"),progress);
  app.append(stats);

  const achievements=el("section",undefined,"career-extra");
  achievements.append(el("h3","Achievements"));
  const badges=[
    ["🌱","First lesson",save.passed.length>=1],
    ["🐍","Growing tail · 5 lessons",save.passed.length>=5],
    ["🧠","Python explorer · 10 lessons",save.passed.length>=10],
    ["📖","Curious reader · 5 topics",save.studied.length>=5],
    ["🚀","Halfway there",save.passed.length>=Math.ceil(LESSONS.length/2)],
    ["🏅","Course finisher",save.passed.length>=LESSONS.length],
    ["👑","Legendary profile",!!save.bannerOwned]
  ];
  badges.forEach(([icon,label,unlocked])=>{
    const row=el("div",undefined,"setting-row");
    row.append(el("span",icon+" "+label),el("strong",unlocked?"Unlocked":"Locked"));
    row.style.opacity=unlocked?"1":".55";achievements.append(row);
  });
  app.append(achievements);

  const inventory=el("section",undefined,"career-extra");
  inventory.append(el("h3","My inventory"),el("p",(save.freezes||0)+" Streak Freeze(s)"),el("p",(save.boostLessons||0)+" Egg Boost lesson(s) remaining"),el("p",save.profilePack?"Custom Profile Pack unlocked":"Custom Profile Pack not owned"),el("p",save.bannerOwned?"Legendary Banner unlocked":"Legendary Banner not owned"));
  inventory.append(el("button","Visit Egg Shop","wide go",shop));app.append(inventory);

  const name = el("input", undefined, "wide");
  name.value = save.name; name.maxLength = 18; name.setAttribute("aria-label", "Nickname");
  name.onchange = () => { save.name = name.value.trim() || "You"; keep(); me(); };
  app.append(el("h3","Edit your profile"),el("p", "Nickname (not your real name)"), name);
  const profileChoices = [
    ["Colour", "color", [["Yellow", "#ffd43b"], ["Blue", "#3f8fd2"], ["Green", "#4caf6a"], ["Pink", "#ef7fae"]]],
    ["Face", "face", [["Glasses", "glasses"], ["Shades", "shades"], ["Happy", "happy"]]],
    ["Hat", "hat", [["None", ""], ["Cap", "cap"], ["Crown", "crown"], ["Beanie", "beanie"]]]
  ];
  if(save.profilePack){
    profileChoices[0][2].push(["Violet","#9368d9"],["Teal","#28a79b"],["Coral","#ed806d"],["Midnight","#293e75"]);
    profileChoices[1][2].push(["Wink","wink"],["Robot","robot"]);
    profileChoices[2][2].push(["Wizard","wizard"],["Halo","halo"]);
  } else {
    app.append(el("p","Unlock the Custom Profile Pack in the Shop to get exclusive colours, faces and hats."));
  }
  profileChoices.forEach(([title, key, opts]) => {
    app.append(el("h3", title));
    opts.forEach(([label, v]) => { const b = el("button", label, save[key] === v ? "sel" : "", () => { save[key] = v; keep(); me(); }); app.append(v && IMG[v] ? withPic(b, v) : b); });
  });
  app.append(el("button","Open Settings","wide",settings));
}
function career() {
  nav.hidden = false; app.replaceChildren();
  const meter=el("div",undefined,"scroll-meter"), fill=el("i"); meter.append(fill); app.append(meter);
  const stats=el("div",undefined,"stats"), streak=save.day===day(0)||save.day===day(1)?save.streak:0;
  stats.append(withPic(el("span",streak+" day streak"),"fire"),withPic(el("span",save.xp+" eggs"),"egg"),withPic(el("span",save.passed.length+"/"+LESSONS.length),"book"));
  const hero=el("section",undefined,"career-hero"), logo=el("img"); logo.src="pyutor_logo.png"; logo.alt="PYUTOR!"; logo.onerror=()=>logo.replaceWith(el("h1","PYUTOR!"));
  hero.append(logo,el("h2","Your Python career starts here"),el("p","Travel the winding Python trail. Pass each lesson with at least 75% on your first attempts to grow your snake-tail path and unlock the next stop."));
  hero.append(el("button",save.done>=LESSONS.length?"Review your journey":"Continue your journey →","wide go",()=>{const t=document.getElementById("career-chapter-"+Math.floor(Math.min(save.done,LESSONS.length-1)/2));if(t)t.scrollIntoView({behavior:"smooth",block:"center"});}));
  const mission=el("div",undefined,"career-extra");mission.append(el("strong","🐍 Career mission"),el("p","Pass one lesson today to grow your tail. Your completed lessons stay connected behind you."),el("span",save.passed.length+" tail segments unlocked"));
  app.append(stats,hero,mission);
  CHAPTERS.forEach((title,c)=>{
    const section=el("section",undefined,"career-section"); section.id="career-chapter-"+c;
    const first=c*2,count=Math.max(0,Math.min(2,LESSONS.length-first)); section.append(el("div",title,"chapter"));
    const meta=el("div",undefined,"chapter-meta"); meta.append(el("span",count+" lessons"),el("span",Array.from({length:count},(_,j)=>save.passed.includes(first+j)).filter(Boolean).length+"/"+count+" passed")); section.append(meta);
    const trail=el("div",undefined,"trail");
    const svg=document.createElementNS("http://www.w3.org/2000/svg","svg");svg.setAttribute("width","300");svg.setAttribute("height","310");svg.setAttribute("viewBox","0 0 300 310");svg.setAttribute("aria-hidden","true");
    const path='M80 48 C210 42 258 95 220 155 S78 205 80 262';
    const base=document.createElementNS("http://www.w3.org/2000/svg","path");base.setAttribute("d",path);base.setAttribute("pathLength","520");base.setAttribute("class","tail-base");
    const progress=document.createElementNS("http://www.w3.org/2000/svg","path");progress.setAttribute("d",path);progress.setAttribute("pathLength","520");progress.setAttribute("class","tail-progress");
    const passedHere=Array.from({length:count},(_,j)=>save.passed.includes(first+j)).filter(Boolean).length;
    progress.style.strokeDashoffset=String(520-(passedHere/count)*520);svg.append(base,progress);trail.append(svg);
    [[80,8],[220,172]].forEach(([x,y],j)=>{const i=first+j;if(i>=LESSONS.length)return;const passed=save.passed.includes(i),unlocked=i===0||save.passed.includes(i-1);const stop=el("div",undefined,"stop");stop.style.left=x+"px";stop.style.top=y+"px";const btn=el("button",passed?"✓":"","node"+(unlocked?" go":""),()=>start(i));if(!passed)btn.append(pic(unlocked?"play":"lock",34));btn.disabled=!unlocked;btn.setAttribute("aria-label","Lesson "+(i+1)+": "+LESSONS[i][0]);stop.append(btn,el("span",LESSONS[i][0]+(passed?" · Passed":"")));trail.append(stop);});
    section.append(trail);
    if(c<CHAPTERS.length-1)section.append(el("button","Next chapter ↓","jump-btn",()=>document.getElementById("career-chapter-"+(c+1)).scrollIntoView({behavior:"smooth",block:"center"})));
    app.append(section);
  });
  const extras=el("section",undefined,"career-extra");extras.append(el("h3","Career milestones"),el("p","🌱 First steps: pass your first lesson."),el("p","🐍 Growing tail: pass 5 lessons."),el("p","🏆 Python explorer: pass every lesson."),el("p",save.passed.length>=LESSONS.length?"🏆 Python explorer unlocked!":save.passed.length>=5?"🐍 Growing tail milestone unlocked!":save.passed.length>=1?"🌱 First steps milestone unlocked!":"Complete a lesson to unlock your first milestone."));app.append(extras);
  const update=()=>{const max=document.documentElement.scrollHeight-window.innerHeight;fill.style.width=(max>0?window.scrollY/max*100:0)+"%";document.body.style.setProperty("--depth-y",(window.scrollY*-.12)+"px");document.body.style.setProperty("--dots-y",(window.scrollY*-.28)+"px");};window.onscroll=update;update();
  if("IntersectionObserver" in window){const obs=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)e.target.classList.add("in-view");}),{threshold:.12});app.querySelectorAll(".career-section").forEach(x=>obs.observe(x));}else app.querySelectorAll(".career-section").forEach(x=>x.classList.add("in-view"));
}

const THEORY = [
["Printing","Display output, write strings and add comments.",[["Displaying output","print() displays text, numbers and calculated values.",'print("Hello, Python!")\nprint(2 + 3)'],["Strings and quotes","Text belongs inside matching single or double quotation marks.",`print("Welcome")\nprint("Let's code")`],["Comments","A # starts a comment. Python ignores the rest of that line.",'# A helpful note\nprint("Start coding")']]],
["Variables","Store values using clear, meaningful names.",[["Assignment","A variable is a name for a value. The = sign assigns the value.",'score = 10\nname = "Asha"'],["Updating values","Python calculates the right side before storing the new value.",'score = 4\nscore = score + 1'],["Types and names","Common types include int, float, str and bool. Names cannot begin with a digit.",'age = 14\nprice = 2.5\nname = "Sam"\nready = True']]],
["Maths","Use operators to calculate and compare values.",[["Arithmetic","Python supports +, -, *, /, //, %, and **.",'print(7 // 2)  # 3\nprint(7 % 2)   # 1\nprint(2 ** 3)  # 8'],["Order of operations","Brackets are evaluated first, followed by powers, multiplication/division, then addition/subtraction.",'answer = (2 + 3) * 4\nprint(answer)'],["Comparisons","==, !=, <, >, <= and >= compare values and return True or False.",'print(5 > 3)\nprint(5 == 3)']]],
["If and else","Make decisions using conditions.",[["if statements","An if block runs when its condition is True. Indentation groups the block.",'age = 15\nif age >= 13:\n    print("Ready")'],["elif and else","elif checks another condition; else handles the remaining case.",'score = 72\nif score >= 90:\n    print("Great")\nelif score >= 50:\n    print("Passed")\nelse:\n    print("Retry")'],["Combining conditions","and requires both conditions, or requires at least one, and not reverses a condition.",'if age >= 13 and age < 18:\n    print("Teen")']]],
["Lists","Keep multiple values together in an ordered collection.",[["Creating lists","Lists use square brackets, with items separated by commas.",'colours = ["blue", "yellow", "green"]'],["Indexes","Indexes start at zero. Use an index to read or update an item.",'numbers = [10, 20, 30]\nprint(numbers[0])\nnumbers[1] = 25'],["List tools","len() counts items and append() adds an item to the end.",'tasks = ["read", "code"]\ntasks.append("review")']]],
["Loops","Repeat instructions with for and while loops.",[["for and range","A for loop visits each value. range(3) gives 0, 1 and 2.",'for n in range(3):\n    print(n)'],["Loop through items","A for loop can visit every item in a list or every character in a string.",'for colour in ["blue", "green"]:\n    print(colour)'],["break and continue","break exits a loop; continue skips to its next iteration.",'for n in range(5):\n    if n == 3:\n        break\n    print(n)']]],
["Strings","Work with text and useful string operations.",[["String values","A string is text inside matching quotes.",'message = "Hello"\nname = \"Riya\"'],["Indexing and joining","String indexes start at zero. + joins strings together.",'word = "Python"\nprint(word[0])\nprint("Py" + "thon")'],["String methods","upper(), lower() and strip() return useful modified copies of a string.",'message = "  Hello  "\nprint(message.strip().upper())']]],
["Input","Collect information typed by the user.",[["input()","input() displays a prompt and returns the typed response as a string.",'name = input("Your name: ")\nprint("Hello, " + name)'],["Converting values","Use int() for whole numbers and float() for decimal numbers.",'age = int(input("Age: "))\nprint(age + 1)'],["Input validation","People may enter unexpected text. Later, use try/except to handle conversion errors.",'try:\n    amount = int(input("Amount: "))\nexcept ValueError:\n    print("Enter a whole number")']]],
["While loops","Repeat a block while a condition remains True.",[["How while works","A while loop checks its condition before each repeat. Update values so the loop can eventually stop.",'count = 0\nwhile count < 3:\n    print(count)\n    count += 1'],["Avoiding endless loops","If the condition never becomes False, the loop may continue forever. Make sure the loop changes relevant state.",'active = True\nwhile active:\n    active = False'],["while or for?","Use for when processing a known sequence. Use while when repetition depends on a condition.",'for item in [1, 2, 3]:\n    print(item)']]],
["Dictionaries","Store related information as key-value pairs.",[["Creating dictionaries","Dictionaries use braces and store pairs separated by commas.",'student = {"name": "Asha", "grade": 9}'],["Reading and updating","Use a key inside square brackets to read or change its value.",'print(student["name"])\nstudent["grade"] = 10'],["Useful methods","keys(), values() and items() provide views of dictionary contents.",'print(student.keys())\nprint(student.values())']]],
["Functions","Package reusable instructions into named blocks.",[["Defining a function","Use def, a function name, parentheses and a colon. The body is indented.",'def greet():\n    print("Hello!")\ngreet()'],["Parameters","Parameters let a function receive information when it is called.",'def greet(name):\n    print("Hello", name)\ngreet("Asha")'],["return","return sends a result back to the code that called the function.",'def double(n):\n    return n * 2\nprint(double(4))']]],
["Errors","Understand common errors and how to handle exceptions.",[["Syntax errors","A SyntaxError means Python cannot understand the code structure, often because punctuation or indentation is missing.",'if True\n    print("Hello")'],["Runtime errors","Errors such as NameError, TypeError and ZeroDivisionError happen while a program runs.",'number = 10 / 0  # ZeroDivisionError'],["try and except","Use try/except when an operation may raise an expected exception.",'try:\n    value = int("hello")\nexcept ValueError:\n    print("That was not a number")']]]
];

// Extended theory library follows the supplied Python roadmap image.
THEORY.push(
 ["Tuples and Sets","Immutable sequences and unique-value collections.",[
  ["Tuples","Tuples are ordered sequences that cannot be changed after creation. They are useful for fixed records and returning multiple values.",'point = (10, 20)\nx, y = point'],
  ["Sets","Sets store unique hashable values and are useful for membership checks and removing duplicates.",'tags = {"python", "code", "python"}\nprint(tags)'],
  ["Set operations","Union combines sets, intersection finds shared values, and difference finds values present in one set only.",'a = {1, 2, 3}\nb = {3, 4}\nprint(a | b)\nprint(a & b)'] ]],
 ["Nested Data and Comprehensions","Represent structured data and build collections concisely.",[
  ["Nested collections","A list or dictionary can contain other collections. Use multiple indexes or keys to reach inner values.",'students = [{"name": "Asha", "marks": [80, 90]}]\nprint(students[0]["marks"][1])'],
  ["List comprehensions","A list comprehension creates a new list from an iterable, optionally filtering items.",'squares = [n*n for n in range(5)]\nevens = [n for n in range(10) if n % 2 == 0]'],
  ["Choosing a structure","Use lists for ordered mutable sequences, tuples for fixed sequences, sets for unique values, and dictionaries for key-value lookup.",'profile = {"name": "Asha", "skills": ["Python", "HTML"]}'] ]],
 ["Modules and Packages","Organise code into reusable files and packages.",[
  ["Modules","A module is a Python file. Import its functions, classes or constants instead of duplicating code.",'import math\nprint(math.pi)'],
  ["Import styles","Use import module or from module import name. Avoid wildcard imports in most application code.",'from pathlib import Path\nfolder = Path("projects")'],
  ["Packages","A package groups related modules. Larger projects often use folders and an __init__.py file to organise code.",'from mypackage import tools\n# call tools.clean_data()'] ]],
 ["File Handling","Read and write text and structured files safely.",[
  ["Opening files","open() returns a file object. Choose a mode such as r for reading, w for writing or a for appending.",'with open("notes.txt", "r", encoding="utf-8") as file:\n    contents = file.read()'],
  ["Writing files","The write() method writes text. The w mode replaces existing content, so use it carefully.",'with open("notes.txt", "w", encoding="utf-8") as file:\n    file.write("Hello")'],
  ["Paths and formats","pathlib helps work with paths. JSON is useful for structured data that needs to be saved or exchanged.",'import json\nfrom pathlib import Path\nPath("data.json").write_text(json.dumps({"score": 5}))'] ]],
 ["Object-Oriented Programming","Model related data and behaviour with classes and objects.",[
  ["Classes and objects","A class describes a kind of object. An object is an instance created from that class.",'class Dog:\n    pass\n\npet = Dog()'],
  ["Attributes and methods","Attributes store object data. Methods are functions defined inside a class; self refers to the current instance.",'class Dog:\n    def __init__(self, name):\n        self.name = name\n    def bark(self):\n        return "Woof!"'],
  ["Encapsulation","Encapsulation groups state and behaviour together. Python conventions use a leading underscore for non-public implementation details.",'class Counter:\n    def __init__(self):\n        self._value = 0'] ]],
 ["Inheritance and Polymorphism","Reuse class behaviour and support common interfaces.",[
  ["Inheritance","A child class can inherit attributes and methods from a parent class, then add or override behaviour.",'class Animal:\n    def speak(self):\n        return "sound"\nclass Cat(Animal):\n    pass'],
  ["super()","super() provides access to parent-class methods, commonly to extend initialisation.",'class Pet(Animal):\n    def __init__(self, name):\n        super().__init__()\n        self.name = name'],
  ["Polymorphism","Different objects can provide methods with the same name. Code can call the shared interface without needing identical implementations.",'for animal in [Dog(), Cat()]:\n    print(animal.speak())'] ]],
 ["Iterators and Generators","Process sequences lazily and efficiently.",[
  ["Iterables and iterators","An iterable can provide an iterator. next() requests the next item until StopIteration signals completion.",'items = iter([10, 20])\nprint(next(items))'],
  ["Generator functions","A function containing yield produces a generator and pauses between values.",'def count_up_to(limit):\n    n = 1\n    while n <= limit:\n        yield n\n        n += 1'],
  ["Generator expressions","Generator expressions use parentheses and produce values on demand rather than building a complete list immediately.",'squares = (n*n for n in range(1000000))'] ]],
 ["Decorators and Context Managers","Extend functions and manage resources cleanly.",[
  ["Decorators","A decorator receives a function and returns a wrapped or modified callable. The @ syntax applies it.",'def announce(fn):\n    def wrapper():\n        print("Starting")\n        return fn()\n    return wrapper'],
  ["Context managers","A context manager controls setup and cleanup around a with block. Files use this pattern to close reliably.",'with open("notes.txt", encoding="utf-8") as file:\n    text = file.read()'],
  ["Custom context managers","The contextlib module can help create context managers without writing a full class.",'from contextlib import contextmanager\n@contextmanager\ndef managed():\n    print("enter")\n    yield\n    print("exit")'] ]],
 ["Functional Tools and Lambdas","Use functions as values and transform collections.",[
  ["Lambda expressions","lambda creates a small anonymous function expression. Use def for complex logic or reusable named functions.",'double = lambda n: n * 2'],
  ["map and filter","map applies a function to each item. filter keeps items for which a predicate is true.",'values = [1, 2, 3]\ndoubled = list(map(lambda n: n*2, values))'],
  ["Sorting with keys","sorted() returns a new sorted list. Its key argument lets you choose what value to compare.",'names = ["Mira", "Asha", "Zoya"]\nprint(sorted(names, key=len))'] ]],
 ["Regular Expressions","Search and validate text patterns.",[
  ["Patterns","Regular expressions describe text patterns. Python provides them through the re module.",'import re\npattern = r"cat"'],
  ["Common tokens","\\\\d matches digits, \\\\w matches word characters, and + means one or more repetitions.",'re.findall(r"\\\\d+", "Order 24, item 8")'],
  ["Searching and replacing","Use search() to find a match, findall() to collect matches and sub() to replace matching text.",'text = re.sub(r"\\\\s+", " ", "hello   world")'] ]],
 ["JSON and APIs","Exchange structured information with other programs and services.",[
  ["JSON","JSON represents objects, arrays, strings, numbers, booleans and null. Python's json module converts between JSON and Python values.",'import json\ntext = json.dumps({"name": "Asha"})'],
  ["HTTP APIs","An API exposes operations or data through requests. Common HTTP methods include GET, POST, PUT and DELETE.",'# Example concept:\n# GET /students/42'],
  ["Working responsibly","Check API documentation, authentication requirements, rate limits and privacy rules. Handle network errors and validate responses.",'response_status = 200\nif response_status == 200:\n    print("Request succeeded")'] ]],
 ["Automation and Web Scraping","Automate repeatable tasks and extract permitted web data.",[
  ["File automation","Python can organise folders, rename files and process batches of documents using pathlib and shutil.",'from pathlib import Path\nfor path in Path("reports").glob("*.txt"):\n    print(path.name)'],
  ["HTML parsing","Beautiful Soup can parse HTML documents and help locate elements and text.",'# Concept example:\n# soup.find_all("a")'],
  ["Responsible scraping","Read a site's terms and robots guidance, respect rate limits, avoid private data and do not overload servers.",'import time\n# Use a reasonable delay between permitted requests\ntime.sleep(1)'] ]],
 ["GUI Automation","Understand desktop automation and user-interface workflows.",[
  ["Automation use cases","GUI automation can repeat predictable desktop actions such as entering data into approved internal systems.",'# Plan and test a workflow before automating it'],
  ["PyAutoGUI","PyAutoGUI can control mouse and keyboard input. Use it only on systems and applications you are authorised to operate.",'# import pyautogui\n# pyautogui.position()'],
  ["Reliability and safety","Prefer documented APIs when available. Add checks, pauses and a safe stop mechanism to any GUI workflow.",'def validate_step(ok):\n    if not ok:\n        raise RuntimeError("Stop and review")'] ]],
 ["Testing and Debugging","Build confidence with tests and systematic fault-finding.",[
  ["Unit testing","A unit test checks a small unit such as a function, using known inputs and expected outputs.",'def add(a, b):\n    return a + b\n\nassert add(2, 3) == 5'],
  ["unittest and pytest","Python includes unittest. pytest is a popular third-party framework that discovers and runs tests.",'def test_add():\n    assert add(2, 3) == 5'],
  ["Debugging tools","Read tracebacks from the bottom for the exception and relevant location. Use breakpoints, pdb or logging to inspect state.",'import logging\nlogging.basicConfig(level=logging.INFO)\nlogging.info("Started")'] ]],
 ["pip and Virtual Environments","Manage dependencies for repeatable projects.",[
  ["pip","pip installs packages from package indexes. Review package names and sources before installing.",'# python -m pip install requests'],
  ["venv","A virtual environment isolates project dependencies from other Python projects.",'# python -m venv .venv'],
  ["Dependency records","Record project dependencies so another developer can recreate the environment.",'# python -m pip freeze > requirements.txt'] ]],
 ["Async and Coroutines","Coordinate tasks that spend time waiting for input or network responses.",[
  ["Coroutines","An async def function creates a coroutine. It runs when awaited or scheduled by an event loop.",'async def fetch_data():\n    return "data"'],
  ["await","await pauses a coroutine until an awaitable completes, allowing other tasks to run.",'async def main():\n    result = await fetch_data()'],
  ["When to use async","Async is useful for I/O-bound concurrency. It does not automatically make CPU-heavy calculations faster.",'# Use async for many concurrent network waits'] ]],
 ["PEP 8 and Professional Code","Write consistent, readable and maintainable Python.",[
  ["PEP 8","PEP 8 is the widely used Python style guide. It recommends consistent naming, whitespace and layout.",'student_score = 95\n\ndef calculate_total(items):\n    return sum(items)'],
  ["Documentation","Use docstrings to explain a function's purpose, parameters and return value when that context is useful.",'def area(width, height):\n    """Return the area of a rectangle."""\n    return width * height'],
  ["Version control","Git records changes over time. Small commits with clear messages make collaboration and debugging easier.",'# git status\n# git add .\n# git commit -m "Add lesson notes"'] ]],
 ["Data Science Libraries","Explore Python's scientific and data ecosystem.",[
  ["NumPy","NumPy provides efficient arrays and numerical operations for scientific computing.",'# import numpy as np\n# values = np.array([1, 2, 3])'],
  ["Pandas","Pandas offers Series and DataFrame objects for cleaning, exploring and analysing tabular data.",'# import pandas as pd\n# df = pd.read_csv("data.csv")'],
  ["Visualisation","Matplotlib creates charts. A good chart uses clear labels, suitable scales and an honest representation of data.",'# import matplotlib.pyplot as plt\n# plt.plot([1, 2, 3], [2, 4, 3])'] ]],
 ["Web Frameworks","Learn the roles of Django, Flask and FastAPI.",[
  ["Django","Django is a full-featured web framework with built-in tools for routing, models, templates and administration.",'# Django project concept:\n# python -m django startproject config'],
  ["Flask","Flask is a lightweight web framework that lets developers choose many project components themselves.",'# from flask import Flask\n# app = Flask(__name__)'],
  ["FastAPI","FastAPI is designed for building APIs and uses Python type hints to describe and validate data.",'# from fastapi import FastAPI\n# app = FastAPI()'] ]],
 ["Machine Learning Foundations","Understand the basic workflow behind machine learning.",[
  ["Training data","A model learns patterns from training data. Features are inputs and labels are target answers in supervised learning.",'features = [[1], [2], [3]]\nlabels = [2, 4, 6]'],
  ["Evaluation","Keep evaluation data separate from training data to estimate how well a model handles unseen examples.",'# Split data into training and test sets'],
  ["Python ML ecosystem","scikit-learn supports classical machine learning. PyTorch and TensorFlow support deep-learning workflows.",'# Explore model training only after learning data preparation'] ]]
);

function learnHome(){
  nav.hidden=false;window.onscroll=null;app.replaceChildren(el("h1","Learn Python"),el("p","A quiet place to understand Python concepts, step by step. No quizzes here — just explanations and examples."));
  THEORY.forEach((item,i)=>{const card=el("div",undefined,"theory-card");card.append(el("h3",(i+1)+". "+item[0]),el("p",item[1]),el("span",item[2].length+" study sections · Read at your own pace"));card.onclick=()=>readTheory(i);app.append(card);});
}
function readTheory(i){
  if (!save.studied.includes(i)) { save.studied.push(i); keep(); }
  nav.hidden=false;window.onscroll=null;const item=THEORY[i];app.replaceChildren(el("button","← All topics","wide",learnHome),el("h1",item[0]),el("p",item[1]));
  item[2].forEach((part,n)=>{const card=el("section",undefined,"theory-section");card.append(el("span","SECTION "+(n+1)),el("h3",part[0]),el("p",part[1]));const code=el("pre",part[2].replace(/\\n/g,"\n"));card.append(code);app.append(card);});
  const actions=el("div");if(i>0)actions.append(el("button","← Previous topic","",()=>readTheory(i-1)));if(i<THEORY.length-1)actions.append(el("button","Next topic →","go",()=>readTheory(i+1)));else actions.append(el("button","Back to topics","go",learnHome));app.append(actions);
}

function start(i) {
  nav.hidden = true;
  lesson = i; queue = [...LESSONS[i][1]]; total = queue.length; solved = 0; hearts = 3; firstTryCorrect = 0; attemptedQuestions = new Set(); ask();
}

function lives() {
  const p = el("p");
  for (let i = 0; i < hearts; i++) p.append(pic("heart"));
  return p;
}

const LESSON_VISUALS = ["book","person","star","fire","banner","boost","wink","robot","freeze","trophy","glasses","happy"];
function ask() {
  const q = queue[0];
  app.replaceChildren();
  const top = el("div", undefined, "top");
  top.append(el("button", "✕", "", career), lives());
  const bar = el("div", undefined, "bar"), fill = el("i");
  fill.style.width = (100 * solved / total) + "%"; bar.append(fill);
  const topic=el("div",undefined,"quiz-topic");
  topic.append(pic(LESSON_VISUALS[lesson]||"book",42),el("span",LESSONS[lesson][0]+" · Lesson test"));
  app.append(top, bar, topic, tutorSays(el("h2", q.q)));
  if (q.code) app.append(el("pre", q.code));
  const check = el("button", "Check", "wide go", () => grade(q, check));
  check.disabled = true;
  answer = "";
  if (q.k === "c") {
    shuffle(q.o).forEach(o => app.append(el("button", o, "wide choice", e => {
      document.querySelectorAll(".choice").forEach(b => b.classList.remove("sel"));
      e.target.classList.add("sel"); answer = o; check.disabled = false;
    })));
  } else if (q.k === "t") {
    const input = el("input", undefined, "wide");
    input.placeholder = "Type your answer";
    input.oninput = () => { answer = input.value.trim(); check.disabled = !answer; };
    input.onkeydown = e => { if (e.key === "Enter" && !check.disabled) check.click(); };
    app.append(input);
  } else {
    picked = [];
    const line = el("div", undefined, "line"), bank = el("div", undefined, "bank");
    let pieces = shuffle(q.a);
    if (pieces.join() === q.a.join()) pieces.reverse();
    pieces.forEach(p => {
      const b = el("button", p, "", () => {
        const chip = el("button", p, "", () => { picked.splice([...line.children].indexOf(chip), 1); chip.remove(); b.disabled = false; update(); });
        b.disabled = true; picked.push(p); line.append(chip); update();
      });
      bank.append(b);
    });
    const update = () => { answer = picked.join(" "); check.disabled = picked.length !== q.a.length; };
    app.append(line, bank);
  }
  app.append(check);
}

function grade(q, check) {
  const right = q.k === "c" ? q.o[0] : q.k === "t" ? q.a : q.a.join(" ");
  const ok = answer === right;
  playAnswerSound(ok);
  app.querySelectorAll("button,input").forEach(b => b.disabled = true);
  check.remove();
  queue.shift();
  if (ok) { solved++; if (!attemptedQuestions.has(q)) firstTryCorrect++; } else { hearts--; queue.push(q); }
  attemptedQuestions.add(q); // Passing score is based on each question's first attempt.
  const box = el("div", (ok ? "Correct! " : "Not quite. Answer: " + right + ". ") + q.why, "box");
  box.style.background = ok ? "var(--good)" : "var(--bad)";
  const next = el("button", "Continue", "wide go", () => hearts === 0 ? end(false) : queue.length ? ask() : end((firstTryCorrect / total) >= 0.75));
  app.append(tutorSays(box), next);
  next.focus();
}

function end(won) {
  let eggReward = 0;
  if (won) {
    eggReward = 10 + hearts * 5;
    const boosted = save.boostLessons > 0;
    if (boosted) { eggReward *= 2; save.boostLessons--; }
    save.xp += eggReward;
    if (save.day !== day(0)) {
      if (save.day === day(1)) save.streak = (save.streak || 0) + 1;
      else if (save.day === day(2) && save.freezes > 0) { save.streak = (save.streak || 0) + 1; save.freezes--; }
      else save.streak = 1;
      save.day = day(0);
    }
    save.done = Math.max(save.done, lesson + 1);
    if (!save.passed.includes(lesson)) save.passed.push(lesson);
    keep();
  }
  const score = Math.round(firstTryCorrect / total * 100);
  const art = el("div",undefined,"finish-art");
  art.append(pic(won ? "trophy" : "happy",82),pic(won ? "egg" : "heart",58),pic(won ? "star" : "book",54));
  const card = el("section",undefined,"finish-card");
  card.append(el("h1",won ? "Lesson complete!" : "Lesson test result"));
  if(won){
    card.append(el("p","Fantastic work! You passed the lesson test and grew your snake-tail path."));
    const result=el("div",undefined,"finish-result");
    result.append(pic("star",26),el("strong",score+"% first-attempt score"),pic("egg",26),el("strong","+"+eggReward+" eggs"));
    card.append(result);
    if(save.boostLessons>0) card.append(el("p","Egg Boost active: "+save.boostLessons+" boosted lesson(s) still available."));
    if(save.bannerOwned) card.append(el("p","Your Legendary banner is ready in your profile!"));
  } else {
    card.append(el("p","You need at least 75% on your first attempts to pass. Review the explanations and try again."));
    const result=el("div",undefined,"finish-result");
    result.append(pic("star",26),el("strong",score+"% first-attempt score"),pic("heart",26),el("strong","Try again to pass"));
    card.append(result);
  }
  const buttons=el("div");
  buttons.append(el("button",won ? "Back to Career" : "Try lesson again","wide go",()=>won?career():start(lesson)));
  buttons.append(el("button","Visit the Egg Shop","wide",shop));
  buttons.append(el("button","View my profile","wide",me));
  app.replaceChildren(art,card,buttons);
}
if (save.done > 0) { for (let i=0;i<Math.min(save.done,LESSONS.length);i++) if (!save.passed.includes(i)) save.passed.push(i); }
career();
</script>
</body>
</html>
