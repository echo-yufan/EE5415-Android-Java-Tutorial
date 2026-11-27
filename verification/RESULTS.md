# 验证记录

日期：2026-11-27（Asia/Shanghai）。

## 环境

- Windows，Android Studio 安装路径中的 OpenJDK 11.0.13。
- AGP 7.3.1、Gradle wrapper 7.4、compileSdk/targetSdk 32、minSdk 23。
- Android Emulator：Pixel_6_API_33，Android API 33。

## 结果

- `scripts/test-model.ps1`：25 项通过，覆盖公式、阈值边界、非正数、NaN、Infinity 和极端浮点值。
- `gradlew.bat assembleDebug lintDebug`：构建成功；lint 为 0 errors / 2 warnings（OldTargetApi、DataExtractionRules，旧实验 targetSdk 与备份规则提示）。构建摘要及 APK SHA-256 见同目录 `build-summary.txt`。
- Android 设备 smoke：10 项通过，涵盖空历史、空输入不跳转、正常计算、报告旋转、返回、同日去重、资料重启恢复及不记住体重。
- `scripts/check-docs.py`：检查相对链接、XML 格式、中英文资源 key 一致性；最终输出见 `build-summary.txt`。
- 已查看模拟器报告页截图，22.86、分类和详情显示正常。

## 限制

没有把建议验收表中的全部人工操作都当作已执行测试。系统中文切换、菜单长按、多种实体手机、独立温度练习和现代构建版本迁移未作为本次自动化覆盖范围。主项目不包含儿童分类、MVVM 或 Canvas 趋势图，第 10 章只提供学习说明。

仓库截图来自测试模拟器。`scripts/smoke-device.py` 会清除**本教学 App**的测试数据，并在结束时恢复模拟器旋转设置；使用前阅读脚本说明。
