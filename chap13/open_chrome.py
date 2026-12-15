from selenium import webdriver

browser = webdriver.Chrome()
type(browser)
browser.get("https://inventwithpython.com")
trash = input("Seleniumで開いたブラウザを閉じる場合はEnterキーを押してください")
