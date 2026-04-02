from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import time
import schedule
import os

load_dotenv()

opt = Options()
opt.add_argument('--disable-blink-features=AutomationControlled')
opt.add_argument('--start-maximized')
# 0 is off, 1 is on
opt.add_experimental_option("prefs", {
  
    "profile.default_content_setting_values.media_stream_mic": 1,
    "profile.default_content_setting_values.media_stream_camera": 1,
    "profile.default_content_setting_values.geolocation": 0,
    "profile.default_content_setting_values.notifications": 1
})

service = Service(ChromeDriverManager().install())
browser = webdriver.Chrome(service=service, options=opt)

wait = WebDriverWait(browser, 15)

def google_login(mail_address, password):
    if not mail_address or not password:
        raise ValueError("EMAIL or PASSWORD not defined in .env")

    browser.get('https://accounts.google.com/ServiceLogin')

    wait.until(EC.visibility_of_element_located((By.ID, "identifierId"))).send_keys(mail_address)
    wait.until(EC.element_to_be_clickable((By.ID, "identifierNext"))).click()

    wait.until(EC.visibility_of_element_located((By.XPATH, '//input[@type="password"]'))).send_keys(password)
    wait.until(EC.element_to_be_clickable((By.ID, "passwordNext"))).click()

def turnoff():

    time.sleep(2) #mic

    try:
        browser.find_element(By.CSS_SELECTOR, 'div[aria-label*="microphone"]').click()
    except Exception as e:
        print("Mic ERROR: ", e)

    try: #camera
        browser.find_element(By.CSS_SELECTOR, 'div[aria-label*="camera"]').click()
    except Exception as e:
        print("Camera ERROR: ", e)  


def join():
    time.sleep(5)
    try:
        wait.until(EC.element_to_be_clickable((By.XPATH, '//span[text()="Join now"]'))).click()
    except Exception as e:
        print("Join ERROR: ", e)

def leave():
    try:
        wait.until(EC.element_to_be_clickable(
            (By.CSS_SELECTOR, 'button[aria-label*="Leave"]')
        )).click()
    except Exception as e:
        print("Leave error:", e)

def get_participants():
    time.sleep(30)

    while True:
        try:
            participants = browser.find_element(By.CSS_SELECTOR, "div.uGOf1d").text
            print("Participants:", participants)

            if participants.isdigit() and int(participants) < 10:  # 🔥 VALIDAÇÃO
                leave()
                break

        except Exception as e:
            print("Participant error:", e)

        time.sleep(60)

def join_class(link): #generic function to join any class
    browser.get(link)
    turnoff()
    join()
    get_participants()

# Class links here
class1 = "link1"
class2 = "link2"
class3 = "link3"
class4 = "link4"
class5 = "link5"
lab1 = "link6"
lab2 = "link7"
lab3 = "link8"
lab4 = "link9"

email = os.getenv("EMAIL")
password = os.getenv("PASSWORD")

google_login(email, password) 


schedule.every().tuesday.at("10:01").do(join_class, class1)
schedule.every().tuesday.at("11:01").do(join_class, class2)
schedule.every().tuesday.at("12:01").do(join_class, class3)
schedule.every().tuesday.at("15:05").do(join_class, lab1)

schedule.every().wednesday.at("10:01").do(join_class, class4)
schedule.every().wednesday.at("11:01").do(join_class, class5)
schedule.every().wednesday.at("12:01").do(join_class, class3)
schedule.every().wednesday.at("15:05").do(join_class, lab2)

schedule.every().thursday.at("10:01").do(join_class, class1)
schedule.every().thursday.at("11:01").do(join_class, class5)
schedule.every().thursday.at("12:01").do(join_class, class4)
schedule.every().thursday.at("15:05").do(join_class, lab3)

schedule.every().friday.at("10:01").do(join_class, class1)
schedule.every().friday.at("11:01").do(join_class, class2)
schedule.every().friday.at("12:01").do(join_class, class3)
schedule.every().friday.at("15:05").do(join_class, lab4)

schedule.every().saturday.at("11:01").do(join_class, class4)
schedule.every().saturday.at("12:01").do(join_class, class2)

while(True):
    schedule.run_pending()
    time.sleep(1)