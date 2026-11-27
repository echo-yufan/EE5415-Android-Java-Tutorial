package com.example.examkit;

import android.app.Activity;
import android.os.Bundle;
import android.view.View;
import android.widget.ImageView;
import android.widget.TextView;
import android.widget.Toast;

/** 结果页骨架：接收 → 计算/分类 → 显示。返回用 finish()，不新建输入页。 */
public class ResultActivity extends Activity {
    public static final String EXTRA_A = "input_a";
    public static final String EXTRA_B = "input_b";
    public static final String EXTRA_C = "input_c";
    public static final String EXTRA_GENDER = "gender";
    public static final String EXTRA_CHOICE = "choice";

    @Override protected void onCreate(Bundle state) {
        super.onCreate(state);
        setContentView(R.layout.activity_result);
        if (!getIntent().hasExtra(EXTRA_A) || !getIntent().hasExtra(EXTRA_B)
                || !getIntent().hasExtra(EXTRA_C) || !getIntent().hasExtra(EXTRA_GENDER)
                || !getIntent().hasExtra(EXTRA_CHOICE)) { invalid(); return; }
        double a = getIntent().getDoubleExtra(EXTRA_A, Double.NaN);
        double b = getIntent().getDoubleExtra(EXTRA_B, Double.NaN);
        double c = getIntent().getDoubleExtra(EXTRA_C, Double.NaN);
        int gender = getIntent().getIntExtra(EXTRA_GENDER, -1);
        int choice = getIntent().getIntExtra(EXTRA_CHOICE, -1);
        double result;
        int category;
        try {
            result = Calculator.calculate(a, b, c, gender, choice);
            if (Double.isNaN(result) || Double.isInfinite(result)) { invalid(); return; }
            category = Calculator.category(result);
        } catch (IllegalArgumentException error) { invalid(); return; }

        // 【改5：输出】格式由 strings.xml 的 result_format 决定，小数位也在那里改。
        ((TextView) findViewById(R.id.resultValue)).setText(getString(R.string.result_format, result));
        TextView categoryView = findViewById(R.id.resultCategory);
        ImageView image = findViewById(R.id.resultImage);
        String[] labels = getResources().getStringArray(R.array.category_labels);
        if (category >= 0 && category < labels.length) {
            categoryView.setText(labels[category]);
            image.setImageResource(category == 1 ? R.drawable.ic_ok : R.drawable.ic_notice);
            image.setContentDescription(labels[category]);
        } else {
            categoryView.setVisibility(View.GONE);
            image.setVisibility(View.GONE);
        }

        StringBuilder details = new StringBuilder();
        details.append(getString(R.string.detail_line, getString(R.string.input1_label), a));
        if (FormConfig.INPUT_COUNT >= 2)
            details.append(getString(R.string.detail_line, getString(R.string.input2_label), b));
        if (FormConfig.INPUT_COUNT >= 3)
            details.append(getString(R.string.detail_line, getString(R.string.input3_label), c));
        if (FormConfig.ASK_GENDER)
            details.append(getString(R.string.gender_label)).append(": ")
                    .append(getString(gender == 0 ? R.string.male : R.string.female)).append('\n');
        if (FormConfig.SHOW_CHOICE) {
            String[] options = getResources().getStringArray(R.array.choice_options);
            if (choice < 0 || choice >= options.length) { invalid(); return; }
            details.append(options[choice]);
        }
        ((TextView) findViewById(R.id.resultDetails)).setText(details.toString());
        findViewById(R.id.backButton).setOnClickListener(v -> finish());
    }
    private void invalid() {
        Toast.makeText(this, R.string.invalid_result, Toast.LENGTH_SHORT).show(); finish();
    }
}
