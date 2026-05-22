import os
import random
from PIL import Image

# diretórios
DIR_AMOSTRAS = "./amostras"
DIR_OBJETOS = "./alvo"
DIR_POSITIVAS = "./positivas"
DIR_NEGATIVAS = "./negativas"

DIR_TRAIN = "./train"
DIR_TRAIN_IMAGES = "./train/images"
DIR_TRAIN_LABELS = "./train/labels"
DIR_VAL = "./val"
DIR_VAL_IMAGES = "./val/images"
DIR_VAL_LABELS = "./val/labels"

#gerando estrutura para treinamento
os.makedirs(DIR_TRAIN, exist_ok=True)
os.makedirs(DIR_TRAIN_IMAGES, exist_ok=True)
os.makedirs(DIR_TRAIN_LABELS, exist_ok=True)
os.makedirs(DIR_VAL, exist_ok=True)
os.makedirs(DIR_VAL_IMAGES, exist_ok=True)
os.makedirs(DIR_VAL_LABELS, exist_ok=True)

# listar arquivos
backgrounds = os.listdir(DIR_AMOSTRAS)
objetos = os.listdir(DIR_OBJETOS)

TOTAL = 500

for i in range(TOTAL):

    # -----------------------------
    # escolher dataset
    # -----------------------------

    usar_train = random.random() < 0.8

    if usar_train:
        DIR_IMAGES = DIR_TRAIN_IMAGES
        DIR_LABELS = DIR_TRAIN_LABELS
    else:
        DIR_IMAGES = DIR_VAL_IMAGES
        DIR_LABELS = DIR_VAL_LABELS

    # -----------------------------
    # carregar fundo
    # -----------------------------

    fundo_path = os.path.join(DIR_AMOSTRAS,random.choice(backgrounds))

    try:
        fundo = Image.open(fundo_path).convert("RGB")
    except Exception as e:
        print(f"Imagem inválida: {fundo_path}")
        continue

    bg_w, bg_h = fundo.size

    # -----------------------------
    # salvar negativa
    # -----------------------------

    if random.random() < 0.2:
        nome_neg = f"neg_{i}.jpg"
        caminho_neg = os.path.join(DIR_IMAGES,nome_neg)
        fundo.save(caminho_neg)
        print(f"[{i+1}/{TOTAL}] NEGATIVA")
        continue

    # -----------------------------
    # carregar objeto
    # -----------------------------

    objeto_path = os.path.join(DIR_OBJETOS,random.choice(objetos))

    objeto = Image.open(objeto_path).convert("RGBA")

    obj_w, obj_h = objeto.size

    # -----------------------------
    # escala
    # -----------------------------

    escala_max_w = bg_w / obj_w
    escala_max_h = bg_h / obj_h

    escala_max = min(escala_max_w,escala_max_h,0.7)

    escala = random.uniform(0.1,escala_max)

    novo_w = int(obj_w * escala)
    novo_h = int(obj_h * escala)

    objeto = objeto.resize((novo_w, novo_h))

    # -----------------------------
    # posição
    # -----------------------------

    max_x = bg_w - novo_w
    max_y = bg_h - novo_h

    x = random.randint(0, max_x)
    y = random.randint(0, max_y)

    # -----------------------------
    # colar PNG
    # -----------------------------

    fundo.paste(objeto,(x, y),objeto)

    # -----------------------------
    # salvar imagem
    # -----------------------------

    nome_img = f"img_{i}.jpg"

    caminho_img = os.path.join(DIR_IMAGES,nome_img)

    fundo.save(caminho_img)

    # -----------------------------
    # gerar label YOLO
    # -----------------------------

    x_center = (x + novo_w / 2) / bg_w

    y_center = (y + novo_h / 2) / bg_h

    width = novo_w / bg_w
    height = novo_h / bg_h

    label = (f"0 "f"{x_center} "f"{y_center} "f"{width} "f"{height}")
    nome_label = f"img_{i}.txt"
    caminho_label = os.path.join(DIR_LABELS,nome_label)
    with open(caminho_label, "w") as f:
        f.write(label)
    print(f"[{i+1}/{TOTAL}] POSITIVA")