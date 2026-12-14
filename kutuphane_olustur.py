import json
import pandas as pd

df = pd.read_csv("data/train.csv")


def makalelere_bol(context, bitis_noktalari):
    makaleler = []
    baslangic = 0
    for bitis in bitis_noktalari:
        makale = context[baslangic:bitis].strip()
        makaleler.append(makale)
        baslangic = bitis
    return makaleler

kutuphane = {}
testler = []

for _, satir in df.iterrows():
    noktalar = json.loads(satir["ctx_split_points"])
    makaleler = makalelere_bol(satir["context"], noktalar)

    makale_idleri = []
    for makale in makaleler:
        if makale not in kutuphane:
            kutuphane[makale] = len(kutuphane)
        makale_idleri.append(kutuphane[makale])

    if satir["is_negative_response"] == 1:
        dogru_id = None
    else:
        dogru_id = makale_idleri[int(satir["correct_intro_idx"])]

    testler.append({
        "soru": satir["question"],
        "cevap": satir["answer"],
        "dogru_makale_id": dogru_id,
    })

makale_listesi = [{"id": makale_id, "metin": metin} for metin, makale_id in kutuphane.items()]

with open("data/kutuphane.json", "w", encoding="utf-8") as f:
    json.dump(makale_listesi, f, ensure_ascii=False, indent=2)

with open("data/testler.json", "w", encoding="utf-8") as f:
    json.dump(testler, f, ensure_ascii=False, indent=2)

print("Toplam satır:", len(df))
print("Benzersiz makale:", len(kutuphane))
print("Test sorusu:", len(testler))
print("Cevabı olmayan soru:", sum(1 for t in testler if t["dogru_makale_id"] is None))