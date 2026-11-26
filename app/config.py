import os
from dotenv import load_dotenv
load_dotenv()
class Config:
    def get_db_config(self):
        return dict(host=os.getenv('DB_HOST','localhost'), port=int(os.getenv('DB_PORT','5432')), dbname=os.getenv('DB_NAME','library_db'), user=os.getenv('DB_USER','postgres'), password=os.getenv('DB_PASSWORD'))
config=Config()
