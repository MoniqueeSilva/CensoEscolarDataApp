#dados das instituições de ensino
import pandas as pd # ler, filtrar e organizar dados 
import json

arquivo_csv = "microdados_ed_basica_2024.csv"

df = pd.read_csv(arquivo_csv, sep=";", encoding="latin1", low_memory=False)

df_pb = df[df["CO_UF"] == 25]

df_pb = df_pb[
    [
        "NO_ENTIDADE", "CO_ENTIDADE",
        "NO_UF", "SG_UF", "CO_UF",
        "NO_MUNICIPIO", "CO_MUNICIPIO",
        "NO_MESORREGIAO", "CO_MESORREGIAO",
        "NO_MICRORREGIAO", "CO_MICRORREGIAO",
        "NU_ANO_CENSO",
        "NO_REGIAO", "CO_REGIAO",
        "QT_MAT_BAS", "QT_MAT_INF", "QT_MAT_FUND",
        "QT_MAT_MED", "QT_MAT_PROF",
        "QT_MAT_EJA", "QT_MAT_ESP"
    ]
]

df_pb.columns = [
    "no_entidade", "co_entidade",
    "no_uf", "sg_uf", "co_uf",
    "no_municipio", "co_municipio",
    "no_mesorregiao", "co_mesorregiao",
    "no_microrregiao", "co_microrregiao",
    "nu_ano_censo",
    "no_regiao", "co_regiao",
    "qt_mat_bas", "qt_mat_inf", "qt_mat_fund",
    "qt_mat_med", "qt_mat_prof",
    "qt_mat_eja", "qt_mat_esp"
]

df_pb = df_pb.sort_values(by="qt_mat_bas", ascending=False)

dados_json = df_pb.to_dict(orient="records")

with open("instituicoes_pb.json", "w", encoding="utf-8") as arquivo:
    json.dump(dados_json, arquivo, ensure_ascii=False, indent=4)

print("Arquivo criado com sucesso")
print(dados_json[0]["no_entidade"])
print(dados_json[1]["no_entidade"])
print(dados_json[2]["no_entidade"])