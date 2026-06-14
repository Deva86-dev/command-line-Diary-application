import string
from datetime import datetime
import logging

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

formatter = logging.Formatter('%(levelname)s - %(name)s - %(message)s - %(asctime)s')

file_handler = logging.FileHandler('handler_class.log')
file_handler.setFormatter(formatter)
logger.addHandler(file_handler)

class Handler:
    def __init__(self, file_name):
        self.file_name = file_name
        logger.info('class_created!')

    def add_thoughts(self, data ):
        """Adding datas"""

        now = datetime.now()
        time_formatter = now.strftime('%d/%m/%Y, %I:%M:%S %p')

        with open(self.file_name, 'a') as my_diary:
            my_diary.write(f'{data} - {time_formatter}\n')
            logger.info('new thoughts added')
            return True

    def display_thoughts(self):
        """Displaying all thoughts"""

        with open(self.file_name, 'r') as my_diary:
                data = my_diary.read()
                logger.info('returned all thoughts')
                return data
        
    def search(self, key_word: str):
        """Searching a specific thought with a key word"""

        key_words = key_word.lower().strip(f" {string.punctuation}").split()
        results = []
        try:
            with open(self.file_name, 'r') as my_diary:
                    data = my_diary.readlines()
                    for line in data:
                         words = line.split()
                         for word in words:
                              current_word = word.lower().strip(f" {string.punctuation}")
                              if current_word in key_words:
                                   results.append(line)
                                   logger.info(f'key word matched for: {results}')
                    return set(results)
                                   
                              
        except FileNotFoundError:
            logger.error('Project encountred file not found error while trying to search for thoughts')
            return False