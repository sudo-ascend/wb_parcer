import requests
import time
import tkinter as tk
import threading
from tkinter import filedialog

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:128.0) Gecko/20100101 Firefox/128.0',
    'Accept': 'image/avif,image/webp,image/png,image/svg+xml,image/*;q=0.8,*/*;q=0.5',
    'Accept-Language': 'ru-RU,ru;q=0.8,en-US;q=0.5,en;q=0.3',
    # 'Accept-Encoding': 'gzip, deflate, br, zstd',
    'Connection': 'keep-alive',
    'Referer': 'https://www.wildberries.ru/',
    'Sec-Fetch-Dest': 'image',
    'Sec-Fetch-Mode': 'no-cors',
    'Sec-Fetch-Site': 'cross-site',
    'Priority': 'u=4, i',
    'Pragma': 'no-cache',
    'Cache-Control': 'no-cache',
}

def get_images(url, directory):
    articul = url[8:].split("/")[2]
    l = len(articul)
    kee1 = articul[0:l-5]
    kee2 = articul[0:l-3]
    n = 1
    for i in range(29):
        time.sleep(0.5)
        if i < 10:
            i = "0" + str(i)
        try:
            response = requests.get(f'https://basket-{i}.wbbasket.ru/vol{kee1}/part{kee2}/{articul}/images/tm/1.webp', headers=headers)
            print(i, "----------------")
            if response.status_code == 200:
                while n <= 30:
                    global stop_flag
                    if stop_flag:
                        print("Парсер остановлен")
                        return
                    time.sleep(0.5)
                    response = requests.get(f'https://basket-{i}.wbbasket.ru/vol{kee1}/part{kee2}/{articul}/images/tm/{n}.webp', headers=headers)
                    print(response.status_code)
                    if response.status_code == 200:
                        try:
                            with open(rf"{directory}/{articul}_{n}.webp", "wb") as file:
                                file.write(response.content)
                        except Exception as e:
                            print(e)
                    else:
                        return
                    n += 1
        except:
            pass


def root():
    root = tk.Tk()
    root.title("WB парсер")
    # root.iconbitmap("logo.ico")
    root.geometry("900x300")
    root.resizable(width=True, height=True)
    root.configure(bg="black")
    print("1")
    def open_directory_dialog(target):
        file_path = filedialog.askdirectory()  # Открываем диалог для выбора файла
        if file_path:  # Если пользователь выбрал файл
            target.insert(0, file_path)

    def open_file_dialog(target):
        file_path = filedialog.askopenfilename(filetypes=[("Text files", "*.txt")])  # Открываем диалог для выбора файла
        if file_path:  # Если пользователь выбрал файл
            target.insert(0, file_path)


    # radiobutton
    def show_buttons():
        mode.set(1)
        entry3.grid_forget()
        label5.grid_forget()
        label6.grid_forget()
        browse_button2.grid_forget()
        label2.grid(row=1, column=0, padx=5, pady=5)
        entry2.grid(row=1, column=1, padx=5, pady=5)
        label4.grid(row=1, column=3, padx=5, pady=5)
        browse_button2.grid(row=1, column=2, padx=5, pady=5)

    def hide_buttons():
        mode.set(0)
        label2.grid_forget()
        entry2.grid_forget()
        browse_button2.grid_forget()
        entry3.grid(row=1, column=1, padx=5, pady=5)
        label5.grid(row=1, column=0, padx=5, pady=5)
        label6.grid(row=1, column=3, padx=5, pady=5)

    mode = tk.IntVar()
    mode.set(0)

    radiolabel0 = tk.Label(root, text="mode", bg="black", fg="white")
    radiolabel0.grid(row=2, column=0, padx=5, pady=5)

    radiobutton_frame = tk.Frame(root)
    radiobutton_frame.grid(row=2, column=1)
    radio1 = tk.Radiobutton(radiobutton_frame, text="одна ссылка", variable=mode, value="0", command=hide_buttons,width=18, bg="black", fg="white", activebackground="black")
    radio1.pack(side=tk.LEFT)

    radio2 = tk.Radiobutton(radiobutton_frame, text="файл", variable=mode, value="1", command=show_buttons, width=18, bg="black", fg="white", activebackground="black")
    radio2.pack(side=tk.LEFT)

    # input
    label1 = tk.Label(root, text="Введите папку экспорта", bg="black", fg="white", width=20)
    entry1 = tk.Entry(root, width=50)
    label3 = tk.Label(root, text="C:/Users/.../Desktop/WB_парсер/папка экспорта", bg="black", fg="grey", width=45)
    browse_button1 = tk.Button(root, text="Выбрать файл", command=lambda: open_directory_dialog(entry1))
    browse_button1.grid(row=0, column=2, padx=5, pady=5)
    label1.grid(row=0, column=0, padx=5, pady=5)
    entry1.grid(row=0, column=1, padx=5, pady=5)
    label3.grid(row=0, column=3, padx=5, pady=5)

    label2 = tk.Label(root, text="Введите путь к файлу", bg="black", fg="white", width=20)
    entry2 = tk.Entry(root, width=50)
    label4 = tk.Label(root, text="C:/Users/.../Desktop/WB_парсер/ссылки", bg="black", fg="grey", width=45)
    browse_button2 = tk.Button(root, text="Выбрать файл", command=lambda: open_file_dialog(entry2))


    label5 = tk.Label(root, text="Введите ссылку на товар", bg="black", fg="white", width=20)
    label6 = tk.Label(root, text="https://www.wildberries.ru/catalog/12801485/detail.aspx", bg="black", fg="grey", width=45)
    entry3 = tk.Entry(root, width=50)
    entry3.grid(row=1, column=1, padx=5, pady=5)
    label5.grid(row=1, column=0, padx=5, pady=5)
    label6.grid(row=1, column=3, padx=5, pady=5)




    choosebutton_frame = tk.Frame(root)
    choosebutton_frame.grid(row=3, column=1)
    # Создаем кнопку для отправки
    def submit():
        global isrun
        if isrun:
            print("Парсер уже запущен")
            return
        thread_2 = threading.Thread(target=run_parcer, args=(mode.get(), entry1.get(), entry3.get(), entry2.get()))
        thread_2.start()
    submit_btn = tk.Button(choosebutton_frame, text="Запустить", command=submit, width=20)
    submit_btn.pack(side=tk.LEFT)

    # выход
    def quit():
        root.quit()
        global stop_flag
        stop_flag = True
    exit_btn = tk.Button(choosebutton_frame, text="Выход", command=quit, width=20)
    exit_btn.pack(side=tk.RIGHT)

    root.mainloop()

def run_parcer(mode, directory, url="",  path=""):
    try:
        if mode == 0:
            get_images(url, directory)
        elif mode == 1:
            with open(path, "r", encoding="utf-8") as file:
                lines = file.readlines()
                for line in lines:
                    get_images(line.replace(" ", ""), directory)
    except KeyboardInterrupt:
        print("\n\nПарсер выключен")

if __name__ == "__main__":
    stop_flag = False
    isrun = False
    thread_1 = threading.Thread(target=root)
    thread_1.start()



