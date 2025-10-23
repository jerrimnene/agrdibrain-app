import requests, bs4
def scrape_zim_agriculture():
    r = requests.get("https://www.moa.gov.zw/")
    soup = bs4.BeautifulSoup(r.text, "html.parser")
    titles = [a.text for a in soup.select("a") if "agri" in a.text.lower()]
    return titles
