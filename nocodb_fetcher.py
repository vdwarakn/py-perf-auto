from nocodb import NocoDB

class NocoDBTableFetcher:
    def __init__(self, base_url: str, api_key: str, project_id: str, table_title: str):
        self.noco = NocoDB(url=base_url, api_key=api_key)
        self.base = self.noco.get_base(project_id)
        self.table = self.base.get_table_by_title(table_title)

    def fetch_records(self, limit=None, offset=0):
        records = []
        count = 0

        for record in self.table.get_records():
            if offset and count < offset:
                count += 1
                continue
            records.append(record.data)
            count += 1
            if limit and len(records) >= limit:
                break

        return records

    def fetch_records_json(self, limit=None, offset=0):
        import json
        records = self.fetch_records(limit, offset)
        return [json.dumps(record, indent=2) for record in records]
