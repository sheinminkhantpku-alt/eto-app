#プログラム名：p701.py
#作成者：K025C2045 SHEIN MIN KHANT
#作成日：2026/06/10

import FreeSimpleGUI as sg

sg.theme("DarkBrown4")

f_main = (None, 12)
f_bold = (None, 14, "bold")

layout = [
    [sg.T("▼▼ 劇場版・無限計算編 ▼▼", font=(None, 16, "bold"), text_color="#FF4500")],
    [sg.T("--- ダメージ計算機 ---", font=f_main)],
    [sg.T("★ 攻撃側：レンコク")],
    [sg.T("攻撃力:"), sg.I("100", k="in1", size=(10, 1))],
    [sg.T("◆ 防御側：アカサカ")],
    [sg.T("防御力:"), sg.I("30", k="in2", size=(10, 1))],
    [sg.T("")],
    [sg.B("！！ 攻撃 ！！", k="btn", button_color=("white", "#FF4500"), size=(15, 1))],
    [sg.HSeparator()],
    [sg.T("[ 戦闘ログ ]", font=f_main)],
    [sg.T("", k="txt", font=f_bold, text_color="#FFD700", size=(40, 3))]
]

win = sg.Window("RPGダメージ計算", layout, resizable=True)

def execute():
    atk = float(v["in1"])
    dfn = float(v["in2"])

    damage = atk - (dfn / 2)

    txt = f"レンコクの攻撃！！\nアカサカに {damage} のダメージを与えた！\n「心を燃やせ！」"
    win["txt"].update(txt)

while True:
    e, v = win.read()

    if e == "btn":
        execute()

    if e is None:
        break

win.close()