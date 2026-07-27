import unittest
import math
from app import processar_porcentagem, processar_raiz, evaluate_expression

class TestCalculatorLogic(unittest.TestCase):

    def test_processar_raiz(self):
        self.assertEqual(processar_raiz("√9"), "math.sqrt(9)")
        self.assertEqual(processar_raiz("√16 + √25"), "math.sqrt(16) + math.sqrt(25)")
        self.assertEqual(processar_raiz("√(16)"), "math.sqrt(16)")
        self.assertEqual(processar_raiz("√(9+7)"), "math.sqrt(9+7)")
        self.assertEqual(processar_raiz("5*√4"), "5*math.sqrt(4)")
        self.assertEqual(processar_raiz("10+2"), "10+2")

    def test_processar_porcentagem(self):
        self.assertEqual(processar_porcentagem("100+10%"), "(100)+((100)*10/100)")
        self.assertEqual(processar_porcentagem("200-50%"), "(200)-((200)*50/100)")
        self.assertEqual(processar_porcentagem("50*20%"), "(50)*((50)*20/100)")
        self.assertEqual(processar_porcentagem("100/10%"), "(100)/((100)*10/100)")
        self.assertEqual(processar_porcentagem("150.5+10.5%"), "(150.5)+((150.5)*10.5/100)")
        self.assertEqual(processar_porcentagem("100+10%+20%"), "(100)+((100)*10/100)+20%")

    def test_evaluate_expression(self):
        self.assertEqual(evaluate_expression("2+2"), 4)
        self.assertEqual(evaluate_expression("10-2*3"), 4)
        self.assertAlmostEqual(evaluate_expression("10/4"), 2.5)
        self.assertEqual(evaluate_expression("√9+1"), 4.0)
        self.assertEqual(evaluate_expression("100+10%"), 110.0)
        self.assertEqual(evaluate_expression("200-50%"), 100.0)
        self.assertEqual(evaluate_expression("√100+50%"), 15.0)  # √100=10, 10 + 50% de 10 = 15
        self.assertAlmostEqual(evaluate_expression("√2"), math.sqrt(2))

    def test_evaluate_expression_errors(self):
        with self.assertRaises(SyntaxError):
            evaluate_expression("2++2")
        with self.assertRaises(ZeroDivisionError):
            evaluate_expression("1/0")
        with self.assertRaises(NameError):
            evaluate_expression("a+b")
        with self.assertRaises(SyntaxError):
            evaluate_expression("√a")

if __name__ == '__main__':
    unittest.main()
