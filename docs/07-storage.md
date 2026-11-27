# 7. SharedPreferences、SQLite 与历史记录

[上一章](06-resources-state.md) · [下一章](08-adapt-exercises.md)

本章是额外评分点。题目没要求存储时，可先完成双页面主链路。源码已集成保存身高/年龄/性别和每天一条 BMI 历史，便于完整练习。

## 7.1 什么时候用哪种存储

| 需求 | 课堂直接实现 |
|---|---|
| 记住身高、主题等少量键值 | SharedPreferences |
| 多天记录、按日期查询、去重 | SQLiteOpenHelper |
| 转屏后保留尚未提交输入 | 视图状态 / savedInstanceState |

官方现代项目更推荐 DataStore 和 Room；本教程采用原生 Java API 讲清考试常见原理，不需要额外库。参考 [SharedPreferences 官方说明](https://developer.android.com/training/data-storage/shared-preferences) 和 [SQLite 官方说明](https://developer.android.com/training/data-storage/sqlite)。

## 7.2 保存与恢复资料

```java
SharedPreferences prefs = getSharedPreferences("profile", MODE_PRIVATE);
prefs.edit()
    .putString("height", "175")
    .putString("age", "20")
    .putInt("gender", 0)
    .apply();
String remembered = prefs.getString("height", "");
```

同名文件、同名 key、同种类型才能读回。第二个参数是缺失时默认值。`apply()` 立即更新内存并异步写磁盘；`commit()` 同步写入并返回是否成功，通常不要在主线程等待大量写入。

本例有效提交后才保存；冷启动恢复身高、年龄、性别，**不恢复体重**。清空按钮只清当前表单，下一次冷启动仍能恢复已保存资料。若题目要求“忘记全部资料”，用 `prefs.edit().clear().apply()`，并同时清 UI；它不会删除 SQLite 历史。

不要在 onDestroy 才保存重要资料，因为进程终止不保证调用它。旋转和冷启动恢复顺序见上一章。

## 7.3 SQLite 建表

完整 [BmiDbHelper.java](../app/src/main/java/com/example/exam/bmi/BmiDbHelper.java)。继承 SQLiteOpenHelper，构造传数据库名和版本，`onCreate` 第一次创建数据库时建表：

```sql
CREATE TABLE daily_bmi (
    day TEXT PRIMARY KEY,
    bmi REAL NOT NULL
)
```

`day` 使用 `yyyy-MM-dd`，零填充后文本排序与日期顺序一致。day 是主键，所以每天只能一条；同日重复计算用 `CONFLICT_REPLACE` 保留最新值。

如果题目要求每次计算都留记录，应改为自增 `_id` 主键 + 时间戳，不能继续把 day 当唯一键。

## 7.4 用 ContentValues 插入

```java
ContentValues values = new ContentValues();
values.put("day", day);
values.put("bmi", bmi);
long rowId = db.insertWithOnConflict("daily_bmi", null, values,
        SQLiteDatabase.CONFLICT_REPLACE);
// rowId == -1 表示写入失败；需要显示保存状态的题目应处理它。
```

本例在 MainActivity 有效提交时保存，不在报告页 onCreate 保存。报告旋转时只重算展示，不产生额外业务写入。SharedPreferences 与 SQLite 是两次独立写入，本教学版没有把它们作为一个原子事务。

## 7.5 最近 30 个自然日，不是最近 30 条

```java
Calendar start = Calendar.getInstance();
start.add(Calendar.DAY_OF_YEAR, -29);
// 筛选 day >= first AND day <= today，按 day ASC。
```

“今天 + 前 29 天”合计 30 个日期。若直接减 30 再包含今天，就会多一天。查询还限制 `<= today`，避免设备日期变化后显示未来记录。历史中没有记录的日期不会自动补成 0。

```java
try (Cursor cursor = db.query("daily_bmi", new String[]{"day", "bmi"},
        "day >= ? AND day <= ?", new String[]{first, today},
        null, null, "day ASC")) {
    while (cursor.moveToNext()) {
        String day = cursor.getString(0);
        double bmi = cursor.getDouble(1);
        // 转成 Entry，交给界面显示。
    }
}
```

使用 `?` 和参数数组，避免把输入拼进 SQL；try-with-resources 自动关闭 Cursor。本例查询结束后关闭 helper，HistoryActivity 接收内存里的列表再显示。

## 7.6 显示历史

本例使用 ScrollView + TextView，最多 30 行，便于理解与无依赖构建；空列表显示“暂无记录”。规模大或题目指定列表组件时，可用 ListView / RecyclerView，后者需要对应依赖和 Adapter。

数据库当前版本为 1；若改表结构，必须增加版本并写 `onUpgrade` 迁移。不要照抄“DROP TABLE 然后重建”到需要保留历史的题目；卸载 App 或清除数据也会丢记录。

本教学版只处理最多 30 天的小数据，数据库打开/查询简写在 UI 线程。生产环境或题目明确要求异步时，使用 Executor 执行数据库操作，再 `runOnUiThread` 更新控件；不要把耗时查询或网络请求直接放入点击回调。

练习验收：同一天计算两次，历史只一行且是第二次结果；关掉后重新打开，资料恢复但体重为空；旋转报告，历史不增加；空历史页不崩溃。
