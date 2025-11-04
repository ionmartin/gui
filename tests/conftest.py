"""
This module contains shared fixtures.
"""
import os
import sys
import unittest
import pytest
import selenium.webdriver

import json


@pytest.fixture
def config(scope='session'):
  # Read the file
  with open('..'+ os.sep + 'config.json') as config_file:
  # with open('config.json') as config_file:
    config = json.load(config_file)

  # Assert values are acceptable
  assert config['browser'] in ['Firefox', 'Chrome', 'Headless Chrome']
  assert isinstance(config['implicit_wait'], int)
  assert config['implicit_wait'] > 0

  # Return config so it can be used
  return config


BROWSE = ['Firefox', 'Chrome', 'Headless Chrome']

@pytest.fixture(scope='module', autouse=False, params=BROWSE)
def current_browser(request):
  # logger.failtrace(f"The current AFI is {request.param}")
  yield request.param

# @pytest.fixture(params=['Firefox', 'Chrome', 'Headless Chrome'])
@pytest.fixture()
def browser(config):

  # Initialize the WebDriver instance
  if config['browser'] == 'Firefox':
    b = selenium.webdriver.Firefox()
  elif config['browser'] == 'Chrome':
    b = selenium.webdriver.Chrome()
  elif config['browser'] == 'Headless Chrome':
    opts = selenium.webdriver.ChromeOptions()
    opts.add_argument('headless')
    b = selenium.webdriver.Chrome(options=opts)
  else:
    raise Exception(f'Browser "{config["browser"]}" is not supported')

  # Make its calls wait for elements to appear
  b.implicitly_wait(config['implicit_wait'])

  # Return the WebDriver instance for the setup
  yield b

  # if sys.exc_info():
    # b.save_screenshot("failshot_%s.png" % _testMethodName)
  # Quit the WebDriver instance for the cleanup
  b.quit()




@pytest.fixture()
def all_browser(config, current_browser):

  # Initialize the WebDriver instance
  if current_browser == 'Firefox':
    b = selenium.webdriver.Firefox()
  elif current_browser == 'Chrome':
    b = selenium.webdriver.Chrome()
  elif current_browser == 'Headless Chrome':
    opts = selenium.webdriver.ChromeOptions()
    opts.add_argument('headless')
    b = selenium.webdriver.Chrome(options=opts)
  else:
    raise Exception(f'Browser "{config["browser"]}" is not supported')

  # Make its calls wait for elements to appear
  b.implicitly_wait(config['implicit_wait'])

  # Return the WebDriver instance for the setup
  yield b

  # Quit the WebDriver instance for the cleanup
  b.quit()