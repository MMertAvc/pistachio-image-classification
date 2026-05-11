# Pistachio Image Classification 🍪

A Convolutional Neural Network (CNN) based image classification project that distinguishes between two prominent pistachio varieties commonly cultivated in Türkiye: **Kirmizi Pistachio** (Red variety) and **Siirt Pistachio**.

## 📋 Project Overview

This study investigates the application of computer vision systems for classifying pistachio varieties using deep learning techniques. The project employs transfer learning and convolutional neural networks to analyze an image database and achieve precise classification of pistachio types.

## 🎯 Features

- **CNN Model**: Custom-built convolutional neural network for image classification
- **Web Interface**: Streamlit-based web application for easy image upload and prediction
- **Real-time Prediction**: Upload pistachio images and get instant classification results
- **High Accuracy**: Trained on 2,148 sample images (1,232 Red + 916 Siirt pistachios)

## 🛠️ Technologies Used

- **Deep Learning**: TensorFlow/Keras
- **Computer Vision**: OpenCV
- **Web Framework**: Streamlit
- **Image Processing**: PIL (Pillow)
- **Data Science**: NumPy, Pandas, Matplotlib

## 📊 Model Performance

- **Input Size**: 170x170 pixels
- **Classes**: 2 (Kirmizi_Pistachio, Siirt_Pistachio)
- **Architecture**: 5 convolutional layers with max pooling
- **Optimizer**: Adam
- **Loss Function**: Sparse Categorical Crossentropy

## 🚀 How to Run

### Prerequisites
- Python 3.8+
- Required packages (see requirements.txt)

### Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/pistachio-image-classification.git
cd pistachio-image-classification
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the Streamlit app:
```bash
streamlit run app.py
```

4. Open your browser and go to `http://localhost:8501`

5. Upload a pistachio image and get the classification result!

## 📁 Project Structure

```
├── app.py                    # Streamlit web application
├── pistachiomodel.h5         # Trained CNN model weights
├── Pistachio Image Classification.ipynb  # Model training notebook
├── requirements.txt          # Python dependencies
└── README.md                 # Project documentation
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is for educational purposes. Please check the dataset licensing information before commercial use.

## 🙏 Acknowledgments

- Dataset source: Pistachio Image Dataset
- Inspired by computer vision applications in agriculture