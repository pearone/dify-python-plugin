import json
import sys
import traceback
from collections.abc import Generator
from typing import Any
from io import StringIO
import builtins

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

class DifyPythonPluginTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage]:
        """
        执行用户自定义的Python代码
        接收多个参数，执行用户定义的main函数
        """
        custom_code = tool_parameters.get("custom_code", "")

        # 验证必要参数
        if not custom_code.strip():
            yield self.create_text_message("错误：请提供自定义Python代码")
            return

        try:
            # 收集所有的参数
            args = []
            arg_names = []

            # 检查3个参数（arg1到arg3）
            for i in range(1, 4):
                arg_name = f"arg{i}"
                if arg_name in tool_parameters and tool_parameters[arg_name] is not None:
                    arg_value = tool_parameters[arg_name]

                    # 尝试解析为JSON，如果失败则作为字符串处理
                    if isinstance(arg_value, str) and arg_value.strip():
                        try:
                            # 尝试解析JSON
                            parsed_value = json.loads(arg_value)
                            args.append(parsed_value)
                        except json.JSONDecodeError:
                            # 如果不是有效JSON，作为字符串处理
                            args.append(arg_value)
                        arg_names.append(arg_name)
                    elif arg_value:
                        args.append(arg_value)
                        arg_names.append(arg_name)

            # 执行用户代码
            result = self._execute_user_code(custom_code, args)

            # 返回执行结果
            yield self.create_json_message({
                "success": True,
                "result": result,
                "input_args": {name: arg for name, arg in zip(arg_names, args)},
                "args_count": len(args)
            })

        except Exception as e:
            error_msg = f"执行错误: {str(e)}"
            yield self.create_json_message({
                "success": False,
                "error": error_msg,
                "traceback": traceback.format_exc()
            })

    def _execute_user_code(self, code: str, args: list) -> Any:
        """
        安全执行用户代码
        """
        # 创建受限的执行环境
        safe_globals = self._create_safe_globals()

        # 捕获标准输出
        old_stdout = sys.stdout
        old_stderr = sys.stderr
        stdout_capture = StringIO()
        stderr_capture = StringIO()

        try:
            sys.stdout = stdout_capture
            sys.stderr = stderr_capture

            # 执行用户代码
            exec(code, safe_globals)

            # 检查是否定义了main函数
            if 'main' not in safe_globals:
                raise ValueError("代码中必须定义一个名为'main'的函数")

            main_func = safe_globals['main']
            if not callable(main_func):
                raise ValueError("'main'必须是一个可调用的函数")

            # 执行main函数，支持多个参数
            if args:
                # 使用*args解包参数列表
                result = main_func(*args)
            else:
                # 如果没有参数，尝试无参数调用
                try:
                    result = main_func()
                except TypeError as e:
                    if "required positional argument" in str(e):
                        raise ValueError("main函数需要参数，但没有提供任何参数")
                    else:
                        raise

            # 获取输出
            stdout_output = stdout_capture.getvalue()
            stderr_output = stderr_capture.getvalue()

            # 如果有输出，将其包含在结果中
            final_result = {
                "data": result
            }

            if stdout_output:
                final_result["stdout"] = stdout_output
            if stderr_output:
                final_result["stderr"] = stderr_output

            return final_result

        finally:
            sys.stdout = old_stdout
            sys.stderr = old_stderr

    def _create_safe_globals(self) -> dict:
        """
        创建安全的全局执行环境
        """
        # 允许的内置函数
        safe_builtins = {
            'abs', 'all', 'any', 'bool', 'dict', 'enumerate', 'filter',
            'float', 'int', 'len', 'list', 'map', 'max', 'min', 'range',
            'round', 'set', 'sorted', 'str', 'sum', 'tuple', 'type', 'zip',
            'isinstance', 'hasattr', 'getattr', 'setattr', 'print', 'repr'
        }

        # 创建受限的builtins字典
        restricted_builtins = {}
        for name in safe_builtins:
            if hasattr(builtins, name):
                restricted_builtins[name] = getattr(builtins, name)

        # 允许的模块
        safe_modules = {
            'json': json,
            'math': None,  # 延迟导入
            're': None,    # 延迟导入
            'datetime': None, # 延迟导入
        }

        # 延迟导入模块（避免在类级别导入）
        try:
            import math
            safe_modules['math'] = math
        except ImportError:
            pass

        try:
            import re
            safe_modules['re'] = re
        except ImportError:
            pass

        try:
            import datetime
            safe_modules['datetime'] = datetime
        except ImportError:
            pass

        return {
            '__builtins__': restricted_builtins,
            **safe_modules
        }
