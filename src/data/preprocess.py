import cv2
import numpy as np
import os
from albumentations import (Compose, RandomRotate90, Flip, Transpose, OneOf, CLAHE, 
                           RandomBrightnessContrast, Blur, GaussNoise, 
                           HorizontalFlip, VerticalFlip, Resize)

class DataPreprocessor:
    def __init__(self, image_size=(256, 256)):
        self.image_size = image_size
        self.transform = Compose([
            Resize(image_size[0], image_size[1]),
            OneOf([
                RandomRotate90(),
                Flip(),
                Transpose(),
                HorizontalFlip(),
                VerticalFlip(),
            ], p=0.5),
            OneOf([
                CLAHE(clip_limit=2),
                RandomBrightnessContrast(),
                Blur(),
                GaussNoise(),
            ], p=0.5),
        ])
    
    def preprocess_image(self, image_path):
        """预处理单个图像"""
        try:
            image = cv2.imread(image_path)
            image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
            augmented = self.transform(image=image)
            return augmented['image']
        except Exception as e:
            print(f"Error processing image {image_path}: {e}")
            return None
    
    def preprocess_directory(self, input_dir, output_dir):
        """预处理整个目录的图像"""
        os.makedirs(output_dir, exist_ok=True)
        
        for filename in os.listdir(input_dir):
            if filename.endswith(('.jpg', '.jpeg', '.png')):
                input_path = os.path.join(input_dir, filename)
                output_path = os.path.join(output_dir, filename)
                
                processed_image = self.preprocess_image(input_path)
                if processed_image is not None:
                    cv2.imwrite(output_path, cv2.cvtColor(processed_image, cv2.COLOR_RGB2BGR))
                    print(f"Processed: {filename}")
    
    def create_dataset(self, input_dir, output_file):
        """创建训练数据集"""
        images = []
        labels = []
        
        for root, dirs, files in os.walk(input_dir):
            for file in files:
                if file.endswith(('.jpg', '.jpeg', '.png')):
                    image_path = os.path.join(root, file)
                    image = self.preprocess_image(image_path)
                    if image is not None:
                        images.append(image)
                        # 从目录名获取标签
                        label = os.path.basename(root)
                        labels.append(label)
        
        dataset = {'images': np.array(images), 'labels': np.array(labels)}
        np.save(output_file, dataset)
        print(f"Dataset saved to {output_file}")

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description='Preprocess crack images')
    parser.add_argument('--input', type=str, required=True, help='Input directory')
    parser.add_argument('--output', type=str, required=True, help='Output directory')
    parser.add_argument('--size', type=int, nargs=2, default=[256, 256], help='Image size')
    
    args = parser.parse_args()
    
    preprocessor = DataPreprocessor(image_size=args.size)
    preprocessor.preprocess_directory(args.input, args.output)
