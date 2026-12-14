import torch
from sentence_transformers import SentenceTransformer

model = SentenceTransformer(
    "BILGEM-AI/Bilge-embedding-1B",
    trust_remote_code=True,
    model_kwargs={"dtype": torch.bfloat16},
)
print("Model nerede çalışıyor:", model.device)

sorular = ["TCP bağlantısı nasıl kurulur?"]
metinler = [
    "TCP, veri göndermeden önce SYN, SYN-ACK ve ACK mesajlarıyla üçlü el sıkışma yapar.",
    "UDP bağlantısız bir protokoldür ve paketleri onay beklemeden gönderir.",
    "Bermuda, Atlas Okyanusu'nda yer alan bir takımadadır.",
]

soru_vektoru = model.encode_query(sorular)
metin_vektorleri = model.encode_document(metinler)

print("Soru vektörünün boyutu:", soru_vektoru.shape)
print("Benzerlik puanları:", model.similarity(soru_vektoru, metin_vektorleri))

