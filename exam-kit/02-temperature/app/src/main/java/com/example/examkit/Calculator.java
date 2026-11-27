package com.example.examkit;

/** 【改3：公式】【改4：分类】这里是纯 Java，不操作控件，也不启动页面。 */
public final class Calculator {
    private Calculator() { }

    // a/b/c 对应第1/2/3个输入；隐藏的输入值为0。
    // gender: -1=未启用，0=男，1=女；choice 是下拉项从0开始的下标。
    // 当前题例：双向温度转换。在这里修改公式。
    public static double calculate(double a, double b, double c, int gender, int choice) {
        if (choice == 0) {
            if (a < -273.15) throw new IllegalArgumentException("below absolute zero");
            return a * 9.0 / 5.0 + 32;
        }
        if (choice == 1) {
            if (a < -459.67) throw new IllegalArgumentException("below absolute zero");
            return (a - 32) * 5.0 / 9.0;
        }
        throw new IllegalArgumentException("unknown direction");
    }

    // 返回分类下标，用于 strings.xml 中的 category_labels 和图片。
    // -1=不显示分类；0=第一类；1=第二类，以此类推。
    public static int category(double result) {
        return -1;
    }
}
