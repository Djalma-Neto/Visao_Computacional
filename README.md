# Dataset Sintético para Treinamento YOLO

Projeto para geração automatizada de datasets sintéticos utilizando Python e YOLO.

O sistema:

- baixa imagens aleatórias da internet
- utiliza imagens PNG do objeto alvo
- gera imagens positivas e negativas automaticamente
- cria labels no formato YOLO
- organiza automaticamente os diretórios de treino e validação
- permite treinar modelos YOLO personalizados

---

# Estrutura do Projeto

```txt
.
├── alvo/
├── amostras/
├── montagem/
│   └── semFundo/
├── train/
│   ├── images/
│   └── labels/
├── val/
│   ├── images/
│   └── labels/
├── download.py
├── gerarDataSet.py
├── data.yaml
├── requirements.txt
└── train.py
```

---

# Descrição dos Diretórios

## `./alvo`

Diretório contendo os objetos PNG que serão utilizados para montagem do dataset.

Recomendações:

- utilizar imagens PNG com fundo transparente
- múltiplos ângulos do objeto
- diferentes iluminações
- diferentes tamanhos

Exemplo:

```txt
alvo/
├── objeto1.png
├── objeto2.png
└── objeto3.png
```

---

## `./amostras`

Diretório contendo imagens de fundo utilizadas para montagem do dataset.

Essas imagens são baixadas automaticamente pelo arquivo:

```txt
download.py
```

As imagens representam:

- natureza
- urbanismo
- pessoas
- rodovias
- paisagens
- montanhas

---

## `./montagem`

Diretório opcional utilizado durante o processo de preparação dos PNGs.

Pode conter:

- versões sem fundo
- imagens recortadas
- objetos tratados

---

## `./train/images`

Imagens utilizadas para treinamento do modelo YOLO.

Contém:

- imagens positivas
- imagens negativas

---

## `./train/labels`

Labels YOLO das imagens positivas do diretório `train/images`.

Formato YOLO:

```txt
classe x_center y_center width height
```

Exemplo:

```txt
0 0.52 0.41 0.20 0.18
```

---

## `./val/images`

Imagens utilizadas para validação do modelo.

Essas imagens NÃO são utilizadas diretamente no treinamento.

Servem para medir:

- precisão
- overfitting
- capacidade de generalização

---

## `./val/labels`

Labels YOLO das imagens do diretório `val/images`.

---

# Instalação

## Criar ambiente virtual

Windows:

```bash
py -3.12 -m venv venv
```

---

## Ativar ambiente virtual

PowerShell:

```bash
.\venv\Scripts\Activate.ps1
```

CMD:

```bash
.\venv\Scripts\activate.bat
```

---

## Instalar dependências

```bash
pip install -r requirements.txt
```

---

# Dependências Principais

O projeto utiliza principalmente:

- requests
- Pillow
- ultralytics
- torch
- torchvision
- torchaudio

---

# Download de Imagens

Arquivo responsável:

```txt
download.py
```

---

## O que o script faz

O script:

1. realiza consultas na API pública da Unsplash
2. busca imagens aleatórias por palavras-chave
3. remove URLs duplicadas
4. baixa as imagens automaticamente
5. salva as imagens em `./amostras`

---

## Palavras-chave utilizadas

```python
['pessoas','montanhas','natureza','paisagens','urbanismo','rodovias']
```

---

## Executar

```bash
python download.py
```

---

## Resultado

As imagens serão salvas automaticamente em:

```txt
./amostras
```

Exemplo:

```txt
amostras/
├── img0.jpg
├── img1.jpg
├── img2.jpg
```

---

# Geração do Dataset

Arquivo responsável:

```txt
gerarDataSet.py
```

---

# O que o script faz

O script:

1. seleciona imagens aleatórias de fundo
2. seleciona PNGs do objeto alvo
3. redimensiona o objeto aleatoriamente
4. posiciona o objeto aleatoriamente
5. gera imagens positivas
6. gera imagens negativas
7. cria labels no formato YOLO
8. separa automaticamente treino e validação

---

# Distribuição Automática

O script divide automaticamente:

| Tipo | Percentual |
|---|---|
| Train | 80% |
| Validation | 20% |

---

# Imagens Positivas

Contêm:

- objeto alvo
- label YOLO correspondente

Exemplo:

```txt
train/images/img_10.jpg
train/labels/img_10.txt
```

---

# Imagens Negativas

Contêm:

- apenas fundo
- sem labels

Exemplo:

```txt
train/images/neg_20.jpg
```

---

# Executar Geração do Dataset

```bash
python gerarDataSet.py
```

---

# Resultado Esperado

```txt
train/
├── images/
├── labels/

val/
├── images/
└── labels/
```

---

# Configuração do YOLO

Arquivo:

```txt
data.yaml
```

Conteúdo:

```yaml
path: .

train: train/images
val: val/images

names:
  0: alvo
```

---

# Treinamento do Modelo

Arquivo recomendado:

```txt
train.py
```

---

# Exemplo de train.py

```python
from ultralytics import YOLO
import torch


def main():

    print("CUDA:", torch.cuda.is_available())

    if torch.cuda.is_available():
        print(torch.cuda.get_device_name(0))

    model = YOLO("yolo11n.pt")

    model.train(
        data="data.yaml",
        epochs=50,
        imgsz=640,
        batch=8,
        device=0
    )


if __name__ == "__main__":
    main()
```

---

# Executar Treinamento

```bash
python train.py
```

---

# Resultado do Treinamento

Após o treinamento:

```txt
runs/detect/train/
```

ou:

```txt
runs/detect/train-X/
```

---

# Arquivos Gerados

| Arquivo | Função |
|---|---|
| best.pt | melhor modelo |
| last.pt | último epoch |
| results.png | gráfico de treino |
| confusion_matrix.png | matriz de confusão |
| PR_curve.png | curva de precisão |

---

# Teste do Modelo

## Teste em imagem

```python
from ultralytics import YOLO

model = YOLO(
    "runs/detect/train/weights/best.pt"
)

results = model(
    "teste.jpg",
    show=True,
    conf=0.5
)
```

---

# Webcam em Tempo Real

```python
from ultralytics import YOLO
import cv2

model = YOLO("../utils/yolo-face.pt")
model = YOLO("../utils/jinx.pt")

camera = cv2.VideoCapture(0)

while True:
    ret, frame = camera.read()

    if not ret:
        break

    results = model(frame)

    for result in results:

        for box in result.boxes:

            x1, y1, x2, y2 = box.xyxy[0]

            x1 = int(x1)
            y1 = int(y1)
            x2 = int(x2)
            y2 = int(y2)

            cv2.rectangle(frame,(x1,y1),(x2,y2),(0,255,0),2)

    cv2.imshow("YOLO Face Detection", frame)

    if cv2.waitKey(1) == 27:
        break

camera.release()
cv2.destroyAllWindows()
```

---

# Recomendações

## Para melhorar a qualidade do modelo

Adicionar:

- imagens reais
- blur
- ruído
- brilho
- contraste
- rotação
- perspectiva
- oclusão parcial

---

# Requisitos Recomendados

| Recurso | Recomendado |
|---|---|
| Python | 3.12 |
| GPU | NVIDIA |
| CUDA | compatível com PyTorch |
| VRAM | 4GB+ |

---

# Observações

- o dataset é gerado sinteticamente
- modelos sintéticos podem sofrer com imagens reais
- recomenda-se misturar dataset sintético e real
- imagens negativas são importantes para reduzir falsos positivos

---

# Licença

Projeto destinado para estudos, pesquisa e desenvolvimento em visão computacional utilizando YOLO.

