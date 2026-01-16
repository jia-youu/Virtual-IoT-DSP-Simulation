#define _CRT_SECURE_NO_WARNINGS 
#include <stdio.h>
#include <stdlib.h>

#define WINDOW_SIZE 5 

// (這裡的 moving_average_filter 函數跟剛剛一樣，不用動)
int moving_average_filter(int new_sample) {
    static int samples[WINDOW_SIZE] = { 0 };
    static int insert_index = 0;
    static long sum = 0;
    static int is_full = 0;

    sum = sum - samples[insert_index];
    samples[insert_index] = new_sample;
    sum = sum + new_sample;

    insert_index++;
    if (insert_index >= WINDOW_SIZE) {
        insert_index = 0;
        is_full = 1;
    }

    if (is_full) {
        return (int)(sum / WINDOW_SIZE);
    }
    else {
        if (insert_index == 0) return 0;
        return (int)(sum / insert_index);
    }
}

int main() {
    FILE* fp_in, * fp_out; // 宣告兩個檔案指標：一個讀，一個寫
    float time_val;
    int raw_val;
    int filtered_val;

    printf("--- Processing Data... ---\n");

    // 1. 打開輸入檔案 (讀取) -> 請確認這裡還是你剛剛成功的那個路徑
    fp_in = fopen("C:\\Users\\gayou\\OneDrive\\圖片\\桌面\\Some Project\\Virtual-Musle-System\\data.csv", "r");

    // 2. 打開輸出檔案 (寫入) -> 我們把它存在同一個資料夾，叫做 output.csv
    // 注意：請把下面的路徑改成跟你上面一樣的資料夾！
    fp_out = fopen("C:\\Users\\gayou\\OneDrive\\圖片\\桌面\\Some Project\\Virtual-Musle-System\\output.csv", "w");

    if (fp_in == NULL || fp_out == NULL) {
        printf("Error: Cannot open file.\n");
        return 1;
    }

    // 寫入 CSV 標題
    fprintf(fp_out, "timestamp,raw,filtered\n");

    // 跳過輸入檔的第一行
    char line[100];
    fgets(line, sizeof(line), fp_in);

    while (fscanf(fp_in, "%f,%d", &time_val, &raw_val) != EOF) {

        filtered_val = moving_average_filter(raw_val);

        // 3. 把結果寫入檔案 (用 fprintf)
        fprintf(fp_out, "%.2f,%d,%d\n", time_val, raw_val, filtered_val);
    }

    fclose(fp_in);
    fclose(fp_out);

    printf("Done! Results saved to output.csv\n");
    system("pause");
    return 0;
}