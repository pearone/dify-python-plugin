## Dify Python 自定义代码执行器插件

**Author:** xupengyi **Version:** 0.0.1 **Type:** tool

### 功能描述

这个插件能够让你在 Dify 工作流中执行自定义的 Python
代码。它会接收上一步的所有数据作为参数，执行你自定义的 `main`
函数，并返回处理后的结果。

### 主要特性

- ✅ **动态代码执行**：支持运行时执行用户自定义的 Python 函数
- ✅ **数据传递**：自动将上一步的输出作为参数传递给自定义函数
- ✅ **安全执行环境**：提供受限的执行环境，防止恶意代码执行
- ✅ **错误处理**：完善的错误捕获和异常处理机制
- ✅ **输出捕获**：捕获函数执行过程中的 print 输出
- ✅ **多语言支持**：支持中文、英文、葡萄牙语界面

### 使用方法

#### 1. 自定义代码格式

你的自定义代码必须包含一个名为 `main` 的函数，该函数接受一个 `args` 参数：

```python
def main(args):
    # 你的自定义逻辑
    return {
        "result": "处理后的数据"
    }
```

#### 2. 基础使用示例

**示例 1：简单数据处理**

```python
def main(args):
    return {
        "processed_data": args,
        "count": len(args) if isinstance(args, (list, dict, str)) else 1,
        "message": "数据处理完成"
    }
```

**示例 2：数学计算**

```python
import math

def main(args):
    if isinstance(args, dict) and 'numbers' in args:
        numbers = args['numbers']
        if isinstance(numbers, list):
            total = sum(numbers)
            average = total / len(numbers) if numbers else 0
            return {
                "total": total,
                "average": average,
                "sqrt_total": math.sqrt(total) if total >= 0 else None
            }
    return {"error": "需要包含 'numbers' 字段的输入数据"}
```

**示例 3：文本处理**

```python
import re

def main(args):
    if isinstance(args, dict) and 'text' in args:
        text = str(args['text'])
        return {
            "char_count": len(text),
            "word_count": len(text.split()),
            "emails": re.findall(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', text),
            "upper_case": text.upper()
        }
    return {"error": "需要包含 'text' 字段的输入数据"}
```

#### 3. 在 Dify 中配置

1. **自定义Python代码**：在此字段中输入你的 `main` 函数代码
2. **输入数据
   (JSON格式)**：可选字段，用于测试或手动传入数据。通常情况下，这个数据会自动从上一步的输出中获取

#### 4. 可用的模块和函数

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
  "input_data": "传入的参数数据"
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

查看 `test_example.py` 文件了解更多使用示例和测试用例。

### 许可证

请参阅 [PRIVACY.md](PRIVACY.md) 了解隐私政策相关信息。
