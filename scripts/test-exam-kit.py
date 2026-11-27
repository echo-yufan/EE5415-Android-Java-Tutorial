"""Compile/run the actual Calculator.java from each independent kit (JDK required)."""
from pathlib import Path
import argparse
import subprocess

parser = argparse.ArgumentParser()
parser.add_argument('--java-home', required=True)
args = parser.parse_args()
root = Path(__file__).resolve().parents[1]
java_home = Path(args.java_home)
test_sources = {
    '00-starter': '''near(20, calc(12,8,0,0)); near(-2,calc(-3,1,0,0)); eq(-1,Calculator.category(20));''',
    '01-bmi': '''near(22.857142857142858,calc(175,70,20,0)); near(25,calc(200,100,20,0));
        eq(0,Calculator.category(18.499)); eq(1,Calculator.category(18.5));
        eq(1,Calculator.category(24.999)); eq(2,Calculator.category(25));
        eq(2,Calculator.category(29.999)); eq(3,Calculator.category(30));
        rejects(() -> calc(0,70,20,0));''',
    '02-temperature': '''near(32,calc(0,0,0,0)); near(212,calc(100,0,0,0));
        near(-40,calc(-40,0,0,0)); near(0,calc(32,0,0,1)); near(100,calc(212,0,0,1));
        near(-459.67,calc(-273.15,0,0,0)); near(-273.15,calc(-459.67,0,0,1));
        rejects(() -> calc(-274,0,0,0)); rejects(() -> calc(-460,0,0,1)); rejects(() -> calc(0,0,0,2));''',
    '03-grade': '''near(74,calc(80,70,0,0)); eq(0,Calculator.category(80)); eq(1,Calculator.category(70));
        eq(2,Calculator.category(60)); eq(3,Calculator.category(59.999)); near(100,calc(100,100,0,0));''',
    '04-tip-split': '''near(55,calc(100,10,2,0)); near(50,calc(100,0,2,0)); near(0,calc(0,10,2,0));
        rejects(() -> calc(100,10,0,0)); rejects(() -> calc(100,10,2.5,0));'''
}
total = 0
for project, body in test_sources.items():
    output = root / 'exam-kit/verification/local/model' / project
    output.mkdir(parents=True, exist_ok=True)
    test = output / 'KitModelTest.java'
    test.write_text('''import com.example.examkit.Calculator;
public class KitModelTest {
    static int checks;
    static double calc(double a,double b,double c,int choice) { return Calculator.calculate(a,b,c,0,choice); }
    static void near(double e,double a) { if(Math.abs(e-a)>0.0000001) throw new AssertionError(e+" != "+a); checks++; }
    static void eq(int e,int a) { if(e!=a) throw new AssertionError(e+" != "+a); checks++; }
    static void rejects(Runnable action) { try { action.run(); } catch(IllegalArgumentException e) { checks++; return; } throw new AssertionError("Expected rejection"); }
    public static void main(String[] args) { %s System.out.println(checks); }
}
''' % body, encoding='utf-8')
    calculator = root / 'exam-kit' / project / 'app/src/main/java/com/example/examkit/Calculator.java'
    subprocess.run([str(java_home / 'bin/javac.exe'), '-encoding', 'UTF-8', '-d', str(output), str(calculator), str(test)], check=True)
    checks = int(subprocess.check_output([str(java_home / 'bin/java.exe'), '-cp', str(output), 'KitModelTest'], text=True).strip())
    print(f'PASS: {project}: {checks} model checks')
    total += checks
print(f'PASS: {total} model checks in 5 independent projects')
