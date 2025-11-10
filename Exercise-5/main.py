import os 
import psycopg2 
import pandas as pd 


def main(): 
    host = "postgres"      
    database = "postgres"
    user = "postgres"
    pas = "postgres"

    conn = psycopg2.connect(host=host, database=database, user=user, password=pas) 
    cur = conn.cursor() 

    BASE_DIR = os.path.dirname(__file__) 
    DATA_DIR = os.path.join(BASE_DIR, "data") 

    SCHEMA_PATH = os.path.join(BASE_DIR, "schema.sql") 
    with open(SCHEMA_PATH, "r") as f: sql_script = f.read() 
    cur.execute(sql_script) 
    conn.commit() 

    print("Tables created successfully.") 

    for file_name in os.listdir(DATA_DIR): 
        if file_name.endswith(".csv"): table_name = os.path.splitext(file_name)[0] 
        csv_path = os.path.join(DATA_DIR, file_name) 
        print(f"\nLoading file: {file_name} → Table: {table_name}") 

        df = pd.read_csv(csv_path) 

        for _, row in df.iterrows(): 
            columns = ','.join(df.columns) 
            placeholders = ','.join(['%s'] * len(df.columns)) 
            insert_query = f"INSERT INTO {table_name} ({columns}) VALUES ({placeholders})" 
            cur.execute(insert_query, tuple(row)) 
            conn.commit() 
            print(f"Data inserted into {table_name}") 
            cur.close() 
            conn.close() 
            print("\n All CSV files successfully loaded into PostgreSQL!") 
    
    if __name__ == "__main__": 
        main()