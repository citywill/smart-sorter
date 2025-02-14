import os
import json
from typing import List, Dict
from pathlib import Path

PROMPTS_DIR = Path(__file__).parent / "prompts"

def read_prompts() -> List[Dict]:
    """
    读取所有提示词
    返回: 包含所有提示词信息的列表
    """
    prompts = []
    if not PROMPTS_DIR.exists():
        return prompts
    
    for prompt_dir in PROMPTS_DIR.iterdir():
        if not prompt_dir.is_dir():
            continue
            
        prompt_info = {
            "name": prompt_dir.name,
            "classification_prompt": "",
            "entity_extraction_prompt": ""
        }
        
        # 读取分类提示词
        class_file = prompt_dir / "classification.txt"
        if class_file.exists():
            prompt_info["classification_prompt"] = class_file.read_text(encoding='utf-8')
            
        # 读取实体提取提示词
        entity_file = prompt_dir / "entity_extraction.txt"
        if entity_file.exists():
            prompt_info["entity_extraction_prompt"] = entity_file.read_text(encoding='utf-8')
            
        prompts.append(prompt_info)
    
    return prompts

def create_prompt(name: str, classification_prompt: str, entity_extraction_prompt: str) -> bool:
    """
    创建新的提示词
    参数:
        name: 提示词名称
        classification_prompt: 分类提示词
        entity_extraction_prompt: 实体提取提示词
    返回:
        bool: 是否创建成功
    """
    prompt_dir = PROMPTS_DIR / name
    if prompt_dir.exists():
        raise ValueError(f"提示词 '{name}' 已存在")
    
    # 创建提示词目录
    prompt_dir.mkdir(parents=True, exist_ok=True)
    
    # 写入分类提示词
    if classification_prompt:
        (prompt_dir / "classification.txt").write_text(classification_prompt, encoding='utf-8')
    
    # 写入实体提取提示词
    if entity_extraction_prompt:
        (prompt_dir / "entity_extraction.txt").write_text(entity_extraction_prompt, encoding='utf-8')
    
    return True

def update_prompt(name: str, classification_prompt: str, entity_extraction_prompt: str) -> bool:
    """
    更新已存在的提示词
    参数:
        name: 提示词名称
        classification_prompt: 分类提示词
        entity_extraction_prompt: 实体提取提示词
    返回:
        bool: 是否更新成功
    """
    prompt_dir = PROMPTS_DIR / name
    if not prompt_dir.exists():
        raise ValueError(f"提示词 '{name}' 不存在")
    
    # 更新分类提示词
    class_file = prompt_dir / "classification.txt"
    if classification_prompt:
        class_file.write_text(classification_prompt, encoding='utf-8')
    
    # 更新实体提取提示词
    entity_file = prompt_dir / "entity_extraction.txt"
    if entity_extraction_prompt:
        entity_file.write_text(entity_extraction_prompt, encoding='utf-8')
    
    return True

def delete_prompt(name: str) -> bool:
    """
    删除提示词
    参数:
        name: 提示词名称
    返回:
        bool: 是否删除成功
    """
    prompt_dir = PROMPTS_DIR / name
    if not prompt_dir.exists():
        raise ValueError(f"提示词 '{name}' 不存在")
    
    # 删除提示词文件
    for file in prompt_dir.iterdir():
        file.unlink()
    
    # 删除提示词目录
    prompt_dir.rmdir()
    
    return True
