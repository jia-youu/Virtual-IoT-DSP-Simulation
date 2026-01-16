# Virtual IoT Sensor & DSP Filter Simulation
(虛擬 IoT 感測器與數位訊號處理模擬系統)

## 📖 專案簡介 (Overview)
本專案模擬了一個完整的 **嵌入式物聯網 (AIoT) 訊號處理流程**。在缺乏實體硬體的情況下，透過 Python 腳本模擬真實世界的感測器雜訊 (Sensor Noise)，並利用 **C 語言 (Pure C)** 實作 **移動平均濾波器 (Moving Average Filter)** 進行訊號平滑處理，最後透過視覺化工具驗證演算法的有效性。

這個專案展示了從「資料生成」、「底層演算法實作」到「資料分析」的完整系統架構。

## 📊 成果展示 (Results)
下圖展示了原始訊號 (Raw Data) 與經過 C 語言演算法處理後的訊號 (Filtered Data) 對比：

![Result Chart]
![alt text](ouput-1.png)


* **灰色線 (Raw Data):** 模擬包含高頻雜訊的 ADC 讀數。
* **紅色線 (Filtered):** 經過 **5-point Moving Average** 演算法處理後的平滑曲線。

## 🛠️ 技術堆疊 (Tech Stack)
* **Embedded Logic:** C Language (Standard C99)
* **Simulation & Tools:** Python 3
* **Data Visualization:** Matplotlib
* **Data Exchange:** CSV (Comma-Separated Values)

## ⚙️ 系統架構 (System Architecture)

專案分為三個模組，模擬真實嵌入式開發的資料流：

1.  **Sensor Simulator (`sensor_sim.py`)**:
    * 模擬 ADC (類比數位轉換器) 行為。
    * 產生疊加隨機雜訊的正弦波 (Sine Wave + Random Noise)。
    * 模擬採樣頻率 (Sampling Rate) 為 10Hz。

2.  **DSP Processor (`main.c`)**:
    * **核心演算法**: 實作移動平均濾波器 (Moving Average Filter)。
    * **記憶體管理**: 使用 `static` 關鍵字實作狀態保留，模擬 MCU 環境下的持續運行。
    * **檔案 I/O**: 讀取 CSV 原始數據並輸出處理結果。

3.  **Visualizer (`plotter.py`)**:
    * 解析處理後的數據。
    * 繪製對比圖表以驗證濾波效果。

## 🔍 技術原理解析 (Technical Deep Dive)

### 1. 移動平均演算法 (Moving Average Algorithm)
為了消除感測器的高頻雜訊，本專案使用了滑動視窗 (Sliding Window) 技術。
公式如下：
$$y[n] = \frac{1}{N} \sum_{k=0}^{N-1} x[n-k]$$
其中 $N$ 為視窗大小 (Window Size)，本專案設定為 `5`。這能有效保留低頻訊號特徵，同時濾除突波。

### 2. C 語言實作細節
在 `moving_average_filter` 函數中，為了模擬嵌入式系統的行為，使用了 **`static`** 關鍵字：

```c
int moving_average_filter(int new_sample) {
    // 使用 static 保留變數狀態，使其在函數結束後不被釋放
    // 這模擬了全域變數的效果，但限制了作用域 (Scope)，提高了程式碼的安全性
    static int samples[WINDOW_SIZE] = {0}; 
    static long sum = 0;
    // ... (其他邏輯)
}