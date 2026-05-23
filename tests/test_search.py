from time import sleep
from pages.search import BookFlight
from config.env import ConfigReader

def test_search(setup_and_teardown):
    driver = setup_and_teardown
    book = BookFlight(driver)

    config = ConfigReader.read_config()
    env = config['qa']
    FROM_PLACE = env['from_place']
    TO_PLACE = env['to_place']

    book.click_from()
    sleep(2)
    book.from_place_text(FROM_PLACE)
    sleep(2)
    book.select_from()
    sleep(3)
    book.to_place_text(TO_PLACE)
    sleep(3)
    book.select_to()
    sleep(2)
    book.click_return_date()
    sleep(2)
    book.select_return_date()
    sleep(2)
    book.special_offer_student()
    sleep(2)
    book.click_search()

    assert driver.current_url is not None