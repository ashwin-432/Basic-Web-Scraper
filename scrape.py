import requests
from bs4 import BeautifulSoup
import os
from urllib.parse import urljoin, urlparse

def fetch_url(url):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.text, response.url
    except Exception as e:
        print(f"[!] Error fetching URL: {e}")
        return None, None

def list_data_types(soup, base_url):
    data = {
        "title": [soup.title.string if soup.title else "N/A"],
        "meta": [m.get("content") for m in soup.find_all("meta", content=True)],
        "headings": [h.get_text(strip=True) for h in soup.find_all(["h1", "h2", "h3", "h4", "h5", "h6"])],
        "paragraphs": [p.get_text(strip=True) for p in soup.find_all("p")],
        "links": [urljoin(base_url, a.get("href")) for a in soup.find_all("a", href=True)],
        "images": [urljoin(base_url, img.get("src")) for img in soup.find_all("img", src=True)],
        "css": [urljoin(base_url, link.get("href")) for link in soup.find_all("link", rel="stylesheet")],
        "scripts": [urljoin(base_url, script.get("src")) for script in soup.find_all("script", src=True) if script.get("src")],
        "videos": [urljoin(base_url, video.get("src")) for video in soup.find_all("video", src=True) if video.get("src")],
        "iframes": [urljoin(base_url, frame.get("src")) for frame in soup.find_all("iframe", src=True)]
    }
    return data

def save_to_file(data, filename="scraped_data.txt"):
    with open(filename, "w", encoding="utf-8") as f:
        for category, items in data.items():
            f.write(f"\n===== {category.upper()} =====\n")
            for item in items:
                f.write(str(item) + "\n")
    print(f"[+] Data saved to {filename}")

def save_raw_html(html, filename="raw_page.html"):
    with open(filename, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"[+] Raw HTML saved to {filename}")

def download_files(urls, folder="downloads"):
    os.makedirs(folder, exist_ok=True)
    for url in urls:
        try:
            filename = os.path.basename(urlparse(url).path)
            if not filename:  
                filename = "index.html"
            filepath = os.path.join(folder, filename)
            r = requests.get(url, timeout=10)
            with open(filepath, "wb") as f:
                f.write(r.content)
            print(f"[+] Downloaded: {filepath}")
        except Exception as e:
            print(f"[!] Failed to download {url}: {e}")

def custom_scrape(soup):
    tag = input("Enter HTML tag (e.g., div, a, img, table): ").strip()
    attr_type = input("Filter by (class/id/none): ").strip().lower()

    filters = {}
    if attr_type == "class":
        cls = input("Enter class name: ").strip()
        filters["class_"] = cls
    elif attr_type == "id":
        id_val = input("Enter id: ").strip()
        filters["id"] = id_val

    mode = input("Extract (text/attribute): ").strip().lower()
    attr = None
    if mode == "attribute":
        attr = input("Enter attribute name (e.g., href, src, alt): ").strip()

    elements = soup.find_all(tag, **filters)
    print(f"[+] Found {len(elements)} elements.")

    results = []
    for el in elements:
        if mode == "text":
            results.append(el.get_text(strip=True))
        elif mode == "attribute":
            val = el.get(attr)
            if val:
                results.append(val)

    if results:
        filename = f"custom_{tag}_{mode}.txt"
        with open(filename, "w", encoding="utf-8") as f:
            for r in results:
                f.write(r + "\n")
        print(f"[+] Custom scrape saved to {filename}")
    else:
        print("[!] No results found for given filter.")

def scrape_site(url):
    html, base_url = fetch_url(url)
    if not html:
        return None, None

    soup = BeautifulSoup(html, "html.parser")
    data = list_data_types(soup, base_url)

    print("\n Data found in this website:")
    for k, v in data.items():
        print(f"- {k}: {len(v)} items")

    return html, data, soup

def main():
    while True:
        print("\n=== Basic Web Scraper ===")
        url = input("Enter website URL (or 'exit' to quit): ").strip()
        if url.lower() == "exit":
            print("Goodbye ")
            break

        html, data, soup = scrape_site(url)
        if not html:
            continue

        while True:
            print("\nChoose an option:")
            print("1. Save all structured data to file")
            print("2. Download raw HTML")
            print("3. Download images")
            print("4. Download CSS files")
            print("5. Download JS files")
            print("6. Download Videos")
            print("7. Download all assets (images, css, js, videos)")
            print("8. Custom scrape (choose tag/class/id, text/attribute)")
            print("9. Back to main menu")

            choice = input("Enter choice: ")

            if choice == "1":
                save_to_file(data)
            elif choice == "2":
                save_raw_html(html)
            elif choice == "3":
                download_files(data["images"], "images")
            elif choice == "4":
                download_files(data["css"], "css")
            elif choice == "5":
                download_files(data["scripts"], "scripts")
            elif choice == "6":
                download_files(data["videos"], "videos")
            elif choice == "7":
                download_files(data["images"], "images")
                download_files(data["css"], "css")
                download_files(data["scripts"], "scripts")
                download_files(data["videos"], "videos")
            elif choice == "8":
                custom_scrape(soup)
            elif choice == "9":
                break
            else:
                print("Invalid choice!")

if __name__ == "__main__":
    main()
