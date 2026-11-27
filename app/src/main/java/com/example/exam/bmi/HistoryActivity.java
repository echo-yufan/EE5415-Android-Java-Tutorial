package com.example.exam.bmi;

import android.app.Activity;
import android.os.Bundle;
import android.widget.TextView;
import java.util.List;

public class HistoryActivity extends Activity {
    @Override protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_history);
        List<BmiDbHelper.Entry> rows;
        try (BmiDbHelper db = new BmiDbHelper(this)) { rows = db.recent30Days(); }
        StringBuilder text = new StringBuilder();
        for (BmiDbHelper.Entry row : rows) text.append(getString(R.string.history_row, row.day, row.bmi));
        ((TextView) findViewById(R.id.historyTV)).setText(
                rows.isEmpty() ? getString(R.string.no_history) : text.toString());
        findViewById(R.id.historyBackBtn).setOnClickListener(v -> finish());
    }
}
