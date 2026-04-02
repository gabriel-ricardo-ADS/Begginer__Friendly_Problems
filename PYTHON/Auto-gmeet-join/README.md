# Auto Google Meet Joiner

## Description

This project automates joining Google Meet classes using Python and Selenium.
It can automatically turn off microphone/camera, join meetings, monitor participants, and leave when needed.

---

## Installation

```bash
git clone https://github.com/import-sarbottam/Auto-gmeet-join.git
cd Auto-gmeet-join
pip install selenium webdriver-manager schedule python-dotenv
```

---

## Environment Variables

Create a `.env` file in the root directory:

```
EMAIL=your_email@gmail.com
PASSWORD=your_password
```

---

##  How to Use

1. Add your Google Meet links:

```python
class1 = "your_link_here"
```

2. Schedule your classes:

```python
schedule.every().tuesday.at("10:01").do(join_class, class1)
```

3. Run the script:

```bash
python main.py
```

---

## Configuration

* Change participant check interval:

```python
time.sleep(30)
```

* Change minimum participants before leaving:

```python
if int(participants) < 10:
```

---

## Notes

* Google may require CAPTCHA
* Selectors may break if UI changes
* Works best with stable internet connection

---

## Features

* Automated Google login
* Join meetings automatically
* Turn off mic and camera
* Monitor participants
* Auto leave meetings
* Class scheduling system

