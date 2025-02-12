"""
测试程序 - 批量处理数据文件
"""

import json
import os
from pathlib import Path
from detectors.fake_goods import FakeGoodsDetector

def ensure_dir(directory: str):
    """确保目录存在，如果不存在则创建"""
    Path(directory).mkdir(parents=True, exist_ok=True)

def process_file(detector: FakeGoodsDetector, input_file: str):
    """
    处理单个输入文件
    
    Args:
        detector: FakeGoodsDetector实例
        input_file: 输入文件路径
    """
    # 获取文件名（不含扩展名）作为输出文件的前缀
    file_prefix = Path(input_file).stem
    
    # 确保输出目录存在
    output_dir = "output"
    ensure_dir(output_dir)
    
    print(f"处理文件: {input_file}")
    
    # 读取并处理文件
    with open(input_file, 'r', encoding='utf-8') as f:
        for line_num, line in enumerate(f, 1):
            try:
                # 解析JSON行
                data = json.loads(line.strip())
                content = data.get('content')
                
                if not content:
                    print(f"警告: 第{line_num}行没有content字段")
                    continue
                
                # 生成分析报告
                report = detector.generate_report(content)
                
                # 添加原始内容
                output_data = {
                    "time": report["time"],
                    "input": data,  # 添加原始内容
                    "output": report["data"]
                }
                
                # 构建输出文件名
                output_file = os.path.join(output_dir, f"{file_prefix}_{line_num:03d}.json")
                
                # 保存结果
                with open(output_file, 'w', encoding='utf-8') as out_f:
                    json.dump(output_data, out_f, ensure_ascii=False, indent=2)
                
                print(f"已处理第{line_num}行，结果保存至: {output_file}")
                
            except json.JSONDecodeError:
                print(f"错误: 第{line_num}行不是有效的JSON")
            except Exception as e:
                print(f"处理第{line_num}行时出错: {str(e)}")

def main():
    # 初始化检测器
    detector = FakeGoodsDetector()
    
    # 获取data目录下的所有txt文件
    # data_dir = "data"
    # for root, _, files in os.walk(data_dir):
    #     for file in files:
    #         if file.endswith('.txt'):
    #             input_file = os.path.join(root, file)
    #             process_file(detector, input_file)

    # 筛查特定文件下的数据
    input_file = "data/data_odl_complaintsReport_20250211160827/data_odl_complaintsReport_002.txt"
    process_file(detector, input_file)

if __name__ == "__main__":
    main()