# 🧵 Stace Designs - Embroidery Generator

A beautiful web application for creating .PES embroidery files for the Brother SE700 sewing machine.

![Stace Designs](https://img.shields.io/badge/Brother-SE700-blue)
![Python](https://img.shields.io/badge/Python-3.9+-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

## ✨ Features

- **Text to Embroidery**: Type any text and generate a .PES file
- **Customizable Size**: 5mm to 40mm letter heights
- **8 Thread Colors**: Red, Navy, Forest Green, Brown, Purple, Black, Gold, Pink
- **Stitch Types**: Satin (filled) or Running (outline)
- **Live Preview**: See estimated dimensions and stitch count
- **Mobile Friendly**: Works on any device

## 🚀 Quick Deploy

### Option 1: Render.com (Recommended - Free Tier Available)

1. **Fork this repo** or push to your own GitHub
2. Go to [render.com](https://render.com) and sign up
3. Click **"New +"** → **"Web Service"**
4. Connect your GitHub repository
5. Render auto-detects `render.yaml` settings
6. Click **"Create Web Service"**
7. Wait 2-3 minutes for deployment
8. Your app is live at `https://stace-designs.onrender.com`

### Option 2: Railway.app

1. Go to [railway.app](https://railway.app)
2. Click **"Start a New Project"**
3. Select **"Deploy from GitHub repo"**
4. Connect and select your repo
5. Railway auto-detects the Procfile
6. Your app deploys automatically!

### Option 3: Heroku

```bash
# Install Heroku CLI, then:
heroku login
heroku create stace-designs
git push heroku main
heroku open
```

### Option 4: Run Locally

```bash
# Clone the repo
git clone https://github.com/yourusername/stace-designs.git
cd stace-designs

# Install dependencies
pip install -r requirements.txt

# Run the server
python app.py

# Open http://localhost:5000
```

## 📁 Project Structure

```
stace-designs/
├── app.py              # Flask application
├── templates/
│   └── index.html      # Web interface
├── requirements.txt    # Python dependencies
├── Procfile           # Heroku/Railway deployment
├── render.yaml        # Render.com deployment
└── README.md          # This file
```

## 🎯 How to Use

1. **Enter your text** (initials, name, or message)
2. **Adjust the size** using the slider (10-20mm works best)
3. **Pick a thread color** that matches your thread
4. **Choose stitch type**:
   - **Satin**: Filled letters (looks more professional)
   - **Running**: Outline only (faster, uses less thread)
5. **Click "Generate .PES File"**
6. **Copy to USB** (FAT32 format, root directory)
7. **Load on SE700** and embroider!

## ⚙️ Supported Characters

- **Letters**: A-Z (automatically uppercased)
- **Numbers**: 0-9
- **Punctuation**: . - & ! ? ' : # @
- **Space**: Creates proper spacing between words

## 📏 Size Guidelines

| Size | Best For |
|------|----------|
| 5-8mm | Tiny labels, tags |
| 10-15mm | Initials, monograms ⭐ |
| 15-25mm | Names on clothing |
| 25-40mm | Large displays, towels |

## 🔧 Technical Details

- **File Format**: PES (Brother native format)
- **Stitch Density**: Optimized for SE700
- **Max Characters**: 20 per design
- **Dependencies**: Flask, pyembroidery, gunicorn

## 🐛 Troubleshooting

**SE700 won't read the file?**
- Ensure USB is FAT32 formatted
- Place file in root directory (not in a folder)
- Check filename has no special characters

**Design looks different on machine?**
- Machine preview is simplified
- Actual stitching will look better
- Test on scrap fabric first

**Letters too small/large?**
- Adjust size slider
- 15mm is a good starting point

## 📄 License

MIT License - feel free to use and modify!

## 🙏 Credits

Built with ❤️ for the Brother SE700 embroidery community.

---

**Happy Embroidering! 🧵✨**
