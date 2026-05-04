from prefect import flow
from src.load_pipeline import run_pipeline

@flow(name="customers_pipeline")
def customers_pipeline():
    run_pipeline()


if __name__ == "__main__":
    customers_pipeline()