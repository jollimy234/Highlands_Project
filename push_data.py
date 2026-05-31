import csv
import pyodbc

# Cấu hình kết nối SQL Server tự động qua Windows
conn_str = (
    "Driver={ODBC Driver 17 for SQL Server};"
    "Server=localhost;"
    "Database=HighlandsDN;"
    "Trusted_Connection=yes;"
)

try:
    conn = pyodbc.connect(conn_str)
    cursor = conn.cursor()
    print("-> Da ket noi den SQL Server thanh cong!")

    
    with open("ViTriDeXuat_Big.csv", mode="r", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader) 
        for row in reader:
            
            cursor.execute("INSERT INTO ViTriDeXuat (ten_vi_tri, vi_do, kinh_do, dan_cu, tien_ich) VALUES (?, ?, ?, ?, ?)", row[1:])

    
    with open("DoiThu_Big.csv", mode="r", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader) 
        for row in reader:
            
            cursor.execute("INSERT INTO DoiThu (ten_doi_thu, vi_do, kinh_do) VALUES (?, ?, ?)", row[1:])

    conn.commit()
    print("-> CHÚC MỪNG: Da nap tat ca 40 du lieu moi vao he thong!")

except Exception as e:
    print("Co loi khi day du lieu vao SQL:", e)
finally:
    if 'conn' in locals():
        conn.close()