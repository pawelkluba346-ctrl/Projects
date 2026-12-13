from ultralytics import YOLO
    
model = YOLO("yolo11n.pt")
     
results = model("motorcycle.jpg")
    
results[0].show()
    
results[0].save(filename="resultmotorcycle.jpg")
