import requests
from bs4 import BeautifulSoup
import time
import random

# 📰 Các chuyên mục bạn muốn crawl (bạn có thể thêm bớt)
CATEGORIES = {
    "Thế giới": "https://vnexpress.net/the-gioi",
    "Kinh doanh": "https://vnexpress.net/kinh-doanh",
    "Giáo dục": "https://vnexpress.net/giao-duc",
    "Giải trí": "https://vnexpress.net/giai-tri",
    "Thể thao": "https://vnexpress.net/the-thao",
    "Sức khỏe": "https://vnexpress.net/suc-khoe",
    "Pháp luật": "https://vnexpress.net/phap-luat",
}

def get_article_links(category_url):
    """Lấy danh sách link bài viết từ 1 chuyên mục."""
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(category_url, headers=headers)
    urls = []

    if response.status_code == 200:
        soup = BeautifulSoup(response.content, "html.parser")
        titles = soup.find_all("h3", class_="title-news")

        for title in titles:
            a_tag = title.find("a")
            if a_tag and "href" in a_tag.attrs:
                link = a_tag["href"]
                if not link.startswith("http"):
                    link = "https://vnexpress.net" + link
                urls.append(link)
    else:
        print(f"❌ Lỗi khi tải trang: {category_url}")

    return urls

def crawl_all_categories():
    """Crawl toàn bộ chuyên mục trong danh sách CATEGORIES."""
    all_urls = []

    for category_name, category_url in CATEGORIES.items():
        print(f"📰 Đang crawl chuyên mục: {category_name}")
        links = get_article_links(category_url)
        print(f"  → Lấy được {len(links)} link bài viết.")
        all_urls.extend(links)
        time.sleep(random.uniform(1, 2))

    # Xóa trùng lặp
    unique_urls = list(set(all_urls))

    # Lưu ra file urls.py
    with open("urls.py", "w", encoding="utf-8") as f:
        f.write("urls = [\n")
        for link in unique_urls:
            f.write(f'    "{link}",\n')
        f.write("]\n")

    print(f"\n✅ Đã lưu {len(unique_urls)} đường link vào file urls.py")

if __name__ == "__main__":
    crawl_all_categories()