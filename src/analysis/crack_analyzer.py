import cv2
import numpy as np

class CrackAnalyzer:
    def __init__(self):
        pass
    
    def detect_edges(self, image):
        """检测图像边缘"""
        gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
        blurred = cv2.GaussianBlur(gray, (5, 5), 0)
        edges = cv2.Canny(blurred, 50, 150)
        return edges
    
    def find_contours(self, edges):
        """查找轮廓"""
        contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        return contours
    
    def analyze_crack(self, image):
        """分析裂缝特征"""
        edges = self.detect_edges(image)
        contours = self.find_contours(edges)
        
        crack_info = []
        
        for contour in contours:
            # 计算轮廓面积
            area = cv2.contourArea(contour)
            if area < 100:  # 过滤小轮廓
                continue
            
            # 计算轮廓周长
            perimeter = cv2.arcLength(contour, True)
            
            # 计算最小外接矩形
            x, y, w, h = cv2.boundingRect(contour)
            
            # 计算裂缝长度（近似为轮廓周长的一半）
            length = perimeter / 2
            
            # 计算裂缝宽度（近似为 bounding box 的最小边）
            width = min(w, h)
            
            # 裂缝严重程度评估
            severity = self.evaluate_severity(length, width, area)
            
            crack_info.append({
                'area': area,
                'length': length,
                'width': width,
                'position': (x, y, w, h),
                'severity': severity
            })
        
        return crack_info
    
    def evaluate_severity(self, length, width, area):
        """评估裂缝严重程度"""
        if width > 5 or length > 500 or area > 2000:
            return '严重'
        elif width > 2 or length > 200 or area > 500:
            return '中等'
        else:
            return '轻微'
    
    def classify_crack_type(self, contour):
        """分类裂缝类型"""
        # 计算轮廓的形状特征
        area = cv2.contourArea(contour)
        perimeter = cv2.arcLength(contour, True)
        
        if perimeter == 0:
            return '未知'
        
        # 计算圆形度
        circularity = 4 * np.pi * area / (perimeter ** 2)
        
        # 计算长宽比
        x, y, w, h = cv2.boundingRect(contour)
        aspect_ratio = float(w) / h if h != 0 else 0
        
        if circularity > 0.8:
            return '网状裂缝'
        elif aspect_ratio > 3:
            return '横向裂缝'
        elif aspect_ratio < 0.3:
            return '纵向裂缝'
        else:
            return '不规则裂缝'
    
    def visualize_cracks(self, image, crack_info):
        """可视化裂缝检测结果"""
        result = image.copy()
        
        for info in crack_info:
            x, y, w, h = info['position']
            severity = info['severity']
            
            # 根据严重程度设置颜色
            if severity == '严重':
                color = (255, 0, 0)  # 红色
            elif severity == '中等':
                color = (0, 255, 0)  # 绿色
            else:
                color = (0, 0, 255)  # 蓝色
            
            # 绘制边界框
            cv2.rectangle(result, (x, y), (x + w, y + h), color, 2)
            
            # 绘制标签
            label = f"{severity}: L={info['length']:.1f}, W={info['width']:.1f}"
            cv2.putText(result, label, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)
        
        return result
