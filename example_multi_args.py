# 多参数功能示例

# 示例1：两个参数的加法函数
def main(arg1, arg2):
    """
    接收两个参数并返回它们的和
    """
    try:
        num1 = float(arg1)
        num2 = float(arg2)
        result = num1 + num2
        return {
            "operation": "addition",
            "arg1": num1,
            "arg2": num2,
            "result": result
        }
    except ValueError:
        return {
            "error": "参数必须是数字",
            "arg1": arg1,
            "arg2": arg2
        }

# 示例2：三个参数的字符串拼接
# def main(arg1, arg2, arg3):
#     """
#     接收三个字符串参数并拼接
#     """
#     result = f"{arg1} {arg2} {arg3}"
#     return {
#         "operation": "string_concatenation",
#         "inputs": [arg1, arg2, arg3],
#         "result": result
#     }

# 示例3：可变参数处理JSON数据
# def main(arg1, arg2=None, arg3=None, arg4=None, arg5=None):
#     """
#     处理JSON数据，支持可选参数
#     """
#     import json
#
#     result = {
#         "processed_args": []
#     }
#
#     for i, arg in enumerate([arg1, arg2, arg3, arg4, arg5], 1):
#         if arg is not None:
#             try:
#                 # 尝试解析JSON
#                 if isinstance(arg, str):
#                     parsed = json.loads(arg)
#                 else:
#                     parsed = arg
#                 result["processed_args"].append({
#                     f"arg{i}": parsed
#                 })
#             except:
#                 result["processed_args"].append({
#                     f"arg{i}": arg
#                 })
#
#     return result
