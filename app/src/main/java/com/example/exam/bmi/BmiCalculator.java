package com.example.exam.bmi;

/** Pure Java: keep the formula separate from Android widgets. */
public final class BmiCalculator {
    private BmiCalculator() { }

    public static double calculate(double heightCm, double weightKg) {
        if (Double.isNaN(heightCm) || Double.isInfinite(heightCm) || heightCm <= 0
                || Double.isNaN(weightKg) || Double.isInfinite(weightKg) || weightKg <= 0) {
            throw new IllegalArgumentException("Height and weight must be finite and positive");
        }
        double heightM = heightCm / 100.0;
        double result = weightKg / (heightM * heightM);
        if (Double.isNaN(result) || Double.isInfinite(result) || result <= 0) {
            throw new IllegalArgumentException("Result is outside the supported numeric range");
        }
        return result;
    }

    // Teaching thresholds only. Replace these with the table supplied in the exam.
    public static int category(double bmi) {
        if (Double.isNaN(bmi) || Double.isInfinite(bmi) || bmi <= 0) {
            throw new IllegalArgumentException("Invalid BMI");
        }
        if (bmi < 18.5) return 0;
        if (bmi < 25.0) return 1;
        if (bmi < 30.0) return 2;
        return 3;
    }
}
