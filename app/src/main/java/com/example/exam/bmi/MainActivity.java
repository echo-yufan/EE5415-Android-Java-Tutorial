package com.example.exam.bmi;

import android.app.Activity;
import android.app.AlertDialog;
import android.content.Intent;
import android.content.SharedPreferences;
import android.os.Bundle;
import android.view.ContextMenu;
import android.view.Menu;
import android.view.MenuItem;
import android.view.View;
import android.widget.EditText;
import android.widget.RadioGroup;

public class MainActivity extends Activity {
    public static final String EXTRA_HEIGHT = "height_cm";
    public static final String EXTRA_WEIGHT = "weight_kg";
    public static final String EXTRA_AGE = "age";
    public static final String EXTRA_GENDER = "gender_code";
    private EditText heightET, weightET, ageET;
    private RadioGroup genderGroup;
    private SharedPreferences preferences;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);
        heightET = findViewById(R.id.heightET);
        weightET = findViewById(R.id.weightET);
        ageET = findViewById(R.id.ageET);
        genderGroup = findViewById(R.id.genderGroup);
        preferences = getSharedPreferences("profile", MODE_PRIVATE);
        // Restore preferences only on a fresh launch. Rotation restores view state itself.
        if (savedInstanceState == null) {
            heightET.setText(preferences.getString("height", ""));
            ageET.setText(preferences.getString("age", ""));
            int gender = preferences.getInt("gender", -1);
            if (gender == 0) genderGroup.check(R.id.maleRB);
            if (gender == 1) genderGroup.check(R.id.femaleRB);
        }
        findViewById(R.id.reportBtn).setOnClickListener(v -> openReport());
        findViewById(R.id.clearBtn).setOnClickListener(v -> clearForm());
        findViewById(R.id.historyBtn).setOnClickListener(v ->
                startActivity(new Intent(this, HistoryActivity.class)));
        registerForContextMenu(heightET); // Long press the height field.
    }

    private void openReport() {
        String heightText = heightET.getText().toString().trim();
        String weightText = weightET.getText().toString().trim();
        String ageText = ageET.getText().toString().trim();
        if (heightText.isEmpty()) { fail(heightET, R.string.required); return; }
        if (weightText.isEmpty()) { fail(weightET, R.string.required); return; }
        if (ageText.isEmpty()) { fail(ageET, R.string.required); return; }
        double height, weight;
        int age;
        try { height = Double.parseDouble(heightText); }
        catch (NumberFormatException e) { fail(heightET, R.string.invalid_number); return; }
        try { weight = Double.parseDouble(weightText); }
        catch (NumberFormatException e) { fail(weightET, R.string.invalid_number); return; }
        try { age = Integer.parseInt(ageText); }
        catch (NumberFormatException e) { fail(ageET, R.string.invalid_number); return; }
        // These ranges belong to this adult teaching demo, not to every BMI assignment.
        if (Double.isNaN(height) || Double.isInfinite(height) || height < 50 || height > 250) {
            fail(heightET, R.string.height_range); return;
        }
        if (Double.isNaN(weight) || Double.isInfinite(weight) || weight < 2 || weight > 500) {
            fail(weightET, R.string.weight_range); return;
        }
        if (age < 18 || age > 120) { fail(ageET, R.string.age_range); return; }
        int checked = genderGroup.getCheckedRadioButtonId();
        if (checked == -1) {
            new AlertDialog.Builder(this).setMessage(R.string.choose_gender)
                    .setPositiveButton(android.R.string.ok, null).show();
            return;
        }
        int gender = checked == R.id.maleRB ? 0 : 1;
        preferences.edit().putString("height", heightText).putString("age", ageText)
                .putInt("gender", gender).apply(); // Weight is deliberately not remembered.
        double bmi = BmiCalculator.calculate(height, weight);
        // Save at the submission boundary, not on result-page recreation/rotation.
        try (BmiDbHelper db = new BmiDbHelper(this)) {
            db.saveToday(bmi);
        }
        Intent intent = new Intent(this, ReportActivity.class);
        Bundle data = new Bundle();
        data.putDouble(EXTRA_HEIGHT, height);
        data.putDouble(EXTRA_WEIGHT, weight);
        data.putInt(EXTRA_AGE, age);
        data.putInt(EXTRA_GENDER, gender);
        intent.putExtras(data);
        startActivity(intent);
    }

    private void fail(EditText field, int message) {
        field.setError(getString(message));
        field.requestFocus();
    }

    private void clearForm() {
        heightET.setText(""); weightET.setText(""); ageET.setText("");
        heightET.setError(null); weightET.setError(null); ageET.setError(null);
        genderGroup.clearCheck();
        heightET.requestFocus();
        // Clears current inputs only. Saved profile and history have separate lifetimes.
    }

    @Override public boolean onCreateOptionsMenu(Menu menu) {
        getMenuInflater().inflate(R.menu.main_menu, menu);
        return true;
    }

    @Override public boolean onOptionsItemSelected(MenuItem item) {
        // Use if rather than switch: resource IDs can be non-final in newer AGP versions.
        if (item.getItemId() == R.id.menu_clear) { clearForm(); return true; }
        if (item.getItemId() == R.id.menu_about) {
            new AlertDialog.Builder(this).setTitle(R.string.about)
                    .setMessage(R.string.about_text)
                    .setPositiveButton(android.R.string.ok, null).show();
            return true;
        }
        return super.onOptionsItemSelected(item);
    }

    @Override public void onCreateContextMenu(ContextMenu menu, View v,
            ContextMenu.ContextMenuInfo menuInfo) {
        super.onCreateContextMenu(menu, v, menuInfo);
        getMenuInflater().inflate(R.menu.input_context, menu);
    }

    // Fixed ASCII numeric samples are input data for Double.parseDouble, not prose.
    @android.annotation.SuppressLint("SetTextI18n")
    @Override public boolean onContextItemSelected(MenuItem item) {
        if (item.getItemId() == R.id.menu_example) {
            heightET.setText("175"); weightET.setText("70"); ageET.setText("20");
            genderGroup.check(R.id.maleRB);
            return true;
        }
        return super.onContextItemSelected(item);
    }
}
