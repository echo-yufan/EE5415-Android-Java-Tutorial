# 10. 选学：架构、儿童表和趋势图

[上一章](09-troubleshooting.md) · [下一章](11-verification.md)

本章根据已有 BMI 作业涉及的知识点补充阅读。**本仓库主工程是平台 Activity 的教学版，没有集成 MVVM、儿童分类或趋势图。** 这些功能以题目要求为准，先完成基础主链路。

## 10.1 MVP / MVVM / MVI 怎么区分

| 架构 | 流程 | BMI 可以怎样分工 |
|---|---|---|
| MVP | View 事件 → Presenter → Model → Presenter 更新 View | Activity 处理控件；Presenter 校验和调模型；Calculator 是 Model |
| MVVM | View 提交事件 → ViewModel 更新状态 → View 观察渲染 | ViewModel 暴露 LiveData；Activity observe 后刷新报告 |
| MVI | 用户 Intent → Reducer/处理器 → 新 State → 渲染 | 输入、提交、清空均是事件；一个 UiState 表示当前页面 |

这里 MVI 的 Intent 是“用户意图/事件”，不等于 Android 启动页面的 `android.content.Intent`。

本项目把公式独立为 Calculator，但这不自动等于完整 MVP/MVVM。如果题目指定架构，评分可能看职责分离、状态来源和更新路径，不能只把类名改成 ViewModel。

MVVM 的典型观察写法（**需在支持 Lifecycle 的 AndroidX Activity 中并添加对应依赖**）：

```java
// 示意，vm 的类和依赖必须另行实现，不是本仓库可直接粘贴运行的代码。
// vm.getResult().observe(this, result -> resultTV.setText(result));
// calculateButton.setOnClickListener(v -> vm.calculate(heightText, weightText));
```

ViewModel 不持有 Activity/View；配置变化保留状态与进程重建恢复仍是不同问题。涉及 SavedStateHandle 时按所用 AndroidX 版本参考官方 API。

## 10.2 原 BMI 作业的儿童表如何接入

原项目曾按年龄和性别采用不同分类表。本例没有把那些表当作通用标准发布。若考试题附表，按题表录入并注明年龄端点：

```java
// 结构示意：四列阈值，实际数据必须来自题目。
// double[][] boys = { ... };
// double[][] girls = { ... };
// int row = age - firstSupportedAge;
// double[] limits = genderCode == 0 ? boys[row] : girls[row];
// if (bmi < limits[0]) ...
```

重点检查：最小/最大年龄、成人起始年龄、性别选择、每个阈值到底含不含等号、数组行数是否覆盖全部年龄。本教学版 `age >=18` 的校验也要改，不能只新增表却仍拒绝儿童输入。

## 10.3 Canvas 趋势图怎么设计

如果题目要求历史曲线，可创建自定义 View，把第 7 章日期/BMI Entry 列表作为数据源：

1. 自定义类继承 `android.view.View`，实现 `Context` 与 `Context, AttributeSet` 构造（XML 加载需要后者）。
2. 用 `Paint` 在 `onDraw(Canvas canvas)` 画坐标轴、点、线、标签。
3. x 坐标按日期差映射：`left + daysFromStart / 29f * plotWidth`，而不是简单按列表下标均分；没有测量的日期才会留下实际时间间隔。
4. y 坐标：`bottom - (bmi - minY) / (maxY - minY) * plotHeight`；注意屏幕 y 向下增长。
5. `maxY == minY` 时扩大显示范围，避免除 0；0 点显示空态、1 点只画点。
6. setData 时复制数据并 `invalidate()`；画笔和常用对象提前创建，避免 onDraw 频繁分配。
7. 大小取 View 实际宽高和 padding，dp/sp 转换用于线宽、文字和边距。

可以先用题目允许的固定样例数据验证日期间距，但不要将演示数据伪装为用户真实记录。主项目当前历史页仅是文本列表，已经可以演示持久化与每日去重。

## 10.4 如果题目涉及网络

只有明确要求时再加：Manifest `INTERNET` 权限、后台线程请求、超时、异常和空结果处理、返回主线程更新 UI。普通 BMI 公式和本地 SQLite 不需要联网，也不需要网络权限。本教学工程未加入任何 AI 或外部服务调用。
