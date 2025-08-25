import configparser

class NocoDBConfig:
    def __init__(self, ini_path: str):
        self.config = configparser.ConfigParser()
        self.config.read(ini_path)

        self.base_url = self.config.get('nocodb', 'base_url')
        self.api_key = self.config.get('nocodb', 'api_key')
        self.project_id = self.config.get('nocodb', 'project_id')
        self.table_title = self.config.get('nocodb', 'table_title')

    def __repr__(self):
        return (
            f"NocoDBConfig(base_url={self.base_url}, "
            f"api_key=***hidden***, project_id={self.project_id}, "
            f"table_title={self.table_title})"
        )
