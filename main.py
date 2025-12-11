import requests

def check_sdi_availability(filename: str):
    with open(filename, "r", encoding="utf-8") as file:
        sdi_list = [line.strip() for line in file if line.strip()]

    print(f"Всего адресов: {len(sdi_list)}\n")

    for sdi in sdi_list:
        # Если не указана схема, пробуем HTTPS и HTTP
        urls = [sdi] if sdi.startswith("http") else [f"https://{sdi}", f"http://{sdi}"]

        success = False
        for url in urls:
            try:
                response = requests.get(url, timeout=3)
                if response.status_code < 400:
                    print(f"[✅] Работает: {url} (код {response.status_code})")
                    success = True
                    break
            except requests.RequestException:
                continue

        if not success:
            print(f"[❌] Недоступен: {sdi}")

if __name__ == "__main__":
    check_sdi_availability("sdi_list.txt")
