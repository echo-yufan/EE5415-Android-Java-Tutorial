package com.example.examkit;

/** 【改3：公式】【改4：分类】这里是纯 Java，不操作控件，也不启动页面。 */
public final class Calculator {
    private Calculator() { }

    // a/b/c 对应第1/2/3个输入；隐藏的输入值为0。
    // gender: -1=未启用，0=男，1=女；choice 是下拉项从0开始的下标。
    // 当前题例：BMI 完整实例。在这里修改公式。
    public static double calculate(double a, double b, double c, int gender, int choice) {
        if (a <= 0 || b <= 0) throw new IllegalArgumentException("positive inputs required");
        double heightM = a / 100.0;
        return b / (heightM * heightM);
    }

    // 返回分类下标，用于 strings.xml 中的 category_labels 和图片。
    // -1=不显示分类；0=第一类；1=第二类，以此类推。
    public static int category(double result) {
        if (result < 18.5) return 0;
        if (result < 25) return 1;
        if (result < 30) return 2;
        return 3;
    }
}
