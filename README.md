# 🗂️ Desktop Clutter Organizer

> "I hate manually organizing my messy desktop, so I built this."

A Python automation script that intelligently organizes your cluttered desktop files into categorized folders. No more chaos - just clean, organized folders!

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Automation](https://img.shields.io/badge/Type-Automation-orange.svg)

## 🎯 The Problem

Every developer knows the pain:

- Screenshots piling up on the desktop
- Downloaded files scattered everywhere
- Documents, images, and random files creating visual chaos
- Spending precious time manually sorting files

## ✨ The Solution

This script automatically:

- 📁 Scans your desktop (or any folder)
- 🏷️ Categorizes files by type (Images, Documents, Videos, Music, Archives, Code, etc.)
- 📦 Moves files into organized folders
- 📊 Generates a detailed report of what was organized
- 🔄 Supports dry-run mode to preview changes
- ⏰ Can be scheduled to run automatically

## 🚀 Features

| Feature                  | Description                                   |
| ------------------------ | --------------------------------------------- |
| **Smart Categorization** | 15+ file categories with 100+ file extensions |
| **Dry Run Mode**         | Preview changes before executing              |
| **Detailed Logging**     | Complete audit trail of all operations        |
| **Custom Rules**         | Define your own categorization rules          |
| **Undo Support**         | Generates undo script for each operation      |
| **Schedule Support**     | Can be scheduled via Windows Task Scheduler   |
| **Safe Operation**       | Never overwrites existing files               |

## 📦 Installation

```bash
# Clone the repository
git clone https://github.com/Goldmauler/RAG-practice-.git
cd RAG-practice-

# Install dependencies (optional, for enhanced features)
pip install -r requirements.txt
```

## 🎮 Usage

### Basic Usage

```bash
# Organize your desktop
python organize.py

# Organize a specific folder
python organize.py --path "C:\Users\YourName\Downloads"

# Preview changes without moving files (dry run)
python organize.py --dry-run

# Verbose output
python organize.py --verbose
```

### Advanced Usage

```bash
# Use custom configuration
python organize.py --config custom_rules.json

# Generate undo script
python organize.py --generate-undo

# Organize and show statistics
python organize.py --stats
```

## 📂 Default Categories

| Category       | Extensions                                                    |
| -------------- | ------------------------------------------------------------- |
| 📷 Images      | .jpg, .jpeg, .png, .gif, .bmp, .svg, .webp, .ico, .tiff       |
| 📄 Documents   | .pdf, .doc, .docx, .txt, .rtf, .odt, .xls, .xlsx, .ppt, .pptx |
| 🎵 Music       | .mp3, .wav, .flac, .aac, .ogg, .wma, .m4a                     |
| 🎬 Videos      | .mp4, .avi, .mkv, .mov, .wmv, .flv, .webm                     |
| 📦 Archives    | .zip, .rar, .7z, .tar, .gz, .bz2                              |
| 💻 Code        | .py, .js, .html, .css, .java, .cpp, .c, .h, .json, .xml       |
| 📊 Data        | .csv, .sql, .db, .sqlite, .json, .xml                         |
| 🎨 Design      | .psd, .ai, .sketch, .fig, .xd                                 |
| 📝 Scripts     | .bat, .sh, .ps1, .cmd                                         |
| 🔧 Executables | .exe, .msi, .app                                              |
| 📚 eBooks      | .epub, .mobi, .azw, .pdf                                      |
| 🔤 Fonts       | .ttf, .otf, .woff, .woff2                                     |
| 🗃️ Others      | Everything else                                               |

## ⚙️ Configuration

Create a `config.json` file to customize behavior:

```json
{
  "target_path": "C:\\Users\\YourName\\Desktop",
  "create_date_folders": true,
  "ignore_patterns": ["*.tmp", "desktop.ini"],
  "custom_categories": {
    "Work": [".docx", ".xlsx", ".pptx"],
    "Personal": [".jpg", ".png"]
  }
}
```

## 📊 Sample Output

```
🗂️ Desktop Clutter Organizer
============================

Scanning: C:\Users\vimal\Desktop
Found 47 files to organize

[DRY RUN MODE - No files will be moved]

📷 Images (12 files)
  → screenshot_2024.png
  → vacation_photo.jpg
  → logo.svg
  ...

📄 Documents (8 files)
  → report.pdf
  → notes.txt
  ...

💻 Code (15 files)
  → script.py
  → index.html
  ...

📦 Archives (5 files)
  → backup.zip
  ...

📊 Summary
----------
Total files processed: 47
Categories created: 5
Time taken: 0.23 seconds

✅ Organization complete!
```

## 🛠️ How Kiro Accelerated Development

This project was developed with the assistance of **Kiro AI**, which helped:

1. **Rapid Prototyping**: Generated the initial file categorization logic
2. **Error Handling**: Suggested comprehensive error handling patterns
3. **Code Organization**: Recommended best practices for project structure
4. **Documentation**: Assisted in creating comprehensive README and docstrings
5. **Testing**: Helped generate test cases for edge scenarios

## 📁 Project Structure

```
RAG-practice-/
├── .kiro/                  # Kiro AI configuration
│   └── settings.json
├── organize.py             # Main script
├── config.json             # Configuration file
├── requirements.txt        # Python dependencies
├── README.md              # This file
├── LICENSE                # MIT License
└── tests/                 # Test files
    └── test_organize.py
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**Vimal** - [GitHub](https://github.com/Goldmauler)

---

_Built with ❤️ for the AI for Bharat Week 2: Lazy Automation Challenge_
