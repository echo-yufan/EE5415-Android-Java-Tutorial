package com.example.exam.bmi;

import android.app.Activity;
import android.content.Intent;
import android.os.Bundle;
import android.widget.ImageView;
import android.widget.TextView;
import android.widget.Toast;

public class ReportActivity extends Activity {
    @Override protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_report);
        Bundle data = getIntent().getExtras();
        if (data == null || !data.containsKey(MainActivity.EXTRA_HEIGHT)
                || !data.containsKey(MainActivity.EXTRA_WEIGHT)
                || !data.containsKey(MainActivity.EXTRA_AGE)
                || !data.containsKey(MainActivity.EXTRA_GENDER)) {
            invalid(); return;
        }
        double height = data.getDouble(MainActivity.EXTRA_HEIGHT);
        double weight = data.getDouble(MainActivity.EXTRA_WEIGHT);
        int age = data.getInt(MainActivity.EXTRA_AGE);
        int gender = data.getInt(MainActivity.EXTRA_GENDER, -1);
        if (age < 18 || age > 120 || (gender != 0 && gender != 1)) { invalid(); return; }
        double bmi;
        try { bmi = BmiCalculator.calculate(height, weight); }
        catch (IllegalArgumentException e) { invalid(); return; }
        int category = BmiCalculator.category(bmi);
        String[] labels = getResources().getStringArray(R.array.categories);
        ((TextView) findViewById(R.id.resultTV)).setText(getString(R.string.bmi_value, bmi));
        ((TextView) findViewById(R.id.categoryTV)).setText(labels[category]);
        ((TextView) findViewById(R.id.detailsTV)).setText(getString(R.string.details,
                height, weight, age, getString(gender == 0 ? R.string.male : R.string.female)));
        ImageView image = findViewById(R.id.statusIV);
        image.setImageResource(category == 1 ? R.drawable.ic_ok : R.drawable.ic_notice);
        image.setContentDescription(labels[category]);
        findViewById(R.id.backBtn).setOnClickListener(v -> finish());
        findViewById(R.id.reportHistoryBtn).setOnClickListener(v ->
                startActivity(new Intent(this, HistoryActivity.class)));
    }

    private void invalid() {
        Toast.makeText(this, R.string.invalid_data, Toast.LENGTH_SHORT).show();
        finish();
    }
}
