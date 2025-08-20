# 插件签名验证问题解决指南

## 问题描述

`PluginDaemonBadRequestError: plugin verification has been enabled, and the plugin you want to install has a bad signature`

## 解决方法

### 方法1：开发环境中禁用验证（推荐）

如果你在开发测试环境中，可以通过以下方式禁用插件验证：

1. **在Dify配置中禁用验证**：
   - 在Dify的环境配置中设置 `PLUGIN_VERIFICATION_ENABLED=false`
   - 或者在docker-compose.yml中添加环境变量

2. **创建.env文件**：
   ```bash
   # 复制示例文件
   cp .env.example .env

   # 编辑.env文件，添加以下配置
   INSTALL_METHOD=remote
   REMOTE_INSTALL_URL=你的Dify实例地址:端口
   REMOTE_INSTALL_KEY=你的调试密钥
   ```

### 方法2：重新打包插件

1. **清理缓存**：
   ```bash
   find . -name "__pycache__" -exec rm -rf {} +
   find . -name "*.pyc" -delete
   ```

2. **重新打包**：
   ```bash
   dify-plugin plugin package .
   ```

### 方法3：检查文件完整性

确保以下文件存在且配置正确：

- ✅ `manifest.yaml` - 插件主配置文件
- ✅ `main.py` - 插件入口文件
- ✅ `requirements.txt` - 依赖配置
- ✅ `provider/dify-python-plugin.yaml` - 工具提供者配置
- ✅ `tools/dify-python-plugin.py` - 工具实现代码
- ✅ `_assets/icon.svg` - 插件图标
- ✅ `PRIVACY.md` - 隐私政策

### 方法4：使用调试模式

1. **启动调试模式**：
   ```bash
   python -m main
   ```

2. **在Dify中获取调试密钥**：
   - 进入插件管理页面
   - 点击右上角的debug按钮
   - 复制生成的调试密钥到.env文件

## 验证修复

成功修复后，你应该能够：

1. 在Dify中看到插件出现在列表中
2. 插件状态显示为"debugging"或"active"
3. 能够正常使用插件功能

## 注意事项

- 在生产环境中不要禁用插件验证
- 确保插件代码的安全性
- 定期更新插件版本和时间戳
