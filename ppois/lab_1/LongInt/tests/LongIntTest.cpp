#include "gtest/gtest.h"
#include "LongInt.h"
#include <sstream>

// ---------- Конструкторы ----------
TEST(LongIntTest, DefaultConstructor) {
    LongInt a;
    EXPECT_EQ((int)a, 0);
}

TEST(LongIntTest, FromPositiveNumber) {
    LongInt a(12345);
    EXPECT_EQ((int)a, 12345);
}

TEST(LongIntTest, FromNegativeNumber) {
    LongInt a(-9876);
    EXPECT_EQ((int)a, -9876);
}

TEST(LongIntTest, FromStringPositive) {
    LongInt a("1234");
    EXPECT_EQ((int)a, 1234);
}

TEST(LongIntTest, FromStringNegative) {
    LongInt a("-4321");
    EXPECT_EQ((int)a, -4321);
}

TEST(LongIntTest, FromStringThrowsEmpty) {
    EXPECT_THROW(LongInt(""), std::invalid_argument);
}

TEST(LongIntTest, FromStringThrowsInvalidChar) {
    EXPECT_THROW(LongInt("12a3"), std::invalid_argument);
}

// ---------- Арифметика ----------
TEST(LongIntTest, AdditionSimple) {
    LongInt a(123), b(877);
    EXPECT_EQ((int)(a + b), 1000);
}

TEST(LongIntTest, AdditionNegative) {
    LongInt a(-100), b(-200);
    EXPECT_EQ((int)(a + b), -300);
}

TEST(LongIntTest, AdditionWithDifferentSigns) {
    LongInt a(300), b(-100);
    EXPECT_EQ((int)(a + b), 200);
}

TEST(LongIntTest, SubtractionSimple) {
    LongInt a(1000), b(1);
    EXPECT_EQ((int)(a - b), 999);
}

TEST(LongIntTest, SubtractionNegativeResult) {
    LongInt a(100), b(200);
    EXPECT_EQ((int)(a - b), -100);
}

TEST(LongIntTest, MultiplicationSimple) {
    LongInt a(25), b(4);
    EXPECT_EQ((int)(a * b), 100);
}

TEST(LongIntTest, MultiplicationWithNegative) {
    LongInt a(-10), b(5);
    EXPECT_EQ((int)(a * b), -50);
}

TEST(LongIntTest, DivisionSimple) {
    LongInt a(100), b(4);
    EXPECT_EQ((int)(a / b), 25);
}

TEST(LongIntTest, DivisionNegative) {
    LongInt a(-100), b(10);
    EXPECT_EQ((int)(a / b), -10);
}

TEST(LongIntTest, DivisionByZeroThrows) {
    LongInt a(100), b(0);
    EXPECT_THROW(a / b, std::runtime_error);
}

// ---------- Сравнения ----------
TEST(LongIntTest, ComparisonEqual) {
    LongInt a(123), b(123);
    EXPECT_TRUE(a == b);
    EXPECT_FALSE(a != b);
}

TEST(LongIntTest, ComparisonLessGreater) {
    LongInt a(5), b(10);
    EXPECT_TRUE(a < b);
    EXPECT_TRUE(b > a);
    EXPECT_TRUE(a <= b);
    EXPECT_TRUE(b >= a);
}

TEST(LongIntTest, ComparisonNegativePositive) {
    LongInt a(-5), b(3);
    EXPECT_TRUE(a < b);
    EXPECT_FALSE(a > b);
}

TEST(LongIntTest, ComparisonSameMagnitudeDifferentSigns) {
    LongInt a(-10), b(10);
    EXPECT_TRUE(a < b);
    EXPECT_TRUE(b > a);
}

// ---------- Инкремент/декремент ----------
TEST(LongIntTest, PrefixIncrement) {
    LongInt a(5);
    ++a;
    EXPECT_EQ((int)a, 6);
}

TEST(LongIntTest, PostfixIncrement) {
    LongInt a(7);
    LongInt b = a++;
    EXPECT_EQ((int)b, 7);
    EXPECT_EQ((int)a, 8);
}

TEST(LongIntTest, PrefixDecrement) {
    LongInt a(5);
    --a;
    EXPECT_EQ((int)a, 4);
}

TEST(LongIntTest, PostfixDecrement) {
    LongInt a(10);
    LongInt b = a--;
    EXPECT_EQ((int)b, 10);
    EXPECT_EQ((int)a, 9);
}

// ---------- Операции с long long ----------
TEST(LongIntTest, AddLongLong) {
    LongInt a(10);
    EXPECT_EQ((int)(a + 5), 15);
    a += 5;
    EXPECT_EQ((int)a, 15);
}

TEST(LongIntTest, SubLongLong) {
    LongInt a(20);
    EXPECT_EQ((int)(a - 5), 15);
    a -= 5;
    EXPECT_EQ((int)a, 15);
}

TEST(LongIntTest, DivLongLong) {
    LongInt a(100);
    EXPECT_EQ((int)(a / 10), 10);
    a /= 10;
    EXPECT_EQ((int)a, 10);
}

// ---------- Потоки ----------
TEST(LongIntTest, OutputStream) {
    LongInt a(-123);
    std::ostringstream oss;
    oss << a;
    EXPECT_EQ(oss.str(), "-123");
}

TEST(LongIntTest, InputStream) {
    std::istringstream iss("456");
    LongInt a;
    iss >> a;
    EXPECT_EQ((int)a, 456);
}
// ---------- operator+= ----------

// Оба положительные
TEST(LongIntTest, PlusEqual_BothPositive) {
    LongInt a(123);
    LongInt b(877);
    a += b;
    EXPECT_EQ((int)a, 1000);
}

// Оба отрицательные
TEST(LongIntTest, PlusEqual_BothNegative) {
    LongInt a(-200);
    LongInt b(-300);
    a += b;
    EXPECT_EQ((int)a, -500);
}

// Разные знаки, |a| > |b|
TEST(LongIntTest, PlusEqual_DifferentSignsAbsGreater) {
    LongInt a(500);
    LongInt b(-200);
    a += b;
    EXPECT_EQ((int)a, 300);
}

// Разные знаки, |a| < |b|
TEST(LongIntTest, PlusEqual_DifferentSignsAbsSmaller) {
    LongInt a(-200);
    LongInt b(500);
    a += b;
    EXPECT_EQ((int)a, 300);
}

// Сложение с нулем (в обоих направлениях)
TEST(LongIntTest, PlusEqual_AddZero) {
    LongInt a(1234);
    LongInt b(0);
    a += b;
    EXPECT_EQ((int)a, 1234);

    LongInt c(0);
    LongInt d(567);
    c += d;
    EXPECT_EQ((int)c, 567);
}

// Сложение, где есть перенос через несколько разрядов (например, 999 + 2)
TEST(LongIntTest, PlusEqual_WithCarry) {
    LongInt a(999);
    LongInt b(2);
    a += b;
    EXPECT_EQ((int)a, 1001);
}

// Результат = 0
TEST(LongIntTest, PlusEqual_ResultZero) {
    LongInt a(123);
    LongInt b(-123);
    a += b;
    EXPECT_EQ((int)a, 0);
}

