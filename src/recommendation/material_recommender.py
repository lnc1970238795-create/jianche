class MaterialRecommender:
    def __init__(self):
        # 修复材料知识库
        self.material_database = {
            '轻微': {
                '网状裂缝': ['丙烯酸乳液', '弹性腻子'],
                '横向裂缝': ['丙烯酸乳液', '弹性密封胶'],
                '纵向裂缝': ['丙烯酸乳液', '弹性密封胶'],
                '不规则裂缝': ['丙烯酸乳液', '弹性腻子']
            },
            '中等': {
                '网状裂缝': ['环氧树脂', '聚合物砂浆'],
                '横向裂缝': ['环氧树脂', '弹性密封胶'],
                '纵向裂缝': ['环氧树脂', '弹性密封胶'],
                '不规则裂缝': ['环氧树脂', '聚合物砂浆']
            },
            '严重': {
                '网状裂缝': ['碳纤维布', '环氧砂浆'],
                '横向裂缝': ['碳纤维布', '环氧砂浆'],
                '纵向裂缝': ['碳纤维布', '环氧砂浆'],
                '不规则裂缝': ['碳纤维布', '环氧砂浆']
            }
        }
        
        # 材料详细信息
        self.material_details = {
            '丙烯酸乳液': {
                'description': '水性环保材料，适用于轻微裂缝的修复',
                'application': '直接涂刷或喷涂',
                'cost': '低',
                'duration': '1-2天'
            },
            '弹性腻子': {
                'description': '具有良好的弹性，适用于轻微裂缝的填充',
                'application': '批刮填充',
                'cost': '低',
                'duration': '2-3天'
            },
            '弹性密封胶': {
                'description': '具有良好的弹性和粘结力，适用于中等裂缝',
                'application': '注射填充',
                'cost': '中',
                'duration': '3-4天'
            },
            '环氧树脂': {
                'description': '高强度粘结材料，适用于中等裂缝的修复',
                'application': '注射或涂刷',
                'cost': '中',
                'duration': '4-5天'
            },
            '聚合物砂浆': {
                'description': '具有良好的抗裂性能，适用于中等裂缝的修复',
                'application': '批刮填充',
                'cost': '中',
                'duration': '3-5天'
            },
            '碳纤维布': {
                'description': '高强度材料，适用于严重裂缝的加固',
                'application': '粘贴加固',
                'cost': '高',
                'duration': '5-7天'
            },
            '环氧砂浆': {
                'description': '高强度修补材料，适用于严重裂缝的修复',
                'application': '填充修补',
                'cost': '高',
                'duration': '5-7天'
            }
        }
    
    def recommend_materials(self, crack_info, crack_type):
        """根据裂缝信息推荐修复材料"""
        if not crack_info:
            return []
        
        # 确定最严重的裂缝等级
        max_severity = max(info['severity'] for info in crack_info)
        
        # 根据严重程度和裂缝类型推荐材料
        recommended_materials = self.material_database.get(max_severity, {}).get(crack_type, [])
        
        # 获取材料详细信息
        recommendations = []
        for material in recommended_materials:
            details = self.material_details.get(material, {})
            recommendations.append({
                'material': material,
                'description': details.get('description', ''),
                'application': details.get('application', ''),
                'cost': details.get('cost', ''),
                'duration': details.get('duration', '')
            })
        
        return recommendations
    
    def generate_repair_plan(self, crack_info, crack_type):
        """生成修复方案"""
        materials = self.recommend_materials(crack_info, crack_type)
        
        if not materials:
            return "暂无推荐方案"
        
        plan = f"## 修复方案\n\n"
        plan += f"### 裂缝类型：{crack_type}\n"
        plan += f"### 严重程度：{max(info['severity'] for info in crack_info)}\n\n"
        plan += "### 推荐材料：\n"
        
        for i, material in enumerate(materials, 1):
            plan += f"{i}. {material['material']}\n"
            plan += f"   - 描述：{material['description']}\n"
            plan += f"   - 施工方法：{material['application']}\n"
            plan += f"   - 成本：{material['cost']}\n"
            plan += f"   - 工期：{material['duration']}\n\n"
        
        plan += "### 施工步骤：\n"
        plan += "1. 清理裂缝表面，去除灰尘和松散物质\n"
        plan += "2. 对裂缝进行预处理，确保表面干燥清洁\n"
        plan += "3. 按照材料说明进行施工\n"
        plan += "4. 施工后进行养护，确保修复效果\n"
        
        return plan
