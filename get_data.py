import csv

# 1. Danh sách mở rộng 20 vị trí đề xuất (Highlands Coffee) tại Nha Trang
data_vi_tri_de_xuat = [
    {"id": 1, "ten_vi_tri": "Highlands Coffee Thong Nhat", "vi_do": "12.2532", "kinh_do": "109.1912", "dan_cu": 12000, "tien_ich": 10},
    {"id": 2, "ten_vi_tri": "Highlands Coffee Vincom Le Thanh Ton", "vi_do": "12.2494", "kinh_do": "109.1919", "dan_cu": 15000, "tien_ich": 14},
    {"id": 3, "ten_vi_tri": "Highlands Coffee Tran Phu", "vi_do": "12.2415", "kinh_do": "109.1961", "dan_cu": 9000, "tien_ich": 8},
    {"id": 4, "ten_vi_tri": "Highlands Coffee Big C Nha Trang", "vi_do": "12.2522", "kinh_do": "109.1764", "dan_cu": 11000, "tien_ich": 7},
    {"id": 5, "ten_vi_tri": "Highlands Coffee Vien Dong", "vi_do": "12.2435", "kinh_do": "109.1954", "dan_cu": 8500, "tien_ich": 9},
    {"id": 6, "ten_vi_tri": "Highlands Coffee Nha Trang Center", "vi_do": "12.2544", "kinh_do": "109.1946", "dan_cu": 14000, "tien_ich": 12},
    {"id": 7, "ten_vi_tri": "Highlands Coffee Muong Thanh Vien Trieu", "vi_do": "12.2718", "kinh_do": "109.2024", "dan_cu": 22000, "tien_ich": 11},
    {"id": 8, "ten_vi_tri": "Highlands Coffee Lotte Mart Nha Trang", "vi_do": "12.2520", "kinh_do": "109.1804", "dan_cu": 13000, "tien_ich": 8},
    {"id": 9, "ten_vi_tri": "Highlands Coffee Gold Coast", "vi_do": "12.2499", "kinh_do": "109.1923", "dan_cu": 16000, "tien_ich": 15},
    {"id": 10, "ten_vi_tri": "Highlands Coffee Nguyen Chanh", "vi_do": "12.2438", "kinh_do": "109.1942", "dan_cu": 7000, "tien_ich": 6},
    {"id": 11, "ten_vi_tri": "Highlands Coffee Le Hong Phong", "vi_do": "12.2422", "kinh_do": "109.1755", "dan_cu": 9500, "tien_ich": 5},
    {"id": 12, "ten_vi_tri": "Highlands Coffee Thap Ba", "vi_do": "12.2685", "kinh_do": "109.1982", "dan_cu": 10500, "tien_ich": 7},
    {"id": 13, "ten_vi_tri": "Highlands Coffee To Hien Thanh", "vi_do": "12.2441", "kinh_do": "109.1911", "dan_cu": 8000, "tien_ich": 9},
    {"id": 14, "ten_vi_tri": "Highlands Coffee Van Don", "vi_do": "12.2468", "kinh_do": "109.1823", "dan_cu": 8800, "tien_ich": 4},
    {"id": 15, "ten_vi_tri": "Highlands Coffee 23 Thang 10", "vi_do": "12.2511", "kinh_do": "109.1685", "dan_cu": 11500, "tien_ich": 6},
    {"id": 16, "ten_vi_tri": "Highlands Coffee Hon Chong", "vi_do": "12.2702", "kinh_do": "109.2001", "dan_cu": 18000, "tien_ich": 10},
    {"id": 17, "ten_vi_tri": "Highlands Coffee Thai Nguyen", "vi_do": "12.2492", "kinh_do": "109.1852", "dan_cu": 12500, "tien_ich": 8},
    {"id": 18, "ten_vi_tri": "Highlands Coffee Da Tuong", "vi_do": "12.2215", "kinh_do": "109.1951", "dan_cu": 9000, "tien_ich": 5},
    {"id": 19, "ten_vi_tri": "Highlands Coffee Vinh Hai", "vi_do": "12.2812", "kinh_do": "109.1948", "dan_cu": 14000, "tien_ich": 6},
    {"id": 20, "ten_vi_tri": "Highlands Coffee Phuoc Long", "vi_do": "12.2185", "kinh_do": "109.1820", "dan_cu": 10000, "tien_ich": 4}
]

