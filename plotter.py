import matplotlib.pyplot as plt
import csv
import os # 引入 os 套件來處理路徑

# --- 設定路徑 (這裡要改成你自己的路徑) ---
# 這是跟你在 main.c 裡面寫的一樣的路徑
# 注意：在 Python 裡，路徑前面的 r 代表 "raw string"，可以避免斜線出問題
FILE_PATH = r"C:\\Users\\gayou\\OneDrive\\圖片\\桌面\\Some Project\\Virtual-Musle-System\\output.csv"

# 或是 Mac/Linux 寫法: 
# FILE_PATH = "/Users/User/Desktop/Virtual-Musle-System/output.csv"

times = []
raw_data = []
filtered_data = []

print(f"正在讀取: {FILE_PATH} ...")

# 檢查檔案是否存在
if not os.path.exists(FILE_PATH):
    print("錯誤：找不到檔案！")
    print("請確認以下兩點：")
    print("1. 你是否已經執行過 C 語言程式？")
    print("2. C 語言輸出的路徑跟這裡設定的路徑是否完全一樣？")
    exit()

# 1. 讀取 C 語言產生的結果
try:
    with open(FILE_PATH, 'r', encoding='utf-8') as f: # 加 encoding 防止編碼錯誤
        reader = csv.reader(f)
        header = next(reader) # 跳過標題
        
        for row in reader:
            if not row: continue 
            times.append(float(row[0]))      
            raw_data.append(int(row[1]))     
            filtered_data.append(int(row[2]))
            
    print(f"讀取成功！共 {len(times)} 筆數據。")

except Exception as e:
    print(f"讀取時發生未知錯誤: {e}")
    exit()


# 2. 開始畫圖
plt.figure(figsize=(10, 6))
plt.plot(times, raw_data, color='lightgray', label='Raw Sensor Data', linewidth=1)
plt.plot(times, filtered_data, color='red', label='Filtered (Moving Average)', linewidth=2)
plt.title('Effect of Moving Average Filter')
plt.xlabel('Time (s)')
plt.ylabel('ADC Value')
plt.legend()
plt.grid(True)
plt.show()