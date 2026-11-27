# 第二版验证记录

日期：2026-11-27，Asia/Shanghai。对应分支：exam-ready-java-kit。

| 验证 | 实际结果 |
|---|---|
| 五个独立工程各自assembleDebug | 全部成功 |
| 五个独立工程各自lintDebug | 每套0 errors / 2 warnings |
| 五份实际Calculator源码的独立Java检查 | 33项通过 |
| API33模拟器安装与UI流程 | 33项通过 |
| 独立源码ZIP | 已检查可解压、含wrapper、不含SDK本机路径和构建缓存 |

Lint两项均为旧targetSdk提示OldTargetApi与备份规则提示DataExtractionRules。未修改成现代发布配置；这套源码针对已验证的原实验环境。

设备检查包括五套工程的输入数量、示例填表、正确结果、返回、清空、空输入不跳转；另检查通用/BMI报告旋转，以及BMI冷启动记住身高而不记体重。完整记录见 [device-results.json](device-results.json)，构建摘要见 [build-results.txt](build-results.txt)。

## 看实际界面

- [通用输入页](screenshots/00-starter-input.png) / [通用报告](screenshots/00-starter-result.png)
- [BMI输入页](screenshots/01-bmi-input.png) / [BMI报告](screenshots/01-bmi-result.png) / [BMI横屏](screenshots/01-bmi-landscape.png)
- [温度输入页](screenshots/02-temperature-input.png) / [温度报告](screenshots/02-temperature-result.png)
- [成绩报告](screenshots/03-grade-result.png) / [均摊报告](screenshots/04-tip-split-result.png)

## 范围说明

未把教程建议的所有人工验收都算作本次已执行测试。此次未覆盖多品牌实体手机、系统中英文切换、全部菜单操作、新版AGP迁移或任意题目的新增控件。BMI是成人教学例，不包含儿童分类表。五份完整工程可直接使用，题目约束仍需按考试给定内容修改。

## 重复验证

仓库根目录：

```powershell
.\scripts\verify-exam-kit.ps1 -JavaHome 'JDK11目录' -SdkPath 'SDK目录'
python scripts/test-exam-kit.py --java-home 'JDK11目录'
python scripts/smoke-exam-kit.py --adb 'adb.exe完整路径' --serial emulator-5554
python scripts/package-exam-kit.py
python scripts/check-exam-kit.py
```

设备脚本只清除五个新com.example.examkit.*测试App的数据，结束恢复旋转设置。学生正常Open源码不需要运行这些维护脚本。
