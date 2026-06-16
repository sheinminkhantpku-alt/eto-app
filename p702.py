#プログラム名：p702.py
#作成者：K025C2045 SHEIN MIN KHANT
#作成日：2026/06/10

import FreeSimpleGUI as sg

sg.theme("DarkBlue13")

layout = [
    [sg.T("▼▼ 阿笠博士のメカ開発室 ▼▼", font=(None, 16, "bold"),
          text_color="#FFFFFF")],

    [sg.T("★バッテリー残量（％）")],
    [sg.I("80", k="in1", size=(10, 1))],

    [sg.T("◆1分間の消費量（％）")],
    [sg.I("2", k="in2", size=(10, 1))],

    [sg.T("")],

    [sg.B("！！計算！！", k="btn", button_color=("white", "#1E90FF"))],

    [sg.HSeparator()],

    [sg.T("【メガネの通信状態】")],
    [sg.T("", k="txt", font=(None, 14, "bold"),
          text_color="#00FF00", size=(40, 3))]
]

win = sg.Window("犯人追跡メガネ計算機", layout, resizable=True)

def execute():
    battery = float(v["in1"])
    consume = float(v["in2"])

    minutes = battery / consume

    txt = f"残りのバッテリー：{battery:.0f} ％\n追跡可能時間は あと {minutes:.1f} 分 です！\n「江戸川コナン、探偵さ！」"
    win["txt"].update(txt)

while True:
    e, v = win.read()

    if e == "btn":
        execute()

    if e is None:
        break

win.close()