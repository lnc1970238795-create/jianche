import os
from flask import Flask, request, render_template, redirect, url_for
from PIL import Image, ImageDraw, ImageFont
import base64
import io

# 获取当前文件所在目录的绝对路径
current_dir = os.path.dirname(os.path.abspath(__file__))
# 构建静态文件目录的绝对路径
static_dir = os.path.join(current_dir, 'static')

app = Flask(__name__, static_folder=static_dir, static_url_path='/static')
app.config['UPLOAD_FOLDER'] = os.path.join(static_dir, 'uploads')
app.config['RESULT_FOLDER'] = os.path.join(static_dir, 'results')

# 确保目录存在
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(app.config['RESULT_FOLDER'], exist_ok=True)

# 模拟裂缝检测结果
class MockCrackDetector:
    def detect_cracks(self, image_path):
        """模拟裂缝检测"""
        # 打开图像
        image = Image.open(image_path)
        
        # 创建检测结果图像
        result_image = image.copy()
        draw = ImageDraw.Draw(result_image)
        
        # 模拟绘制裂缝
        draw.rectangle([100, 100, 300, 120], outline='red', width=2)
        draw.rectangle([150, 150, 350, 170], outline='red', width=2)
        draw.rectangle([200, 200, 400, 220], outline='red', width=2)
        
        # 添加标签
        try:
            font = ImageFont.truetype('arial.ttf', 12)
        except:
            font = ImageFont.load_default()
        
        draw.text((100, 80), '裂缝 1', fill='red', font=font)
        draw.text((150, 130), '裂缝 2', fill='red', font=font)
        draw.text((200, 180), '裂缝 3', fill='red', font=font)
        
        return result_image
    
    def generate_trend_chart(self):
        """生成趋势图"""
        # 创建一个简单的趋势图
        chart = Image.new('RGB', (400, 300), color='white')
        draw = ImageDraw.Draw(chart)
        
        # 绘制坐标轴
        draw.line([50, 250, 350, 250], fill='black', width=2)
        draw.line([50, 250, 50, 50], fill='black', width=2)
        
        # 模拟数据点
        data = [10, 15, 12, 20, 18, 25, 22]
        points = [(50 + i * 40, 250 - d * 8) for i, d in enumerate(data)]
        
        # 绘制数据线
        for i in range(len(points) - 1):
            draw.line([points[i], points[i+1]], fill='blue', width=2)
        
        # 绘制数据点
        for point in points:
            draw.ellipse([point[0]-3, point[1]-3, point[0]+3, point[1]+3], fill='red')
        
        # 添加标签
        try:
            font = ImageFont.truetype('arial.ttf', 12)
        except:
            font = ImageFont.load_default()
        
        draw.text((200, 280), '时间', fill='black', font=font)
        draw.text((10, 150), '裂缝数量', fill='black', font=font, angle=90)
        
        return chart

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    if 'file' not in request.files:
        return redirect(request.url)
    
    file = request.files['file']
    if file.filename == '':
        return redirect(request.url)
    
    if file:
        # 保存上传的文件
        filename = file.filename
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # 模拟裂缝检测
        detector = MockCrackDetector()
        result_image = detector.detect_cracks(filepath)
        
        # 保存检测结果图像
        result_filename = f"result_{filename}"
        result_path = os.path.join(app.config['RESULT_FOLDER'], result_filename)
        result_image.save(result_path)
        
        # 生成趋势图
        trend_chart = detector.generate_trend_chart()
        trend_filename = f"trend_{filename}"
        trend_path = os.path.join(app.config['RESULT_FOLDER'], trend_filename)
        trend_chart.save(trend_path)
        
        # 模拟修复方案
        repair_plan = "## 修复方案\n\n"
        repair_plan += "### 裂缝类型：不规则裂缝\n"
        repair_plan += "### 严重程度：中等\n\n"
        repair_plan += "### 推荐材料：\n"
        repair_plan += "1. 环氧树脂\n"
        repair_plan += "   - 描述：高强度粘结材料，适用于中等裂缝的修复\n"
        repair_plan += "   - 施工方法：注射或涂刷\n"
        repair_plan += "   - 成本：中\n"
        repair_plan += "   - 工期：4-5天\n\n"
        repair_plan += "### 施工步骤：\n"
        repair_plan += "1. 清理裂缝表面，去除灰尘和松散物质\n"
        repair_plan += "2. 对裂缝进行预处理，确保表面干燥清洁\n"
        repair_plan += "3. 按照材料说明进行施工\n"
        repair_plan += "4. 施工后进行养护，确保修复效果\n"
        
        return render_template('result.html', 
                           original_image=url_for('static', filename=f'uploads/{filename}'),
                           result_image=url_for('static', filename=f'results/{result_filename}'),
                           trend_image=url_for('static', filename=f'results/{trend_filename}'),
                           repair_plan=repair_plan)

if __name__ == '__main__':
    app.run(debug=True)
