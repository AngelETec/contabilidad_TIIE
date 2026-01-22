import requests
from datetime import date, timedelta
import pandas as pd
import tkinter as tk
from tkinter import filedialog, messagebox

#########################################################################
############# APLICACIÓN PARA DESCARGA DE TIIE #########################

API_TOKEN = '0056457dbe83674f04de772d20528499d903578f460b96889deb2af0daa34b18'
SERIES_ID = 'SF43783'


def descargar_tiie():
    try:
        # --- Fechas ---
        fecha_fin = date.today()
        intervalo_dias = timedelta(days=31)
        fecha_ini = fecha_fin - intervalo_dias

        # --- URL ---
        url = (
            f'https://www.banxico.org.mx/SieAPIRest/service/v1/'
            f'series/{SERIES_ID}/datos/{fecha_ini}/{fecha_fin}'
        )

        headers = {
            'Bmx-Token': API_TOKEN,
            'Accept': 'application/json'
        }

        # --- Request ---
        respuesta = requests.get(url, headers=headers)
        respuesta.raise_for_status()
        data = respuesta.json()

        # --- Normalización ---
        serie = data['bmx']['series'][0]
        df = pd.DataFrame(serie['datos'])

        df['fecha'] = pd.to_datetime(df['fecha'], format='%d/%m/%Y')
        df['dato'] = df['dato'].astype(float)

        # --- Diálogo para guardar ---
        ruta = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv")],
            initialfile=f"tiie_{fecha_fin}.csv"
        )

        if not ruta:
            return  # usuario canceló

        df.to_csv(ruta, index=False, encoding="utf-8")

        messagebox.showinfo(
            "Éxito",
            "El archivo CSV se descargó correctamente."
        )

    except requests.exceptions.RequestException as e:
        messagebox.showerror("Error de conexión", str(e))

    except Exception as e:
        messagebox.showerror("Error", str(e))


# ===================== TKINTER =====================

root = tk.Tk()
root.title("Descarga TIIE 28 días")
root.geometry("350x150")
root.resizable(False, False)

label = tk.Label(
    root,
    text="Descargar TIIE 28 días (último mes)",
    font=("Arial", 11)
)
label.pack(pady=15)

btn = tk.Button(
    root,
    text="Descargar CSV",
    command=descargar_tiie,
    width=20,
    height=2
)
btn.pack()

root.mainloop()



















#{'bmx': 
#    
#    {'series': [
#    
#    
#       {'idSerie': 'SF43783', 
#
#        'titulo': 'TIIE a 28 días Tasa de interés en por ciento anual', 
#     
#        'datos': 
#        [{'fecha': '23/12/2025', 'dato': '7.3187'}, 
#        {'fecha': '24/12/2025', 'dato': '7.3388'}, 
#        {'fecha': '26/12/2025', 'dato': '7.3388'}, 
#        {'fecha': '29/12/2025', 'dato': '7.3589'}, 
#        {'fecha': '30/12/2025', 'dato': '7.3489'}, 
#        {'fecha': '31/12/2025', 'dato': '7.3489'}, 
#        {'fecha': '02/01/2026', 'dato': '7.3790'}, 
#        {'fecha': '05/01/2026', 'dato': '7.5600'}, 
#        {'fecha': '06/01/2026', 'dato': '7.2886'}, 
#        {'fecha': '07/01/2026', 'dato': '7.2886'}, 
#        {'fecha': '08/01/2026', 'dato': '7.2685'}, 
#        {'fecha': '09/01/2026', 'dato': '7.2484'}, 
#        {'fecha': '12/01/2026', 'dato': '7.2484'}, 
#        {'fecha': '13/01/2026', 'dato': '7.2584'},
#        {'fecha': '14/01/2026', 'dato': '7.2584'}, 
#        {'fecha': '15/01/2026', 'dato': '7.2584'}, 
#        {'fecha': '16/01/2026', 'dato': '7.2584'}, 
#        {'fecha': '19/01/2026', 'dato': '7.2584'}, 
#        {'fecha': '20/01/2026', 'dato': '7.2584'}, 
#        {'fecha': '21/01/2026', 'dato': '7.2685'}, 
#        {'fecha': '22/01/2026', 'dato': '7.2785'}]}
#    
#    
#    ]}}