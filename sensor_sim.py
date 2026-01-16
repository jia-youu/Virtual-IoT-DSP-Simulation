import time
import random
import math

SAMPLING_RATE = 0.1 

# --- [新增] 打開一個檔案準備寫入 ---
# 'w' 代表寫入模式 (Write)，如果檔案不存在會自動建立
csv_file = open("data.csv", "w")
# 寫入標題列 (Header)
csv_file.write("timestamp,value\n") 

print("--- 虛擬 Musle 感測器已啟動 ---")
print("數據正在寫入 data.csv ...")
print("按 Ctrl+C 可以停止程式\n")

step = 0
start_time = time.time() # 記錄開始時間

try:
    while True:
        # 1. 產生數據 (跟之前一樣)
        base_noise = random.randint(400, 600)
        muscle_force = (math.sin(step) + 1) * 1000 
        final_value = int(base_noise + muscle_force)
        
        if final_value > 4095: final_value = 4095
        if final_value < 0: final_value = 0

        # --- [新增] 把數據寫入檔案 ---
        # 格式：時間,數值 (例如：1.23,2048)
        current_time = time.time() - start_time
        csv_file.write(f"{current_time:.2f},{final_value}\n")
        # 為了確保數據真的寫進去，我們強制刷新緩衝區
        csv_file.flush() 

        # 螢幕顯示 (保持不變)
        bar_length = int(final_value / 100)
        visual_bar = "*" * bar_length
        print(f"[{current_time:.2f}s] ADC: {final_value:4d} | {visual_bar}")

        step += 0.2 
        time.sleep(SAMPLING_RATE)

except KeyboardInterrupt:
    # --- [新增] 程式結束時要關閉檔案 ---
    csv_file.close()
    print("\n--- 模擬結束，數據已儲存至 data.csv ---")