import os
os.environ["PGCLIENTENCODING"] = "UTF8"

import psycopg2

print("🧪 Teste na porta 5433\n")

try:
    conn = psycopg2.connect(
        database="blogcrud",
        user="blogcrud",
        password="blogcrud",
        host="localhost",
        port=5433,  
    )
    
    print("✅ CONEXÃO FUNCIONOU!\n")
    
    cursor = conn.cursor()
    cursor.execute("SELECT version();")
    print(f"🐘 PostgreSQL: {cursor.fetchone()[0][:60]}...")
    
    conn.close()
    
    print("\n🎉 PROBLEMA RESOLVIDO!")
    
except Exception as e:
    print(f"❌ ERRO: {e}")