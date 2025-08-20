## Dify Python 自定义代码执行器插件

**Author:** xupengyi **Version:** 0.0.1 **Type:** tool

### 功能描述

这个插件能够让你在 Dify 工作流中执行自定义的 Python
代码。它支持多个独立的插入变量参数，执行你自定义的 `main`
函数，并返回处理后的结果。用户可以根据需要使用1-10个参数，每个参数都是独立的插入变量。

### 主要特性

- ✅ **动态代码执行**：支持运行时执行用户自定义的 Python 函数
- ✅ **多参数支持**：支持1-10个独立的插入变量参数，用户可按需添加和删除
- ✅
  **灵活的数据传递**：每个参数都支持插入变量，自动解析JSON格式或保持字符串格式
- ✅ **安全执行环境**：提供受限的执行环境，防止恶意代码执行
- ✅ **错误处理**：完善的错误捕获和异常处理机制
- ✅ **输出捕获**：捕获函数执行过程中的 print 输出
- ✅ **多语言支持**：支持中文、英文、葡萄牙语界面

### 使用方法

#### 1. 自定义代码格式

你的自定义代码必须包含一个名为 `main` 的函数。函数可以接受1-10个参数：

**多参数版本（推荐）：**

```python
def main(arg1, arg2, arg3):  # 可以是1-10个参数
    # 你的自定义逻辑
    return {
        "result": f"处理了参数: {arg1}, {arg2}, {arg3}"
    }
```

**可变参数版本：**

```python
def main(*args):  # 接受任意数量的参数
    # 你的自定义逻辑
    return {
        "total_args": len(args),
        "args": list(args)
    }
```

**无参数版本：**

```python
def main():
    # 无需输入参数的逻辑
    return {
        "result": "无参数执行完成"
    }
```

#### 2. 参数配置方式

使用独立的参数字段配置，每个参数都是独立的插入变量：

**参数字段：** 参数1 (arg1) 到 参数10 (arg10)，用户可按需配置

**示例 1：两个数字的数学运算**

```python
def main(num1, num2):
    return {
        "sum": num1 + num2,
        "difference": num1 - num2,
        "product": num1 * num2,
        "quotient": num1 / num2 if num2 != 0 else "除零错误"
    }
```

**参数配置：**

- 参数1 (arg1): `10`
- 参数2 (arg2): `5`

**示例 2：字符串拼接和处理**

```python
def main(name, age, city):
    return {
        "message": f"你好，{name}！",
        "info": f"{name}今年{age}岁，来自{city}",
        "name_length": len(name),
        "is_adult": age >= 18
    }
```

**参数配置：**

- 参数1 (arg1): `张三`
- 参数2 (arg2): `25`
- 参数3 (arg3): `北京`

**示例 3：复杂对象处理**

```python
def main(user_data, config):
    name = user_data.get("name", "Unknown")
    skills = user_data.get("skills", [])
    format_type = config.get("format", "simple")

    result = {
        "user": name,
        "skills_count": len(skills),
        "skills": skills
    }

    if format_type == "detailed":
        result["details"] = {
            "has_programming_skills": any("Python" in skill for skill in skills),
            "skill_level": "高级" if len(skills) > 3 else "初级"
        }

    return result
```

**参数配置：**

- 参数1 (arg1): `{"name": "李四", "skills": ["Python", "JavaScript", "Go"]}`
- 参数2 (arg2): `{"format": "detailed"}`

**示例 4：数组数据处理**

```python
def main(numbers, operation="sum"):
    if operation == "sum":
        result = sum(numbers)
        op_name = "求和"
    elif operation == "average":
        result = sum(numbers) / len(numbers) if numbers else 0
        op_name = "平均值"
    elif operation == "max":
        result = max(numbers) if numbers else None
        op_name = "最大值"
    else:
        result = numbers
        op_name = "原数组"

    return {
        "operation": op_name,
        "input": numbers,
        "result": result,
        "count": len(numbers)
    }
```

**参数配置：**

- 参数1 (arg1): `[1, 2, 3, 4, 5]`
- 参数2 (arg2): `average`

**示例 5：任意数量参数**

```python
def main(*args):
    return {
        "total_args": len(args),
        "args": list(args),
        "arg_types": [type(arg).__name__ for arg in args],
        "summary": f"接收到 {len(args)} 个参数"
    }
```

**参数配置：**

