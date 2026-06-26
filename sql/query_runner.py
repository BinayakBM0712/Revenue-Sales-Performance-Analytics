import os
import sqlite3
import pandas as pd

def run_queries():
    db_path = os.path.join("data", "processed", "revenue_analytics.db")
    sql_path = os.path.join("sql", "business_questions.sql")
    log_path = os.path.join("sql", "query_outputs.log")
    
    if not os.path.exists(db_path):
        print(f"Error: Database not found at {db_path}")
        return
    if not os.path.exists(sql_path):
        print(f"Error: SQL file not found at {sql_path}")
        return
        
    print(f"Connecting to database: {db_path}")
    conn = sqlite3.connect(db_path)
    
    print(f"Reading SQL queries from: {sql_path}")
    with open(sql_path, 'r', encoding='utf-8') as f:
        sql_content = f.read()
        
    # Split queries by semicolon, keeping track of comments
    # To split correctly, we can split by ";" but must ignore semicolons inside strings or comments.
    # A simple but effective parser for our structured file:
    raw_queries = sql_content.split(';')
    
    queries = []
    current_block = []
    
    for part in raw_queries:
        part_clean = part.strip()
        if not part_clean:
            continue
        queries.append(part_clean)
        
    print(f"Parsed {len(queries)} queries. Starting execution...")
    
    with open(log_path, 'w', encoding='utf-8') as log_file:
        log_file.write("=====================================================================\n")
        log_file.write("SQL QUERY EXECUTION LOG - REVENUE PERFORMANCE ANALYTICS\n")
        log_file.write("=====================================================================\n\n")
        
        success_count = 0
        for idx, q_text in enumerate(queries, 1):
            # Extract query name/comment from the top lines of q_text
            lines = q_text.split('\n')
            query_name = f"Query {idx}"
            for line in lines:
                if line.strip().startswith("-- Query"):
                    query_name = line.strip().replace("--", "").strip()
                    break
                    
            print(f"Running {query_name}...")
            log_file.write(f"--- {query_name} ---\n")
            log_file.write("QUERY:\n")
            log_file.write(q_text + ";\n\n")
            
            try:
                # Read using pandas to format output tables nicely
                df = pd.read_sql_query(q_text, conn)
                log_file.write("RESULT:\n")
                log_file.write(df.to_string(index=False) + "\n")
                log_file.write(f"\nShape: {df.shape[0]} rows, {df.shape[1]} columns\n")
                log_file.write("-" * 80 + "\n\n")
                success_count += 1
            except Exception as e:
                print(f"  Error on Query {idx} ({query_name}): {e}")
                log_file.write("RESULT: ERROR DURING EXECUTION\n")
                log_file.write(f"Error Message: {e}\n")
                log_file.write("-" * 80 + "\n\n")
                
    conn.close()
    print(f"\nQuery execution complete! {success_count}/{len(queries)} queries executed successfully.")
    print(f"Outputs written to: {log_path}")

if __name__ == "__main__":
    run_queries()
