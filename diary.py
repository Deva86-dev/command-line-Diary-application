import os
import logging
from handler import Handler

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

formatter = logging.Formatter('%(levelname)s - %(name)s - %(message)s - %(asctime)s')

file_handler = logging.FileHandler('diary_entries.log')
file_handler.setFormatter(formatter)

logger.addHandler(file_handler)

def create_new_diary(name):
    """Create a new diary for user"""

    file_name = f'{name}.txt'
    if not os.path.exists(file_name):
        
        with open (file_name, 'a') as dummy:
            pass
        logger.info(f'new_diary named {file_name} was created')
        return True
    
    else:
        logger.warning(f'{file_name} already exist')
        return False
    
def open_existing_file(name):
    """Using existing diary"""

    if os.path.exists(name):        
        with open (name, 'a') as dummy:
            pass
        logger.info(f'file named {name} opened')
        return True
    else:
        logger.error(f'{name} not exist')
        return False

def main(file_name):
    """Main functions"""
    file = Handler(file_name)

    while True:
        try:
            ch = int(input('Enter your option:\n1. Enter a thought\n2. Display all thought\n3. Search with key word\n4. quit\n-> '))
            if ch == 1:
                logger.info('User choose to add new thought')
                thought = input('Enter your thought: ')
                file.add_thoughts(thought)
                print('\tNew thought added\n')
                logger.info("New thought added successfully")
            
            elif ch == 2:
                logger.info('User choose to display all thought')
                content = file.display_thoughts()
                print(f"\n{content.strip()}\n")
                logger.info('All thought displayed successfully')
            
            elif ch == 3:
                logger.info('User choose to search by key words')
                key_word = input('Enter the key word: ')
                result = file.search(key_word)

                if result:
                        for i in result:
                            print(f"\t{i}".strip())
                else:
                    print('\tNo result found!\n')
            elif ch == 4:
                print('\tBye Bye!')
                break
            else:
                print('\tInvalid operation!')
        except ValueError:
            print('Use proper integer to perform a function!\n')
            logger.critical(f'User tried to enter a string at main page')
        

try:
    first_page = int(input('1. Create new diary\n2. Use old diary\nEnter your option: '))
    if first_page == 1:
        logger.info('user choose to create a new diary file')
        new_name = input('Enter the name: ')
        if create_new_diary(new_name):
            print('New diary created!\n')
            main(f"{new_name}.txt")
        else:
            print('Diary already exists\n')

    elif first_page == 2:
        logger.info('user choose to use a existing diary file')
        diary_name = input('Enter the diary name: ')
        if open_existing_file(f"{diary_name}.txt"):
            print('Diary opened successfully!\n')
            main(f"{diary_name}.txt")
        else:
            print('The diary did not exist, please create a new diary\n')
    
    else:
        print('Please enter a vaild operation!')

except ValueError:
    print('Use proper integer to perform a function!')
    logger.warning(f'User tried to enter a string at first page')