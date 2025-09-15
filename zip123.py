... 
... index_html = """<!DOCTYPE html>
... <html lang="bn">
... <head>
...   <meta charset="UTF-8">
...   <title>কেচিনো? স্পিনার</title>
...   <link rel="stylesheet" href="style.css">
... </head>
... <body>
...   <div class="container">
...     <h1>কেচিনো? 🎯</h1>
...     <div id="spinner">
...       <p id="result">🎲 এখানে নাম আসবে</p>
...     </div>
...     <button onclick="spin()">স্পিন করো!</button>
...   </div>
...   <script src="script.js"></script>
... </body>
... </html>
... """
... 
... style_css = """body {
...   font-family: 'Arial', sans-serif;
...   text-align: center;
...   background-color: #f0f8ff;
...   padding-top: 50px;
... }
... .container {
...   background-color: white;
...   padding: 40px;
...   border-radius: 10px;
...   width: 300px;
...   margin: auto;
...   box-shadow: 0 0 10px rgba(0,0,0,0.1);
... }
... button {
...   padding: 10px 20px;
...   font-size: 16px;
...   margin-top: 20px;
...   cursor: pointer;
...   background-color: #4CAF50;
...   color: white;
...   border: none;
...   border-radius: 5px;
... }
... #result {
...   font-size: 24px;
...   margin-top: 20px;
...   color: #333;
... }
... """
... 
... script_js = """const names = [
...   "সজীব", 
...   "তানিয়া", 
  "মাহিন", 
  "রুবেল", 
  "সুমাইয়া", 
  "রাহাত", 
  "নাদিয়া", 
  "তন্ময়"
];
function spin() {
  const randomIndex = Math.floor(Math.random() * names.length);
  const result = names[randomIndex];
  document.getElementById("result").innerText = `তুমি চিনো: ${result}`;
}
"""

with ZipFile("ke-chino-spinner.zip", "w") as zipf:
    zipf.writestr("index.html", index_html)
    zipf.writestr("style.css", style_css)
