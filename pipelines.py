# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter
import mysql.connector

class QuotesPipeline:
    def __init__(self):
        self.create_connection()
        self.create_table()

    def create_connection(self):
        self.conn=mysql.connector.connect(
            host="localhost",
            user="root",
            password="actowiz",
            database="quotestoscrape_db"
        )
        self.curr=self.conn.cursor()

    def create_table(self):
        self.curr.execute("""
            CREATE TABLE IF NOT EXISTS quotes (
            id int AUTO_INCREMENT primary key,
            quote TEXT,
            author TEXT,
            tag TEXT)
        """)

    def process_item(self, items, spider):
        self.insert_into_db(items)
        return items

    def insert_into_db(self,items):
        self.curr.execute("""insert into quotes (quote,author,tag) values(%s,%s,%s)""",(
            items['quote'],
            items['author'],
            items['tag']
        ))
        self.conn.commit()
