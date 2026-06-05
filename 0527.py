# na = input("請輸入姓名:")
# print("Hello,"na)

# 匯入需要的功能
import tkinter as tk
# 產生一個視窗
topwin = tk.Tk()
# 設定標題
topwin.title("python AI in 2026")
# 設定視窗大小和位置
topwin.geometry("600×300+50+50")
# 按鈕功能
def onClick()
    # 取出用戶輸入的資料，並去掉前後空白
    na=editor01.get().strip()
    # ---
    if na:
        label02["text"]=""Hello,""+na+""nice to meet you
# 建立上方容器
panel01=tk.Frame(topwin,height=10)
panel01.pack(side="top",fill="x")
# 建立欄位標題
label01=tk.Label(panel01,text"姓名:",font=("arial",20),anchor="e",width=10)
label01.pack(side="left")
# 建立欄位編輯器
editor01=tk.Entry(panel01,font=("arial,"20))
editor01.pack(side="left",fill="x",padx=3,expand=True)
# 建立顯示結果的標籤
label02=tk.Label(topwin,text="請先輸入你的大名"font=("arial",20),anchor="center")
label02.pack(side="top",fill="both".apdx=3,pady=3.expand=True)
# 建功能按鈕
button01=tk.Button
button01.pack(side="bottom",ipadx=20,ipady=5)
topwin.mainloop()