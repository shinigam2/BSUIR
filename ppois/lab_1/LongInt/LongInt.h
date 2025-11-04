#ifndef LONGINT_H
#define LONGINT_H

#include <iostream>
#include <string>
#include <vector>
#include <stdexcept>

/**
 * @brief Класс для работы с произвольно большими целыми числами
 * 
 * Хранит цифры в векторе в обратном порядке и поддерживает основные арифметические операции,
 * сравнение, инкременты/декременты и преобразование в int.
 */
class LongInt {
private:
    std::vector<int> digits; ///< Цифры числа в обратном порядке (младшие — первыми)
    bool negative;           ///< Признак отрицательного числа

    /// @brief Удаляет ведущие нули и нормализует знак
    void removeLeadingZeros();

    /// @brief Сравнивает модули двух чисел
    static int compareAbs(const LongInt &a, const LongInt &b);

    /// @brief Складывает модули двух чисел
    static LongInt addAbs(const LongInt &a, const LongInt &b);

    /// @brief Вычитает модули двух чисел (a - b), предполагая |a| ≥ |b|
    static LongInt subAbs(const LongInt &a, const LongInt &b);

public:
    /// @brief Конструктор по умолчанию (создаёт 0)
    LongInt();

    /// @brief Конструктор из long long
    LongInt(long long num);

    /// @brief Конструктор из строки (например, "-123456")
    LongInt(const std::string &num);

    /// @brief Преобразование в int (может вызвать переполнение)
    operator int() const;

    // === Арифметика ===

    LongInt operator+(const LongInt &other) const; ///< Сложение
    LongInt &operator+=(const LongInt &other);     ///< Сложение с присваиванием

    LongInt operator+(long long num) const;        ///< Сложение с числом
    LongInt &operator+=(long long num);            ///< Сложение с числом и присваиванием

    LongInt operator-(const LongInt &other) const; ///< Вычитание
    LongInt &operator-=(const LongInt &other);     ///< Вычитание с присваиванием

    LongInt operator-(long long num) const;        ///< Вычитание числа
    LongInt &operator-=(long long num);            ///< Вычитание числа с присваиванием

    LongInt operator*(const LongInt &other) const; ///< Умножение
    LongInt &operator*=(const LongInt &other);     ///< Умножение с присваиванием

    LongInt operator*(long long num) const;        ///< Умножение на число
    LongInt &operator*=(long long num);            ///< Умножение на число с присваиванием

    LongInt operator/(const LongInt &other) const; ///< Деление
    LongInt &operator/=(const LongInt &other);     ///< Деление с присваиванием

    LongInt operator/(long long num) const;        ///< Деление на число
    LongInt &operator/=(long long num);            ///< Деление на число с присваиванием

    // === Инкременты и декременты ===

    LongInt &operator++();    ///< Префиксный инкремент
    LongInt operator++(int);  ///< Постфиксный инкремент
    LongInt &operator--();    ///< Префиксный декремент
    LongInt operator--(int);  ///< Постфиксный декремент

    // === Сравнение ===

    bool operator==(const LongInt &other) const; ///< Равенство
    bool operator!=(const LongInt &other) const; ///< Неравенство
    bool operator<(const LongInt &other) const;  ///< Меньше
    bool operator<=(const LongInt &other) const; ///< Меньше или равно
    bool operator>(const LongInt &other) const;  ///< Больше
    bool operator>=(const LongInt &other) const; ///< Больше или равно

    bool operator<(long long num) const;         ///< Меньше числа
    bool operator<=(long long num) const;        ///< Меньше или равно числу
    bool operator>(long long num) const;         ///< Больше числа
    bool operator>=(long long num) const;        ///< Больше или равно числу

    // === Ввод и вывод ===

    /**
     * @brief Потоковый вывод числа
     * @param os Поток вывода
     * @param num Число
     * @return Поток вывода
     */
    friend std::ostream &operator<<(std::ostream &os, const LongInt &num);

    /**
     * @brief Потоковый ввод числа
     * @param is Поток ввода
     * @param num Число
     * @return Поток ввода
     */
    friend std::istream &operator>>(std::istream &is, LongInt &num);
};

#endif
