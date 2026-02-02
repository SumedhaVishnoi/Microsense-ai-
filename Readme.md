# Mussel Larvae Detection & Counting System 

It is a computer vision based web application that auutomatically detects and counts mussel larvae from microscopic images  using deep learning 

the system uses YOLO ( You look oonly once ) for high accuracy object detection combined with opencv for image preprocessing and enhancement. 

Users can upload images through a web browser and the AI model returns tthe estimated larvae count along with visual detection results. 

-----

# Features 
- upload microscopic images via browser 
- ai powered detection of tiny larvae objects 
- automatic larvae counting 
- visual bounding box overlay on detected larvae 
- works on chrome 
- fast and lightweight processing 
- runs on windows 

## Technology Stack 

### AI AND COMPUTER VISION 
-YOLO v8
- Pytorch 
- open cv 
- Numpy 

### Web application 
- Streamlit 

## Tools 
- LabelImg / Roboflow -- for data annnotation 

## Project Structure 
LarvaVision-AI/
│
├── dataset/
│ ├── images/
│ ├── labels/
│ └── dataset.yaml
│
├── training/
│ └── train_model.py
│
├── inference/
│ └── predict.py
│
├── app.py (Streamlit or API server)
│
├── models/
│ └── best.pt
│
├── requirements.txt
│
└── README.md

## How it works 
1) user uploads an image through web UI  
2) Image is preprocessed using opencv 
3) trained YOLO model detected objects 
4) system counts detected objects 
5) results displayed with bounding boxes 

-------------------


## Model training 
The YOLOv8 model is trained on annotated microscopic images of mussel larvae.

## Use cases 
- aquaculture research 
- biological studies 
- environmental monitoring 
- automated lab analysis 





