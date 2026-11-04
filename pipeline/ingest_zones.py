import pandas as pd
import click
from sqlalchemy import create_engine

@click.command()
@click.option('--pg-user', default='root')
@click.option('--pg-pass', default='root')
@click.option('--pg-host', default='localhost')
@click.option('--pg-port', default=5432, type=int)
@click.option('--pg-db', default='ny_taxi')
@click.option('--target-table', default='zones')
def run(pg_user, pg_pass, pg_host, pg_port, pg_db, target_table):
    """
    Ingest zones data from a CSV file into a PostgreSQL database.
    """
    url = f'postgresql://{pg_user}:{pg_pass}@{pg_host}:{pg_port}/{pg_db}'
    engine = create_engine(url)
    df = pd.read_csv('https://d37ci6vzurychx.cloudfront.net/misc/taxi_zone_lookup.csv')
    df.to_sql(name=target_table, con=engine, if_exists='replace', index=False)

if __name__ == '__main__':
    run()