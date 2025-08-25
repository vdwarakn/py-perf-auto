from nocodb_config import NocoDBConfig
from nocodb_fetcher import NocoDBTableFetcher
from env_loader import JsonEnvLoader
from env_detector import EnvRuntimeDetector
from gpu_detector import GpuDetector

if __name__ == "__main__":
    # Load NocoDB config
    config = NocoDBConfig("nocodb_config.ini")
    print(config)

    # Fetch records from NocoDB
    fetcher = NocoDBTableFetcher(
        base_url=config.base_url,
        api_key=config.api_key,
        project_id=config.project_id,
        table_title=config.table_title
    )

    json_records = fetcher.fetch_records_json(limit=5)
    for rec in json_records:
        print(rec)

    # Detect environment runtime
    runtime = EnvRuntimeDetector.detect()
    print(f"Detected runtime: {runtime}")

    # Detect GPU type
    gpu_type = GpuDetector.detect()
    print(f"Detected GPU type: {gpu_type}")

    # Example of loading environment from JSON
    loader = JsonEnvLoader("config.json")
    loader.load()
    print("Loaded environment variables:")
    print(loader.all())