- 参数1 (arg1): `hello`
- 参数2 (arg2): `123`
- 参数3 (arg3): `true`
- 参数4 (arg4): `{"test": "value"}`
- 参数5 (arg5): `[1, 2, 3]`

#### 3. 在 Dify 中配置

1. **自定义Python代码**：在此字段中输入你的 `main` 函数代码
2. **参数字段**：使用独立的参数字段输入参数，支持1-10个参数：

   **可用参数字段：**
   - 参数1 (arg1) - 传递给main函数的第1个参数
   - 参数2 (arg2) - 传递给main函数的第2个参数
   - 参数3 (arg3) - 传递给main函数的第3个参数
   - ... (依此类推到参数10)

   **支持的数据类型：**
   - 字符串：`Hello World`、`测试文本`
   - 数字：`123`、`45.67`、`-10`
   - 布尔值：`true`、`false`
   - JSON对象：`{"name": "张三", "age": 25}`
   - JSON数组：`[1, 2, 3]`、`["a", "b", "c"]`

   **参数使用说明：**
   - 每个参数字段都是独立的插入变量，可以接收工作流中上一步的输出
   - 只需要填写你函数实际使用的参数字段，空的参数会被忽略
   - 参数按顺序传递给main函数 (arg1→第1个参数，arg2→第2个参数，以此类推)
   - 系统会自动尝试解析JSON格式，解析失败则保持为字符串

#### 4. 参数格式示例总结

| 用途             | 参数配置示例                                       | 说明                   |
| ---------------- | -------------------------------------------------- | ---------------------- |
| 无参数           | 不填写任何参数字段                                 | 调用无参数的main()函数 |
| 单个字符串       | arg1: `hello`                                      | 传递一个字符串参数     |
| 多个数字         | arg1: `1`, arg2: `2`, arg3: `3.14`                 | 传递多个数字参数       |
| 字符串和数字混合 | arg1: `张三`, arg2: `25`, arg3: `北京`             | 混合不同基本类型       |
| 对象参数         | arg1: `{"name": "用户", "age": 30}`                | 传递复杂对象           |
| 数组参数         | arg1: `[1, 2, 3]`, arg2: `sum`                     | 传递数组和配置         |
| 复杂混合         | arg1: `text`, arg2: `42`, arg3: `{"config": true}` | 多种类型组合           |

#### 5. 可用的模块和函数

出于安全考虑，插件只允许使用以下模块和函数：

**内置函数：**

- `abs`, `all`, `any`, `bool`, `dict`, `enumerate`, `filter`
- `float`, `int`, `len`, `list`, `map`, `max`, `min`, `range`
- `round`, `set`, `sorted`, `str`, `sum`, `tuple`, `type`, `zip`
- `isinstance`, `hasattr`, `getattr`, `setattr`, `print`, `repr`

**可用模块：**

- `json` - JSON 数据处理
- `math` - 数学运算
- `re` - 正则表达式
- `datetime` - 日期时间处理

### 返回格式

执行成功时，插件返回：

```json
{
  "success": true,
  "result": {
    "data": "用户函数的返回值",
    "stdout": "print 输出内容（如果有的话）",
    "stderr": "错误输出（如果有的话）"
  },
  "input_args": { "arg1": "第一个参数值", "arg2": "第二个参数值" },
  "args_count": 2
}
```

执行失败时，插件返回：

```json
{
  "success": false,
  "error": "错误信息",
  "traceback": "详细的错误堆栈"
}
```

### 安全说明

- 代码执行在受限环境中进行，无法访问文件系统、网络或系统功能
- 不支持导入任意第三方模块，只能使用预设的安全模块
- 执行时间有限制，防止无限循环或死锁

### 开发和测试

查看 `example_multi_parameters.py`
文件了解更多多参数独立字段的使用示例和测试用例。

### 版本更新

**v0.0.2 (最新)**

- ✨ 扩展参数支持到10个独立的插入变量字段（arg1-arg10）
- ✨ 每个参数都是独立的插入变量，用户可按需添加和删除
- ✨ 改进了参数解析逻辑，更好地处理各种数据类型
- 📚 更新了文档和示例，提供了详细的使用指南

**v0.0.1**

- 基础的 Python 代码执行功能
- 支持5个参数（arg1-arg5）

### 许可证

请参阅 [PRIVACY.md](PRIVACY.md) 了解隐私政策相关信息。
