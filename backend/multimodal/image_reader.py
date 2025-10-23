from PIL import Image
import torch, torchvision.transforms as T
def describe_image(path):
    img = Image.open(path)
    transform = T.Compose([T.Resize((224,224)), T.ToTensor()])
    tensor = transform(img).unsqueeze(0)
    return f"Processed image {path} -> tensor shape {tensor.shape}"
