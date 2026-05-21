# Pistachio Image Classification

A Convolutional Neural Network (CNN) that distinguishes between two prominent Turkish pistachio varieties — **Kirmizi (Red)** and **Siirt** — with a Streamlit web application for real-time classification.

---

## English

### About

This project applies computer vision and deep learning to classify pistachio varieties using an image database captured under controlled conditions. The model is trained on 2,148 sample images and deployed as an interactive web application where users can upload a pistachio image and receive an instant prediction.

### Features

- Binary image classification: Kirmizi Pistachio vs. Siirt Pistachio
- Custom 5-layer CNN architecture with TensorFlow/Keras
- Streamlit web interface for real-time image upload and prediction
- Designed for agricultural and educational applications

### Dataset

| Property | Detail |
|---|---|
| Total Images | 2,148 |
| Kirmizi (Red) | 1,232 |
| Siirt | 916 |
| Input Size | 170 × 170 px |
| Classes | 2 |

### Model Architecture

```
Input (170, 170, 3)
→ Conv2D → MaxPooling2D
→ Conv2D → MaxPooling2D
→ Conv2D → MaxPooling2D
→ Conv2D → MaxPooling2D
→ Conv2D → MaxPooling2D
→ Flatten
→ Dense → Dense (2, softmax)
```

- **Optimizer:** Adam
- **Loss Function:** Sparse Categorical Crossentropy
- **Saved Model:** `pistachiomodel.h5`

### How to Run

**1. Clone the repository**
```bash
git clone https://github.com/MMertAvc/pistachio-image-classification.git
cd pistachio-image-classification
```

**2. Install dependencies**
```bash
pip install -r requirements.txt
```

**3. Train the model**

Open and run all cells in `Pistachio Image Classification.ipynb`. This saves `pistachiomodel.h5`.

**4. Launch the Streamlit app**
```bash
streamlit run app.py
```

Open your browser at `http://localhost:8501`, upload a pistachio image, and get the classification result instantly.

### Project Structure

```
├── app.py                                      # Streamlit web application
├── pistachiomodel.h5                           # Trained CNN model weights
├── Pistachio Image Classification.ipynb        # Model training notebook
├── requirements.txt
└── README.md
```

### Requirements

```
tensorflow
keras
opencv-python
streamlit
pillow
numpy
pandas
matplotlib
```

---

## Türkçe

### Hakkında

Bu proje, kontrollü koşullarda çekilen görüntülerden oluşan bir veri tabanı kullanarak fıstık çeşitlerini sınıflandırmak için bilgisayarla görme ve derin öğrenmeyi uygular. Model, 2.148 örnek görüntü üzerinde eğitilir ve kullanıcıların fıstık görüntüsü yükleyerek anlık tahmin alabileceği etkileşimli bir web uygulaması olarak dağıtılır.

### Özellikler

- İkili görüntü sınıflandırması: Kırmızı Fıstık - Siirt Fıstığı
- TensorFlow/Keras ile özel 5 katmanlı CNN mimarisi
- Gerçek zamanlı görüntü yükleme ve tahmin için Streamlit web arayüzü
- Tarımsal ve eğitim uygulamaları için tasarlanmıştır

### Veri Seti

| Özellik | Detay |
|---|---|
| Toplam Görüntü | 2.148 |
| Kırmızı Fıstık | 1.232 |
| Siirt Fıstığı | 916 |
| Giriş Boyutu | 170 × 170 piksel |
| Sınıf Sayısı | 2 |

### Model Mimarisi

```
Giriş (170, 170, 3)
→ Conv2D → MaxPooling2D
→ Conv2D → MaxPooling2D
→ Conv2D → MaxPooling2D
→ Conv2D → MaxPooling2D
→ Conv2D → MaxPooling2D
→ Flatten
→ Dense → Dense (2, softmax)
```

- **Optimizör:** Adam
- **Kayıp Fonksiyonu:** Seyrek Kategorik Çapraz Entropi
- **Kaydedilen Model:** `pistachiomodel.h5`

### Nasıl Çalıştırılır

**1. Repoyu klonlayın**
```bash
git clone https://github.com/MMertAvc/pistachio-image-classification.git
cd pistachio-image-classification
```

**2. Bağımlılıkları yükleyin**
```bash
pip install -r requirements.txt
```

**3. Modeli eğitin**

`Pistachio Image Classification.ipynb` dosyasını açın ve tüm hücreleri çalıştırın. Bu, `pistachiomodel.h5` dosyasını kaydeder.

**4. Streamlit uygulamasını başlatın**
```bash
streamlit run app.py
```

Tarayıcınızda `http://localhost:8501` adresine gidin, bir fıstık görüntüsü yükleyin ve anında sınıflandırma sonucunu alın.

### Proje Yapısı

```
├── app.py                                      # Streamlit web uygulaması
├── pistachiomodel.h5                           # Eğitilmiş CNN model ağırlıkları
├── Pistachio Image Classification.ipynb        # Model eğitim not defteri
├── requirements.txt
└── README.md
```

### Gereksinimler

```
tensorflow
keras
opencv-python
streamlit
pillow
numpy
pandas
matplotlib
```
