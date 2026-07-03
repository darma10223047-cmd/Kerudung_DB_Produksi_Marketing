from fastapi import FastAPI
import psycopg2

app = FastAPI()

# Konfigurasi koneksi
DB_CONFIG = {
    "user": "postgres",
    "password": "password123"
}

def get_db_connection(db_name, host):
    return psycopg2.connect(
        dbname=db_name, 
        user=DB_CONFIG["user"], 
        password=DB_CONFIG["password"], 
        host=host
    )

# 1. API untuk Marketing (Melihat Stok Produksi)
@app.get("/api/v1/marketing/cek-stok")
def cek_stok():
    conn = get_db_connection("produksi_db", "db_produksi")
    cur = conn.cursor()
    cur.execute("SELECT * FROM stok_kerudung")
    data = cur.fetchall()
    cur.close()
    conn.close()
    return {"data_stok_produksi": data}

# 2. API untuk Marketing (Melihat Pesanan Sendiri)
@app.get("/api/v1/marketing/pesanan")
def get_pesanan():
    conn = get_db_connection("marketing_db", "db_marketing")
    cur = conn.cursor()
    cur.execute("SELECT * FROM pesanan_pelanggan")
    data = cur.fetchall()
    cur.close()
    conn.close()
    return {"data_pesanan": data}

# 3. API untuk Admin (Melihat Semua Data)
@app.get("/api/v1/admin/dashboard")
def get_admin_dashboard():
    # Admin bisa menarik data dari dua database berbeda
    conn_prod = get_db_connection("produksi_db", "db_produksi")
    conn_mark = get_db_connection("marketing_db", "db_marketing")
    
    cur_p = conn_prod.cursor()
    cur_m = conn_mark.cursor()
    
    cur_p.execute("SELECT * FROM stok_kerudung")
    cur_m.execute("SELECT * FROM pesanan_pelanggan")
    
    result = {
        "stok": cur_p.fetchall(),
        "pesanan": cur_m.fetchall()
    }
    
    cur_p.close()
    conn_prod.close()
    cur_m.close()
    conn_mark.close()
    
    return {"admin_summary": result}