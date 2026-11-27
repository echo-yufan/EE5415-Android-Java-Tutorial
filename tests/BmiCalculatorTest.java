import com.example.exam.bmi.BmiCalculator;

/** Run with scripts/test-model.ps1; no JUnit or network required. */
public class BmiCalculatorTest {
    private static int checks;
    public static void main(String[] args) {
        near(22.857142857142858, BmiCalculator.calculate(175, 70));
        near(25, BmiCalculator.calculate(200, 100));
        double[] values = {18.499999, 18.5, 24.999999, 25, 29.999999, 30};
        int[] expected = {0, 1, 1, 2, 2, 3};
        for (int i = 0; i < values.length; i++) {
            if (BmiCalculator.category(values[i]) != expected[i]) throw new AssertionError("Boundary " + values[i]);
            checks++;
        }
        double[] invalid = {0, -1, Double.NaN, Double.POSITIVE_INFINITY, Double.NEGATIVE_INFINITY};
        for (double value : invalid) {
            rejects(() -> BmiCalculator.calculate(value, 70));
            rejects(() -> BmiCalculator.calculate(175, value));
            rejects(() -> BmiCalculator.category(value));
        }
        rejects(() -> BmiCalculator.calculate(Double.MIN_VALUE, 70));
        rejects(() -> BmiCalculator.calculate(Double.MAX_VALUE, 70));
        System.out.println("PASS: " + checks + " model checks");
    }
    private static void near(double expected, double actual) {
        if (Math.abs(expected - actual) > 0.0000001) throw new AssertionError("Wrong calculation: " + actual);
        checks++;
    }
    private static void rejects(Runnable action) {
        try { action.run(); } catch (IllegalArgumentException expected) { checks++; return; }
        throw new AssertionError("Expected rejection");
    }
}