# 2. Danh sách mở rộng 20 vị trí đối thủ cạnh tranh tại Nha Trang
data_doi_thu = [
    {"id": 1, "ten_doi_thu": "Phuc Long Tran Phu", "vi_do": "12.2512", "kinh_do": "109.1951"},
    {"id": 2, "ten_doi_thu": "Starbucks Vincom Tran Phu", "vi_do": "12.2458", "kinh_do": "109.1958"},
    {"id": 3, "ten_doi_thu": "The Coffee House Yersin", "vi_do": "12.2498", "kinh_do": "109.1885"},
    {"id": 4, "ten_doi_thu": "Trung Nguyen Legend Ly Tu Trong", "vi_do": "12.2489", "kinh_do": "109.1934"},
    {"id": 5, "ten_doi_thu": "Koi The Nha Trang", "vi_do": "12.2472", "kinh_do": "109.1941"},
    {"id": 6, "ten_doi_thu": "Cong Ca Phe Nguyen Thien Thuat", "vi_do": "12.2401", "kinh_do": "109.1945"},
    {"id": 7, "ten_doi_thu": "Phuc Long Lotte Mart", "vi_do": "12.2521", "kinh_do": "109.1802"},
    {"id": 8, "ten_doi_thu": "Starbucks Nha Trang Center", "vi_do": "12.2541", "kinh_do": "109.1949"},
    {"id": 9, "ten_doi_thu": "The Coffee House Ngo Gia Tu", "vi_do": "12.2431", "kinh_do": "109.1865"},
    {"id": 10, "ten_doi_thu": "Milano Coffee Le Hong Phong", "vi_do": "12.2395", "kinh_do": "109.1741"},
    {"id": 11, "ten_doi_thu": "Viva Star Coffee Thai Nguyen", "vi_do": "12.2491", "kinh_do": "109.1848"},
    {"id": 12, "ten_doi_thu": "Trung Nguyen E-Coffee Thong Nhat", "vi_do": "12.2555", "kinh_do": "109.1908"},
    {"id": 13, "ten_doi_thu": "A&C Coffee Biet Thu", "vi_do": "12.2388", "kinh_do": "109.1955"},
    {"id": 14, "ten_doi_thu": "Goc Pho Coffee 23 Thang 10", "vi_do": "12.2505", "kinh_do": "109.1722"},
    {"id": 15, "ten_doi_thu": "Runam Bistro Tran Phu", "vi_do": "12.2448", "kinh_do": "109.1962"},
    {"id": 16, "ten_doi_thu": "Competitor Hon Chong", "vi_do": "12.2711", "kinh_do": "109.1995"},
    {"id": 17, "ten_doi_thu": "An Cafe Le Dai Hanh", "vi_do": "12.2461", "kinh_do": "109.1892"},
    {"id": 18, "ten_doi_thu": "Rainforest Vo Tru", "vi_do": "12.2428", "kinh_do": "109.1881"},
    {"id": 19, "ten_doi_thu": "Tootsee Coffee Nguyen Chanh", "vi_do": "12.2435", "kinh_do": "109.1939"},
    {"id": 20, "ten_doi_thu": "Katinat Nha Trang", "vi_do": "12.2481", "kinh_do": "109.1928"}
]

# Ghi tệp CSV cho Vị trí đề xuất
fields_de_xuat = ["id", "ten_vi_tri", "vi_do", "kinh_do", "dan_cu", "tien_ich"]
with open("ViTriDeXuat_Big.csv", mode="w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fields_de_xuat)
    writer.writeheader()
    writer.writerows(data_vi_tri_de_xuat)

# Ghi tệp CSV cho Đối thủ
fields_doi_thu = ["id", "ten_doi_thu", "vi_do", "kinh_do"]
with open("DoiThu_Big.csv", mode="w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fields_doi_thu)
    writer.writeheader()
    writer.writerows(data_doi_thu)

print("Tao thanh cong cac file CSV bieu mau lon.")