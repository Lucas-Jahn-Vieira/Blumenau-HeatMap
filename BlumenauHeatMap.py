import pandas as pd
df = pd.read_excel("./populacao_por_estado.xlsx")

pop_per_stt = {}
for estado, n in zip(df['nome'], df['quantidade_jovem']):
    pop_per_stt[estado] = int(n)


import folium as fl
from folium.plugins import HeatMap

LAT_BLU = -26.9194
LOG_BLU = -49.0661
mapa = fl.Map(location=[LAT_BLU, LOG_BLU], zoom_start=12)

bairros_coords = {
    "Água Verde": (-26.910575,-49.107706),
    "Badenfurt": (-26.883656,-49.133394),
    "Boa Vista": (-26.900919,-49.066443),
    "Bom Retiro": (-26.925814,-49.074564),
    "Centro": (-26.920299,-49.066262),
    "Escola Agrícola": (-26.894825,-49.098775),
    "Fidélis": (-26.841621,-49.05705),
    "Fortaleza": (-26.879384,-49.065455),
    "Fortaleza Alta": (-26.8505, -49.0522),
    "Garcia": (-26.935164,-49.057899),
    "Glória (Da Glória)": (-26.963076,-49.059288 ),
    "Itoupava Central": (-26.815875,-49.089775),
    "Itoupava Norte": ( -26.880463,-49.080722),
    "Itoupava Seca": (-26.895816,-49.082629),
    "Itoupavazinha": (-26.848126,-49.114746),
    "Jardim Blumenau": (-26.925838,-49.062194),
    "Nova Esperança": (-26.886594,-49.047245),
    "Passo Manso": (-26.908431,-49.146834),
    "Ponta Aguda": (-26.915861,-49.063712),
    "Progresso": (-26.972187,-49.074589),
    "Ribeirão Fresco": (-26.927666,-49.048872),
    "Salto (Do Salto)": (-26.883491,-49.102277),
    "Salto do Norte": (-26.870721,-49.099017),
    "Salto Weissbach": (-26.896702,-49.129069),
    "Testo Salto": (-26.848998,-49.14628),
    "Tribess": (-26.871537,-49.049704),
    "Valparaíso": (-26.958373,-49.073037),
    "Velha": (-26.918059,-49.092623),
    "Velha Central": (-26.92897,-49.12615),
    "Velha Grande": (-26.943466,-49.129455),
    "Victor Konder": (-26.909182,-49.075816),
    "Vila Formosa": (-26.938049,-49.070926),
    "Vila Itoupava": (-26.725854,-49.067722),
    "Vila Nova": (-26.905615,-49.085244),
    "Vorstadt": (-26.905443,-49.039382)
}

# tire dos comentários para cada bairro ter um marcador em cima
#for nome, coord in bairros_coords.items():
    #mLat, mLog = coord
    #fl.Marker(
        #location= [mLat, mLog],
        #tooltip= nome
    #).add_to(mapa)

heatmap_data = []
for state, pop in pop_per_stt.items():
    lat, log = bairros_coords[state]
    heatmap_data.append([lat, log, (int(pop) * 100000000)])

HeatMap(heatmap_data).add_to(mapa)


print(mapa)
