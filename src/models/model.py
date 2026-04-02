import tensorflow as tf
import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout

class CrackDetectionModel:
    def __init__(self, input_shape=(256, 256, 3), num_classes=2):
        self.input_shape = input_shape
        self.num_classes = num_classes
        self.model = self.build_model()
    
    def build_model(self):
        """构建卷积神经网络模型"""
        model = Sequential([
            # 第一层卷积
            Conv2D(32, (3, 3), activation='relu', input_shape=self.input_shape),
            MaxPooling2D((2, 2)),
            
            # 第二层卷积
            Conv2D(64, (3, 3), activation='relu'),
            MaxPooling2D((2, 2)),
            
            # 第三层卷积
            Conv2D(128, (3, 3), activation='relu'),
            MaxPooling2D((2, 2)),
            
            # 第四层卷积
            Conv2D(256, (3, 3), activation='relu'),
            MaxPooling2D((2, 2)),
            
            # 扁平化
            Flatten(),
            
            # 全连接层
            Dense(512, activation='relu'),
            Dropout(0.5),
            
            # 输出层
            Dense(self.num_classes, activation='softmax')
        ])
        
        model.compile(
            optimizer='adam',
            loss='sparse_categorical_crossentropy',
            metrics=['accuracy']
        )
        
        return model
    
    def train(self, X_train, y_train, X_val, y_val, epochs=50, batch_size=32):
        """训练模型"""
        history = self.model.fit(
            X_train, y_train,
            validation_data=(X_val, y_val),
            epochs=epochs,
            batch_size=batch_size,
            verbose=1
        )
        return history
    
    def save(self, model_path):
        """保存模型"""
        self.model.save(model_path)
    
    def load(self, model_path):
        """加载模型"""
        self.model = tf.keras.models.load_model(model_path)
    
    def predict(self, image):
        """预测图像"""
        if image.shape != self.input_shape:
            image = tf.image.resize(image, self.input_shape[:2])
        image_batch = np.array([image])
        return self.model.predict(image_batch)
