#!/usr/bin/env python3
"""
多参数独立字段示例文件
演示如何使用新的独立参数字段配置

使用方式：
1. 在Dify界面中可以看到参数1-参数10共10个独立字段
2. 用户可以根据需要填写任意数量的参数字段
3. 每个参数字段都是独立的插入变量，可以接收工作流中上一步的输出

参数配置示例：
- 参数1 (arg1): 可以填写字符串、数字或JSON
- 参数2 (arg2): 同样支持各种数据类型
- 参数3-10: 根据需要选择性填写
"""

# 示例1: 处理用户基本信息（3个参数）
def example1_main(name, age, city):
    """
    示例函数：处理用户基本信息

    在Dify中配置：
    - 参数1 (arg1): 张三
    - 参数2 (arg2): 25
    - 参数3 (arg3): 北京
    - 参数4-10: 留空
    """
    return {
        "message": f"用户 {name} 今年 {age} 岁，住在 {city}",
        "user_info": {
            "name": name,
            "age": int(age) if str(age).isdigit() else age,
            "city": city,
            "is_adult": int(age) >= 18 if str(age).isdigit() else False
        }
    }

# 示例2: 处理复杂JSON对象（2个参数）
def example2_main(user_data, config):
    """
    示例函数：处理复杂对象

    在Dify中配置：
    - 参数1 (arg1): {"name": "李四", "skills": ["Python", "JavaScript"]}
    - 参数2 (arg2): {"format": "detailed", "include_stats": true}
    - 参数3-10: 留空
    """
    import json

    # 解析JSON字符串
    if isinstance(user_data, str):
        user_data = json.loads(user_data)
    if isinstance(config, str):
        config = json.loads(config)

    name = user_data.get("name", "Unknown")
    skills = user_data.get("skills", [])
    format_type = config.get("format", "simple")
    include_stats = config.get("include_stats", False)

    result = {
        "user": name,
        "skills_count": len(skills),
        "skills": skills
    }

    if format_type == "detailed":
        result["details"] = {
            "has_programming_skills": any("Python" in skill or "JavaScript" in skill for skill in skills),
            "skill_level": "高级" if len(skills) > 3 else "初级"
        }

    if include_stats:
        result["stats"] = {
            "total_skills": len(skills),
            "skill_categories": list(set(skill.split()[0] if " " in skill else skill for skill in skills))
        }

    return result

# 示例3: 数学计算（多个数字参数）
def example3_main(num1, num2, operation="add"):
    """
    示例函数：数学计算

    在Dify中配置：
    - 参数1 (arg1): 10
    - 参数2 (arg2): 5
    - 参数3 (arg3): multiply
    - 参数4-10: 留空
    """
    # 确保数字类型
    n1 = float(num1) if isinstance(num1, str) else num1
    n2 = float(num2) if isinstance(num2, str) else num2

    if operation == "add":
        result = n1 + n2
        op_name = "加法"
    elif operation == "subtract":
        result = n1 - n2
        op_name = "减法"
    elif operation == "multiply":
        result = n1 * n2
        op_name = "乘法"
    elif operation == "divide":
        result = n1 / n2 if n2 != 0 else "除零错误"
        op_name = "除法"
    else:
        result = f"未知操作: {operation}"
        op_name = "错误"

    return {
        "operation": op_name,
        "input": {"num1": n1, "num2": n2},
        "result": result
    }

# 示例4: 处理数组数据（2个参数）
def example4_main(numbers, operation="sum"):
    """
    示例函数：数组数据处理

    在Dify中配置：
    - 参数1 (arg1): [1, 2, 3, 4, 5]
    - 参数2 (arg2): average
    - 参数3-10: 留空
    """
    import json

    # 解析数组
    if isinstance(numbers, str):
        numbers = json.loads(numbers)

    if operation == "sum":
        result = sum(numbers)
        op_name = "求和"
    elif operation == "average":
        result = sum(numbers) / len(numbers) if numbers else 0
        op_name = "平均值"
    elif operation == "max":
        result = max(numbers) if numbers else None
        op_name = "最大值"
    elif operation == "min":
        result = min(numbers) if numbers else None
        op_name = "最小值"
    else:
        result = numbers
        op_name = "原数组"

    return {
        "operation": op_name,
        "input": numbers,
        "result": result,
        "count": len(numbers)
    }

