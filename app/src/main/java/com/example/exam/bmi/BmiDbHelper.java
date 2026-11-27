package com.example.exam.bmi;

import android.content.ContentValues;
import android.content.Context;
import android.database.Cursor;
import android.database.sqlite.SQLiteDatabase;
import android.database.sqlite.SQLiteOpenHelper;
import java.text.SimpleDateFormat;
import java.util.ArrayList;
import java.util.Calendar;
import java.util.List;
import java.util.Locale;

/** Small classroom dataset; see the storage chapter for background-thread guidance. */
public class BmiDbHelper extends SQLiteOpenHelper {
    public static class Entry {
        public final String day;
        public final double bmi;
        Entry(String day, double bmi) { this.day = day; this.bmi = bmi; }
    }

    public BmiDbHelper(Context context) { super(context, "bmi.db", null, 1); }

    @Override public void onCreate(SQLiteDatabase db) {
        db.execSQL("CREATE TABLE daily_bmi (day TEXT PRIMARY KEY, bmi REAL NOT NULL)");
    }

    @Override public void onUpgrade(SQLiteDatabase db, int oldVersion, int newVersion) {
        // Version 1 only. Add explicit migrations here before increasing the version.
        throw new IllegalStateException("No migration defined for this teaching database");
    }

    public void saveToday(double bmi) {
        String day = new SimpleDateFormat("yyyy-MM-dd", Locale.US).format(Calendar.getInstance().getTime());
        ContentValues values = new ContentValues();
        values.put("day", day);
        values.put("bmi", bmi);
        getWritableDatabase().insertWithOnConflict("daily_bmi", null, values,
                SQLiteDatabase.CONFLICT_REPLACE);
    }

    public List<Entry> recent30Days() {
        Calendar start = Calendar.getInstance();
        start.add(Calendar.DAY_OF_YEAR, -29); // Inclusive: today + 29 previous dates.
        String first = new SimpleDateFormat("yyyy-MM-dd", Locale.US).format(start.getTime());
        String today = new SimpleDateFormat("yyyy-MM-dd", Locale.US).format(Calendar.getInstance().getTime());
        List<Entry> rows = new ArrayList<>();
        try (Cursor c = getReadableDatabase().query("daily_bmi", new String[]{"day", "bmi"},
                "day >= ? AND day <= ?", new String[]{first, today}, null, null, "day ASC")) {
            while (c.moveToNext()) rows.add(new Entry(c.getString(0), c.getDouble(1)));
        }
        return rows;
    }
}
