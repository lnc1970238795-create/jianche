import numpy as np
import os
from sklearn.model_selection import train_test_split
from .model import CrackDetectionModel

class ModelTrainer:
    def __init__(self, dataset_path, model_save_path):
        self.dataset_path = dataset_path
        self.model_save_path = model_save_path
        self.model = None
    
    def load_dataset(self):
        """加载数据集"""
        dataset = np.load(self.dataset_path, allow_pickle=True).item()
        images = dataset['images']
        labels = dataset['labels']
        
        # 标签编码
        label_map = {label: i for i, label in enumerate(np.unique(labels))}
        encoded_labels = np.array([label_map[label] for label in labels])
        
        # 数据归一化
        images = images.astype('float32') / 255.0
        
        return images, encoded_labels, label_map
    
    def split_dataset(self, images, labels, test_size=0.2):
        """分割数据集"""
        return train_test_split(images, labels, test_size=test_size, random_state=42)
    
    def train(self, epochs=50, batch_size=32):
        """训练模型"""
        # 加载数据
        images, labels, label_map = self.load_dataset()
        
        # 分割数据
        X_train, X_val, y_train, y_val = self.split_dataset(images, labels)
        
        # 创建模型
        num_classes = len(np.unique(labels))
        self.model = CrackDetectionModel(num_classes=num_classes)
        
        # 训练模型
        history = self.model.train(X_train, y_train, X_val, y_val, epochs=epochs, batch_size=batch_size)
        
        # 保存模型
        os.makedirs(os.path.dirname(self.model_save_path), exist_ok=True)
        self.model.save(self.model_save_path)
        
        # 保存标签映射
        label_map_path = os.path.join(os.path.dirname(self.model_save_path), 'label_map.npy')
        np.save(label_map_path, label_map)
        
        print(f"Model saved to {self.model_save_path}")
        print(f"Label map saved to {label_map_path}")
        
        return history

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description='Train crack detection model')
    parser.add_argument('--dataset', type=str, required=True, help='Path to dataset')
    parser.add_argument('--model', type=str, required=True, help='Path to save model')
    parser.add_argument('--epochs', type=int, default=50, help='Number of epochs')
    parser.add_argument('--batch_size', type=int, default=32, help='Batch size')
    
    args = parser.parse_args()
    
    trainer = ModelTrainer(args.dataset, args.model)
    trainer.train(epochs=args.epochs, batch_size=args.batch_size)
