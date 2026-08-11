import requests
from selenium import webdriver
from datetime import datetime, timedelta

def takeData():
    options = webdriver.FirefoxOptions()
    options.add_argument("--disable-extensions")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox") # linux only
    options.add_argument("--headless")
    driver = webdriver.Firefox(options=options)

    url = "https://www.vitalclimbinggym.com/brooklyn"
    driver.get(url)

    numpeople = driver.find_element_by_id(id_='currocc')
    print(driver.page_source)
    numpeople = int(numpeople.text)

    now = datetime.now()
    realtime = (now - timedelta(hours=4))
    time_string = realtime.strftime("%-I:%M%p %b %-d")
    driver.close()
    return (time_string, numpeople)

def updatePlot():
    dates = []
    num_people = []
    with open("datafile.csv", "r") as f:
        lines = f.readlines()[-672:]#-672
        for line in lines:
            splt = line.split(", ")
            dates.append(splt[0])
            num_people.append(int(splt[1].strip()))
    with open("data.js", "w") as f:
        f.write("var dates = {}\nvar num_people = {}".format(dates, num_people))

def updateData():
    new_dp = takeData()
    with open("datafile.csv", "a") as f:
        f.write("{}, {}\n".format(new_dp[0], new_dp[1]))

updateData()
updatePlot()
