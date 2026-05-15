import requests
from tkinter import *

janela = Tk()
janela.geometry("350x400+75+30")
janela.title("Cambio de moedas")

def pedido_api(cambio):
    string="https://economia.awesomeapi.com.br/last/" + cambio
    url = requests.get(string)
    cotacao= url.json()
    cambio2=cambio.replace("-","")
    cotacao_eur=float(cotacao[cambio2]['bid'])
    tipo=int(input("Qual a moeda queres converter?\nEuros-Reais(1)\nReais-Euros(2)"))
    if tipo==1:
        cambio="EUR-BRL"
        valor = float(input("Qual o valor em Euros deseja coverter?"))
        r = valor * cotacao_eur
    elif tipo==2:
        cambio="BRL-EUR"
        valor = float(input("Qual o valor em Reais deseja coverter?"))
        r = valor/cotacao_eur
    print("O valor convertido é:",round(r,2))
    return r


resultado=Button(janela,text="Resultado",command=pedido_api("EUR-BRL"))
resultado.grid(column=1,row=4,padx=20, pady=40)


janela.mainloop()