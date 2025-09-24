<xaiArtifact artifact_id="f2de4855-e9c1-4773-8358-dc8b0f16e60e" artifact_version_id="3d3284a2-91d0-4190-8333-ce9b68c0cfc7" title="README.md" contentType="text/markdown">

# Basic Web Scraper

![Python](https://img.shields.io/badge/Python-3.7%2B-blue)  ![GitHub repo size](https://img.shields.io/github/repo-size/ashwin-432/Basic-Web-Scraper)

A Python-based interactive tool designed to extract structured data, download website assets (images, CSS, JS, videos), and perform custom web scraping by HTML tag, class, or ID. This project is perfect for developers, data enthusiasts, and anyone looking to scrape and analyze web content efficiently.

## Table of Contents

- [Features](#features)
- [Installation](#installation)
- [Usage](#usage)
- [Dependencies](#dependencies)
- [How It Works](#how-it-works)
- [Contributing](#contributing)
- [Contact](#contact)

## Features

- **Structured Data Extraction**: Extract titles, meta tags, headings, paragraphs, links, and more.
- **Asset Downloading**: Download images, CSS, JavaScript, and video files from a website.
- **Custom Scraping**: Scrape specific HTML elements by tag, class, or ID, with options to extract text or attributes.
- **Interactive CLI**: User-friendly command-line interface for flexible scraping tasks.
- **Error Handling**: Robust handling of network errors and invalid inputs.
- **File Output**: Save scraped data and raw HTML to organized files for further analysis.

## Installation

1. **Clone the Repository**:
   ```bash
   git clone https://github.com/ashwin-432/Basic-Web-Scraper.git
   cd Basic-Web-Scraper
   ```

2. **Set Up a Virtual Environment** (optional but recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. **Run the Script**:
   ```bash
   python scraper.py
   ```

2. **Follow the Prompts**:
   - Enter a website URL (e.g., `https://example.com`) or type `exit` to quit.
   - Choose from options to:
     - Save structured data to a file.
     - Download raw HTML or assets (images, CSS, JS, videos).
     - Perform custom scraping by specifying tags, classes, or IDs.

3. **Example Workflow**:
   - Input a URL.
   - View the count of extracted elements (e.g., links, images).
   - Select an option (e.g., "3" to download images or "8" for custom scraping).
   - Results are saved to files in the project directory (e.g., `scraped_data.txt`, `downloads/` folder).

## Dependencies

- Python 3.7+
- Libraries (listed in `requirements.txt`):
  - `requests` - For making HTTP requests.
  - `beautifulsoup4` - For parsing HTML content.
  - `urllib.parse` - For handling URLs.

Install dependencies using:
```bash
pip install requests beautifulsoup4
```

## How It Works

1. **URL Fetching**: The script uses `requests` to fetch the HTML content of a provided URL.
2. **Parsing**: `BeautifulSoup` parses the HTML to extract structured data (e.g., titles, links, images).
3. **Asset Downloading**: Files like images, CSS, JS, and videos are downloaded to a `downloads/` folder.
4. **Custom Scraping**: Users can specify an HTML tag, filter by class or ID, and extract either text or attributes (e.g., `href`, `src`).
5. **Output**: Data is saved to text files, and assets are organized in subfolders.

### Example Output
For a URL like `https://example.com`:
- **Structured Data** (`scraped_data.txt`):
  ```
  ===== TITLE =====
  Example Domain
  ===== HEADINGS =====
  Welcome to Example
  ===== LINKS =====
  https://example.com/more-info
  ...
  ```
- **Downloaded Assets**: Images saved in `downloads/images/`, CSS in `downloads/css/`, etc.

## Contributing

Contributions are welcome! To contribute:

1. Fork the repository.
2. Create a new branch (`git checkout -b feature-branch`).
3. Make your changes and commit (`git commit -m "Add feature"`).
4. Push to your branch (`git push origin feature-branch`).
5. Open a Pull Request.

Please ensure your code follows the project's style and includes appropriate tests.
## Contact

For questions or suggestions, reach out via:
- GitHub: [ashwin-432](https://github.com/ashwin-432)
- Issues: [File an issue](https://github.com/ashwin-432/Basic-Web-Scraper/issues)

---

Happy scraping! 🚀

</xaiArtifact>
