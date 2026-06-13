import mysql.connector
import logging
from typing import Logger


class IntelMessagesDAL:
    VALID_CLASSIFICATIONS = (
        'unclassified', 'confidential',
        'secret', 'top_secret'
          )
    
    def __init__(
            self, 
            host: str, 
            user: str, 
            password: str, 
            database: str, 
            logger: Logger
            ):
        self.connection = self.get_conn()
        self.logger = logger
        self.host = host
        self.user = user
        self.password = password
        self.database = database
        

    def get_conn(self):
        return mysql.connector.connect(
            host=self.host, user=self.user, password=self.password,
            database=self.database
        )
        


    def setup(self) -> None:
        pass


    def get_schema(self) -> list[dict]:
        pass


    def get_all(self) -> list[dict]:
        pass


    def get_by_id(self, message_id: int) -> dict | None:
        pass


    def create(self, unit: str, classification: str, content: str, source: str | None) -> int:
        pass


    def update(self, message_id: int, data: dict) -> bool:
        pass


    def delete(self, message_id: int) -> bool:
        pass


    def get_by_unit(self, unit: str) -> list[dict]:
        pass


    def get_by_classification(self, classification: str) -> list[dict]:
        pass


    def get_by_unit_and_classification(self, unit: str, classification: str) -> list[dict]:
        pass


    
    def get_distinct_units(self) -> list[str]:
        pass


    def search_content(self, term: str) -> list[dict]:
        pass


    def get_missing_source(self) -> list[dict]:
        pass


    def close(self) -> None:
        pass

