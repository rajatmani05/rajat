import os
import zipfile

# Define the file structure
base_dir = "vision-dashboard"
public_dir = os.path.join(base_dir, "public")
os.makedirs(public_dir, exist_ok=True)

# File contents
files = {
    os.path.join(public_dir, "index.html"): """<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8">
  <title>Vision Dashboard</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <header>
    <h1>MINT-Vision Dashboard</h1>
    <button id="signout">Sign Out</button>
  </header>

  <main>
    <section>
      <h2>System Status</h2>
      <p><strong>Shift:</strong> <span id="shift"></span></p>
      <p><strong>Camera:</strong> <span id="cameraStatus"></span></p>
      <p><strong>FPS:</strong> <span id="fps"></span></p>
    </section>

    <section>
      <h2>Counts</h2>
      <p>Total Count: <span id="totalCount"></span></p>
      <p>Total Defects: <span id="defects"></span></p>
      <p>Last Update: <span id="lastUpdate"></span></p>
    </section>

    <section>
      <h2>Live Stream</h2>
      <img id="stream" src="https://via.placeholder.com/640x360?text=Camera+Stream" width="100%">
    </section>
  </main>

  <script src="script.js"></script>
</body>
</html>
""",

    os.path.join(public_dir, "style.css"): """body {
  font-family: Arial, sans-serif;
  margin: 0;
  padding: 1em;
  background: #f9f9f9;
}
header {
  background: #ff9999;
  padding: 1em;
  display: flex;
  justify-content: space-between;
}
main {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1em;
  margin-top: 1em;
}
section {
  background: white;
  padding: 1em;
  border-radius: 5px;
}
#signout {
  background: red;
  color: white;
  border: none;
  padding: 0.5em 1em;
}
""",

    os.path.join(public_dir, "script.js"): """async function fetchData() {
  const response = await fetch('/api/status');
  const data = await response.json();

  document.getElementById('shift').textContent = data.shift;
  document.getElementById('cameraStatus').textContent = data.camera.status;
  document.getElementById('fps').textContent = data.camera.fps;
  document.getElementById('totalCount').textContent = data.count.total;
  document.getElementById('defects').textContent = data.count.defects;
  document.getElementById('lastUpdate').textContent = data.lastUpdate;
}
setInterval(fetchData, 3000);
window.onload = fetchData;
""",

    os.path.join(base_dir, "data.json"): """{
  "shift": "Late",
  "camera": {
    "status": "Active",
    "fps": 30
  },
  "count": {
    "total": 100,
    "defects": 3
  },
  "lastUpdate": "2:30:15 PM"
}
""",

    os.path.join(base_dir, "server.js"): """const express = require('express');
const fs = require('fs');
const path = require('path');

const app = express();
const PORT = 8080;

app.use(express.static(path.join(__dirname, 'public')));

app.get('/api/status', (req, res) => {
  fs.readFile('data.json', 'utf8', (err, data) => {
    if (err) return res.status(500).send({ error: "Failed to load data" });
    res.setHeader('Content-Type', 'application/json');
    res.send(data);
  });
});

app.listen(PORT, () => {
  console.log(`✅ Server running at http://localhost:${PORT}`);
});
""",

    os.path.join(base_dir, "package.json"): """{
  "name": "vision-dashboard",
  "version": "1.0.0",
  "main": "server.js",
  "scripts": {
    "start": "node server.js"
  },
  "dependencies": {
    "express": "^4.18.2"
  }
}
""",

    os.path.join(base_dir, "Dockerfile"): """FROM node:18-alpine

WORKDIR /app

COPY package*.json ./
RUN npm install

COPY . .

EXPOSE 8080

CMD ["npm", "start"]
"""
}

# Write all files with UTF-8 encoding
for path, content in files.items():
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

# Zip the folder
zip_name = "vision-dashboard.zip"
with zipfile.ZipFile(zip_name, "w", zipfile.ZIP_DEFLATED) as zipf:
    for root, _, filenames in os.walk(base_dir):
        for filename in filenames:
            file_path = os.path.join(root, filename)
            arcname = os.path.relpath(file_path, base_dir)
            zipf.write(file_path, arcname)

print(f"✅ ZIP file created: {zip_name}")
