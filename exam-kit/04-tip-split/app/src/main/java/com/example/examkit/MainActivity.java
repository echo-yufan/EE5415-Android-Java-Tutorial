package com.example.examkit;

import android.app.Activity;
import android.app.AlertDialog;
import android.content.Intent;
import android.content.SharedPreferences;
import android.os.Bundle;
import android.view.ContextMenu;
import android.view.Menu;
import android.view.MenuItem;
import android.view.View;
import android.widget.ArrayAdapter;
import android.widget.EditText;
import android.widget.RadioGroup;
import android.widget.Spinner;

/** 输入页骨架：加载界面 → 绑定控件 → 监听点击 → 校验 → 计算 → 启动结果页。 */
public class MainActivity extends Activity {
    private EditText input1, input2, input3;
    private RadioGroup genderGroup;
    private Spinner choiceSpinner;
    private SharedPreferences preferences;

    // A区：系统创建页面时运行。只初始化，计算放在点击事件里。
    @Override protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main); // 必须在 findViewById 前面。
        input1 = findViewById(R.id.input1);
        input2 = findViewById(R.id.input2);
        input3 = findViewById(R.id.input3);
        genderGroup = findViewById(R.id.genderGroup);
        choiceSpinner = findViewById(R.id.choiceSpinner);

        // 表单由 FormConfig 决定显隐；想增加第4个输入见教程的完整改法。
        findViewById(R.id.field2Group).setVisibility(FormConfig.INPUT_COUNT >= 2 ? View.VISIBLE : View.GONE);
        findViewById(R.id.field3Group).setVisibility(FormConfig.INPUT_COUNT >= 3 ? View.VISIBLE : View.GONE);
        findViewById(R.id.genderSection).setVisibility(FormConfig.ASK_GENDER ? View.VISIBLE : View.GONE);
        findViewById(R.id.choiceSection).setVisibility(FormConfig.SHOW_CHOICE ? View.VISIBLE : View.GONE);
        ArrayAdapter<CharSequence> adapter = ArrayAdapter.createFromResource(this,
                R.array.choice_options, android.R.layout.simple_spinner_item);
        adapter.setDropDownViewResource(android.R.layout.simple_spinner_dropdown_item);
        choiceSpinner.setAdapter(adapter);

        preferences = getSharedPreferences("saved_form", MODE_PRIVATE);
        // 转屏由系统恢复带ID的控件，不能用旧偏好覆盖尚未提交的新输入。
        if (savedInstanceState == null && FormConfig.REMEMBER_INPUTS) restoreInputs();
        findViewById(R.id.calculateButton).setOnClickListener(v -> submit());
        findViewById(R.id.clearButton).setOnClickListener(v -> clearInputs());
        findViewById(R.id.exampleButton).setOnClickListener(v -> fillExample());
        registerForContextMenu(findViewById(R.id.formTitle));
    }

    // B区：主流程。按钮、控件ID、Intent协议已经接好，常规换题优先改 Config/Calculator/strings。
    private void submit() {
        double a, b = 0, c = 0;
        try {
            a = readNumber(input1, FormConfig.MIN_1, FormConfig.MAX_1, FormConfig.INTEGER_1);
            if (FormConfig.INPUT_COUNT >= 2)
                b = readNumber(input2, FormConfig.MIN_2, FormConfig.MAX_2, FormConfig.INTEGER_2);
            if (FormConfig.INPUT_COUNT >= 3)
                c = readNumber(input3, FormConfig.MIN_3, FormConfig.MAX_3, FormConfig.INTEGER_3);
        } catch (InvalidInput error) {
            return; // 输入框已经显示错误；立即终止，不保存、不跳转。
        }
        int gender = -1;
        if (FormConfig.ASK_GENDER) {
            int selected = genderGroup.getCheckedRadioButtonId();
            if (selected == -1) { showMessage(getString(R.string.choose_gender)); return; }
            gender = selected == R.id.maleRadio ? 0 : 1;
        }
        int choice = FormConfig.SHOW_CHOICE ? choiceSpinner.getSelectedItemPosition() : 0;
        double result;
        try {
            result = Calculator.calculate(a, b, c, gender, choice);
            if (Double.isNaN(result) || Double.isInfinite(result))
                throw new IllegalArgumentException("non-finite result");
        } catch (IllegalArgumentException error) {
            showMessage(getString(R.string.calculation_error)); return;
        }
        // C区：要保存历史数据库，应放在有效提交之后，不能放到结果页的 onCreate。
        if (FormConfig.REMEMBER_INPUTS) rememberInputs();

        Intent intent = new Intent(this, ResultActivity.class);
        // 传入原值，由结果页生成展示；旋转结果页时仍可重建。
        intent.putExtra(ResultActivity.EXTRA_A, a);
        intent.putExtra(ResultActivity.EXTRA_B, b);
        intent.putExtra(ResultActivity.EXTRA_C, c);
        intent.putExtra(ResultActivity.EXTRA_GENDER, gender);
        intent.putExtra(ResultActivity.EXTRA_CHOICE, choice);
        startActivity(intent);
    }

    // D区：通用输入校验。空值 → 转数字 → 有限值 → 范围 → 整数。
    private double readNumber(EditText input, double min, double max, boolean integer) throws InvalidInput {
        input.setError(null);
        String text = input.getText().toString().trim();
        if (text.isEmpty()) throw invalidInput(input, getString(R.string.required));
        double value;
        try { value = Double.parseDouble(text); }
        catch (NumberFormatException error) {
            throw invalidInput(input, getString(R.string.invalid_number));
        }
        if (Double.isNaN(value) || Double.isInfinite(value)) throw invalidInput(input, getString(R.string.invalid_number));
        if (value < min || value > max) throw invalidInput(input, getString(R.string.range_error, min, max));
        if (integer && value != Math.rint(value)) throw invalidInput(input, getString(R.string.integer_required));
        return value;
    }

    private InvalidInput invalidInput(EditText field, String message) {
        field.setError(message);
        field.requestFocus();
        return new InvalidInput();
    }
    private static class InvalidInput extends Exception { }

    // E区：清空、示例、记住输入。清空还删除本模板的偏好，不留下旧值。
    private void clearInputs() {
        input1.setText(""); input2.setText(""); input3.setText("");
        input1.setError(null); input2.setError(null); input3.setError(null);
        genderGroup.clearCheck(); choiceSpinner.setSelection(0);
        preferences.edit().clear().apply();
        input1.requestFocus();
    }

    private void fillExample() {
        input1.setText(FormConfig.EXAMPLE_1);
        input2.setText(FormConfig.EXAMPLE_2);
        input3.setText(FormConfig.EXAMPLE_3);
        input1.setError(null); input2.setError(null); input3.setError(null);
        genderGroup.check(R.id.maleRadio);
        choiceSpinner.setSelection(0);
    }

    private void rememberInputs() {
        int checked = genderGroup.getCheckedRadioButtonId();
        preferences.edit().putString("input1", input1.getText().toString())
                .putString("input2", FormConfig.REMEMBER_SECOND_INPUT ? input2.getText().toString() : "")
                .putString("input3", input3.getText().toString())
                .putInt("gender", checked == -1 ? -1 : checked == R.id.maleRadio ? 0 : 1)
                .putInt("choice", choiceSpinner.getSelectedItemPosition()).apply();
    }

    private void restoreInputs() {
        input1.setText(preferences.getString("input1", ""));
        if (FormConfig.REMEMBER_SECOND_INPUT) input2.setText(preferences.getString("input2", ""));
        input3.setText(preferences.getString("input3", ""));
        int gender = preferences.getInt("gender", -1);
        if (gender == 0) genderGroup.check(R.id.maleRadio);
        if (gender == 1) genderGroup.check(R.id.femaleRadio);
        int choice = preferences.getInt("choice", 0);
        if (choice >= 0 && choice < choiceSpinner.getCount()) choiceSpinner.setSelection(choice);
    }

    // F区：右上角菜单与长按标题菜单。使用带 ActionBar 的平台主题。
    @Override public boolean onCreateOptionsMenu(Menu menu) {
        getMenuInflater().inflate(R.menu.main_menu, menu); return true;
    }
    @Override public boolean onOptionsItemSelected(MenuItem item) {
        if (item.getItemId() == R.id.menuExample) { fillExample(); return true; }
        if (item.getItemId() == R.id.menuClear) { clearInputs(); return true; }
        if (item.getItemId() == R.id.menuAbout) { showMessage(getString(R.string.about_text)); return true; }
        return super.onOptionsItemSelected(item);
    }
    @Override public void onCreateContextMenu(ContextMenu menu, View v, ContextMenu.ContextMenuInfo info) {
        super.onCreateContextMenu(menu, v, info);
        getMenuInflater().inflate(R.menu.context_menu, menu);
    }
    @Override public boolean onContextItemSelected(MenuItem item) {
        if (item.getItemId() == R.id.menuExample) { fillExample(); return true; }
        return super.onContextItemSelected(item);
    }
    private void showMessage(String message) {
        new AlertDialog.Builder(this).setMessage(message)
                .setPositiveButton(android.R.string.ok, null).show();
    }
}
