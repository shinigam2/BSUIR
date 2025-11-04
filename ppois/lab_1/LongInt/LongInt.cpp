#include "LongInt.h"

LongInt::LongInt() : negative(false) {
    digits.push_back(0);
}
LongInt::LongInt(long long num) {
    if (num < 0) {
        negative = true;
        num = -num;
    } else {
        negative = false;
    }
    if (num == 0)
        digits.push_back(0);
    while (num > 0) {
        digits.push_back(num % 10);
        num /= 10;
    }
}
LongInt::LongInt(const std::string &num) {
    negative = false;
    std::string s = num;
    if (s.empty())
        throw std::invalid_argument("Empty string");
    if (s[0] == '-') {
        negative = true;
        s = s.substr(1);
    }
    for (auto it = s.rbegin(); it != s.rend(); ++it) {
        if (!isdigit(*it))
            throw std::invalid_argument("Invalid character in number");
        digits.push_back(*it - '0');
    }
    removeLeadingZeros();
}
void LongInt::removeLeadingZeros() {
    while (digits.size() > 1 && digits.back() == 0)
        digits.pop_back();
    if (digits.size() == 1 && digits[0] == 0)
        negative = false;
}
int LongInt::compareAbs(const LongInt &a, const LongInt &b) {
    if (a.digits.size() != b.digits.size())
        return a.digits.size() < b.digits.size() ? -1 : 1;
    for (int i = (int)a.digits.size() - 1; i >= 0; --i) {
        if (a.digits[i] != b.digits[i])
            return a.digits[i] < b.digits[i] ? -1 : 1;
    }
    return 0;
}
LongInt LongInt::addAbs(const LongInt &a, const LongInt &b) {
    LongInt result;
    result.digits.clear();
    int carry = 0;
    for (size_t i = 0; i < std::max(a.digits.size(), b.digits.size()) || carry; ++i) {
        int sum = carry;
        if (i < a.digits.size()) sum += a.digits[i];
        if (i < b.digits.size()) sum += b.digits[i];
        result.digits.push_back(sum % 10);
        carry = sum / 10;
    }
    result.removeLeadingZeros();
    return result;
}
LongInt LongInt::subAbs(const LongInt &a, const LongInt &b) {
    LongInt result;
    result.digits.clear();
    int carry = 0;
    for (size_t i = 0; i < a.digits.size(); ++i) {
        int diff = a.digits[i] - carry - (i < b.digits.size() ? b.digits[i] : 0);
        if (diff < 0) {
            diff += 10;
            carry = 1;
        } else carry = 0;
        result.digits.push_back(diff);
    }
    result.removeLeadingZeros();
    return result;
}
LongInt::operator int() const {
    long long res = 0;
    for (int i = (int)digits.size() - 1; i >= 0; --i)
        res = res * 10 + digits[i];
    if (negative) res = -res;
    return (int)res;
}
LongInt LongInt::operator+(const LongInt &other) const {
    if (negative == other.negative) {
        LongInt res = addAbs(*this, other);
        res.negative = negative;
        return res;
    } else {
        if (compareAbs(*this, other) >= 0) {
            LongInt res = subAbs(*this, other);
            res.negative = negative;
            return res;
        } else {
            LongInt res = subAbs(other, *this);
            res.negative = other.negative;
            return res;
        }
    }
}
LongInt &LongInt::operator+=(const LongInt &other) {
    *this = *this + other;
    return *this;
}
LongInt LongInt::operator+(long long num) const {
    return *this + LongInt(num);
}
LongInt &LongInt::operator+=(long long num) {
    *this = *this + LongInt(num);
    return *this;
}
LongInt LongInt::operator-(const LongInt &other) const {
    LongInt temp = other;
    temp.negative = !other.negative;
    return *this + temp;
}
LongInt &LongInt::operator-=(const LongInt &other) {
    *this = *this - other;
    return *this;
}
LongInt LongInt::operator-(long long num) const {
    return *this - LongInt(num);
}
LongInt &LongInt::operator-=(long long num) {
    *this = *this - LongInt(num);
    return *this;
}
LongInt LongInt::operator*(const LongInt &other) const {
    LongInt res;
    res.digits.assign(digits.size() + other.digits.size(), 0);
    for (size_t i = 0; i < digits.size(); ++i) {
        int carry = 0;
        for (size_t j = 0; j < other.digits.size() || carry; ++j) {
            long long cur = res.digits[i + j] +
                            (long long)digits[i] * (j < other.digits.size() ? other.digits[j] : 0) + carry;
            res.digits[i + j] = cur % 10;
            carry = cur / 10;
        }
    }
    res.negative = negative != other.negative;
    res.removeLeadingZeros();
    return res;
}
LongInt &LongInt::operator*=(const LongInt &other) {
    *this = *this * other;
    return *this;
}
LongInt LongInt::operator*(long long num) const {
    return *this * LongInt(num);
}
LongInt &LongInt::operator*=(long long num) {
    *this = *this * LongInt(num);
    return *this;
}
LongInt LongInt::operator/(const LongInt &other) const {
    if (other.digits.size() == 1 && other.digits[0] == 0)
        throw std::runtime_error("Division by zero");
    LongInt a = *this;
    LongInt b = other;
    a.negative = b.negative = false;
    LongInt result;
    result.digits.assign(a.digits.size(), 0);
    LongInt cur;
    cur.digits.clear();
    for (int i = (int)a.digits.size() - 1; i >= 0; --i) {
        cur.digits.insert(cur.digits.begin(), a.digits[i]);
        cur.removeLeadingZeros();
        int x = 0, l = 0, r = 9;
        while (l <= r) {
            int m = (l + r) / 2;
            LongInt t = b * LongInt(m);
            if (compareAbs(t, cur) <= 0) {
                x = m; l = m + 1;
            } else r = m - 1;
        }
        result.digits[i] = x;
        cur = subAbs(cur, b * LongInt(x));
    }
    result.negative = negative != other.negative;
    result.removeLeadingZeros();
    return result;
}
LongInt &LongInt::operator/=(const LongInt &other) {
    *this = *this / other;
    return *this;
}
LongInt LongInt::operator/(long long num) const {
    return *this / LongInt(num);
}
LongInt &LongInt::operator/=(long long num) {
    *this = *this / LongInt(num);
    return *this;
}
LongInt &LongInt::operator++() {
    *this += 1;
    return *this;
}
LongInt LongInt::operator++(int) {
    LongInt tmp = *this;
    ++(*this);
    return tmp;
}
LongInt &LongInt::operator--() {
    *this -= 1;
    return *this;
}
LongInt LongInt::operator--(int) {
    LongInt tmp = *this;
    --(*this);
    return tmp;
}
bool LongInt::operator==(const LongInt &other) const {
    return negative == other.negative && digits == other.digits;
}
bool LongInt::operator!=(const LongInt &other) const {
    return !(*this == other);
}
bool LongInt::operator<(const LongInt &other) const {
    if (negative != other.negative)
        return negative;
    int cmp = compareAbs(*this, other);
    return negative ? cmp > 0 : cmp < 0;
}
bool LongInt::operator<=(const LongInt &other) const { return *this < other || *this == other; }
bool LongInt::operator>(const LongInt &other) const { return !(*this <= other); }
bool LongInt::operator>=(const LongInt &other) const { return !(*this < other); }
bool LongInt::operator<(long long num) const { return *this < LongInt(num); }
bool LongInt::operator<=(long long num) const { return *this <= LongInt(num); }
bool LongInt::operator>(long long num) const { return *this > LongInt(num); }
bool LongInt::operator>=(long long num) const { return *this >= LongInt(num); }
std::ostream &operator<<(std::ostream &os, const LongInt &num) {
    if (num.negative) os << '-';
    for (int i = (int)num.digits.size() - 1; i >= 0; --i)
        os << num.digits[i];
    return os;
}
std::istream &operator>>(std::istream &is, LongInt &num) {
    std::string s; is >> s; num = LongInt(s); return is;
}