# 示例5: 可变参数数量处理
def example5_main(*args):
    """
    示例函数：处理任意数量的参数

    在Dify中配置：
    - 参数1 (arg1): hello
    - 参数2 (arg2): 123
    - 参数3 (arg3): {"key": "value"}
    - 参数4 (arg4): [1, 2, 3]
    - 参数5-10: 根据需要填写
    """
    import json

    processed_args = []
    for i, arg in enumerate(args, 1):
        # 尝试解析JSON，失败则保持原值
        if isinstance(arg, str):
            try:
                parsed = json.loads(arg)
                processed_args.append({"position": i, "original": arg, "parsed": parsed, "type": type(parsed).__name__})
            except json.JSONDecodeError:
                processed_args.append({"position": i, "original": arg, "parsed": arg, "type": "string"})
        else:
            processed_args.append({"position": i, "original": arg, "parsed": arg, "type": type(arg).__name__})

    return {
        "total_args": len(args),
        "args_details": processed_args,
        "summary": f"接收到 {len(args)} 个参数，包含多种数据类型"
    }

# 示例6: 文本处理（多个字符串参数）
def example6_main(text1, text2, operation="concat", separator=" "):
    """
    示例函数：文本处理

    在Dify中配置：
    - 参数1 (arg1): Hello
    - 参数2 (arg2): World
    - 参数3 (arg3): concat
    - 参数4 (arg4): _
    - 参数5-10: 留空
    """
    if operation == "concat":
        result = f"{text1}{separator}{text2}"
        op_name = "连接"
    elif operation == "compare":
        result = text1 == text2
        op_name = "比较"
    elif operation == "length":
        result = {"text1_length": len(text1), "text2_length": len(text2)}
        op_name = "长度统计"
    elif operation == "upper":
        result = {"text1_upper": text1.upper(), "text2_upper": text2.upper()}
        op_name = "转大写"
    else:
        result = {"text1": text1, "text2": text2}
        op_name = "原样返回"

    return {
        "operation": op_name,
        "input": {"text1": text1, "text2": text2, "separator": separator},
        "result": result
    }

# 示例7: 无参数函数
def example7_main():
    """
    示例函数：无参数

    在Dify中配置：
    - 所有参数字段都留空
    """
    import datetime
    return {
        "message": "这是一个无参数函数",
        "timestamp": datetime.datetime.now().isoformat(),
        "info": "当所有参数字段都为空时，函数将以无参数方式调用"
    }

# 主函数选择器（这个不是实际使用的main函数，只是用于演示）
def main(*args):
    """
    根据参数选择不同的示例函数
    实际使用时，请将具体的示例函数内容复制到main函数中
    """
    if not args:
        return example7_main()

    example_num = args[0] if args else 7

    try:
        example_num = int(example_num)
    except (ValueError, TypeError):
        example_num = 1

    if example_num == 1 and len(args) >= 3:
        return example1_main(args[0], args[1], args[2])
    elif example_num == 2 and len(args) >= 2:
        return example2_main(args[0], args[1])
    elif example_num == 3 and len(args) >= 2:
        operation = args[2] if len(args) > 2 else "add"
        return example3_main(args[0], args[1], operation)
    elif example_num == 4 and len(args) >= 1:
        operation = args[1] if len(args) > 1 else "sum"
        return example4_main(args[0], operation)
    elif example_num == 5:
        return example5_main(*args)
    elif example_num == 6 and len(args) >= 2:
        operation = args[2] if len(args) > 2 else "concat"
        separator = args[3] if len(args) > 3 else " "
        return example6_main(args[0], args[1], operation, separator)
    else:
        return example7_main()

"""
使用说明：

1. 基本参数配置：
   - 参数1 (arg1): 张三
   - 参数2 (arg2): 25
   - 参数3 (arg3): 北京

2. JSON对象参数：
   - 参数1 (arg1): {"name": "用户", "age": 30}
   - 参数2 (arg2): {"format": "detailed"}

3. 数组参数：
   - 参数1 (arg1): [1, 2, 3, 4, 5]
   - 参数2 (arg2): average

4. 混合类型参数：
   - 参数1 (arg1): hello
   - 参数2 (arg2): 123
   - 参数3 (arg3): true
   - 参数4 (arg4): {"test": "value"}

优势：
- 每个参数字段都是独立的插入变量，可以接收工作流中上一步的输出
- 用户可以在Dify界面中直观地看到每个参数字段
- 支持任意数量的参数（1-10个），用户按需填写
- 更符合Dify的使用习惯和界面设计
- 便于调试和参数管理
"""
