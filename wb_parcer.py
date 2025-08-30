import requests
import time

import tkinter as tk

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




if __name__ == "__main__":
    try:
        directory = str(input("Введите папку экспорта\nпример C:/Users/Максим/Desktop/WB_парсер/папка экспорта\ninput>>> "))
        mode = int(input("0 - одна ссылка,\n1 - файл\nВыберите режим: "))
        if mode == 0:
            url = str(input("Введите ссылку на товар\ninput>>> "))
            get_images(url, directory)
        elif mode == 1:
            path = str(input("Укажите полный путь к файлу\nпример C:/Users/Максим/Desktop/WB_парсер/ссылки.txt\ninput>>> "))
            with open(path, "r", encoding="utf-8") as file:
                lines = file.readlines()
                for line in lines:
                    get_images(line.replace(" ", ""), directory)
    except KeyboardInterrupt:
        print("\n\nПарсер выключен")


