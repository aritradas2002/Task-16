# This is a sample Python script.

# File Name: test_population_counter.py

import time
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By


# Page Object Model (POM)
class PopulationPage:

    def __init__(self, driver):
        self.driver = driver

        # XPath for population count
        self.population_count_xpath = "//div[@class='maincounter-number']/span"

    def open_url(self):
        self.driver.get("https://www.theworldcounts.com/challenges/planet-earth/state-of-the-planet/world-population-clock-live")

    def get_population_count(self):
        return self.driver.find_element(
            By.XPATH,
            self.population_count_xpath
        ).text


# Pytest Test Case
@pytest.fixture
def setup():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()


def test_population_counter(setup):

    driver = setup

    page = PopulationPage(driver)
    page.open_url()

    print("\nFetching Population Count...")
    print("Press CTRL + C to stop.\n")

    try:
        while True:
            population = page.get_population_count()

            print(f"Current Population: {population}")

            time.sleep(1)

    except KeyboardInterrupt:
        print("\nProgram stopped by user.")
