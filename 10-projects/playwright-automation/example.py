from playwright.sync_api import sync_playwright


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)  # headless=True로 바꾸면 창 없이 실행
        page = browser.new_page()

        page.goto("https://playwright.dev")
        print(f"제목: {page.title()}")

        # 스크린샷 저장
        page.screenshot(path="screenshot.png")
        print("스크린샷 저장 완료: screenshot.png")

        browser.close()


if __name__ == "__main__":
    main()
