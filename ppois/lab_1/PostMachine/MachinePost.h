#pragma once

#include <map>
#include <string>
#include <vector>
#include <iostream>
#include <stdexcept>
#include <memory>

/// @brief Начальная позиция головки машины Поста
const int INITIAL_POSITION = 0;

/// @brief Перечисление типов команд машины Поста
enum class CommandType {
    SET_MARK,      ///< Установить метку на текущей ячейке
    ERASE_MARK,    ///< Стереть метку с текущей ячейки
    MOVE_LEFT,     ///< Сдвинуть головку влево
    MOVE_RIGHT,    ///< Сдвинуть головку вправо
    CONDITIONAL,   ///< Условный переход в зависимости от наличия метки
    STOP           ///< Остановить выполнение программы
};

/**
 * @brief Абстрактный базовый класс команды машины Поста
 */
class Command {
protected:
    CommandType type;                    ///< Тип команды
    int nextInstructionIfTrue;          ///< Следующая инструкция, если условие выполнено
    int nextInstructionIfFalse;         ///< Следующая инструкция, если условие не выполнено
    int instructionNumber;              ///< Номер текущей инструкции

public:
    /**
     * @brief Конструктор команды
     * @param t Тип команды
     * @param nextTrue Номер следующей инструкции при успехе
     * @param nextFalse Номер следующей инструкции при неудаче (по умолчанию -1)
     */
    Command(CommandType t, int nextTrue, int nextFalse = -1);

    virtual ~Command() = default;

    /// @brief Получить тип команды
    CommandType getType() const;

    /// @brief Установить номер инструкции
    /// @param num Номер инструкции
    void setInstructionNumber(int num);

    /// @brief Получить номер инструкции
    int getInstructionNumber() const;

    /// @brief Получить следующую инструкцию при успехе
    int getNextInstructionIfTrue() const;

    /// @brief Получить следующую инструкцию при неудаче
    int getNextInstructionIfFalse() const;

    /**
     * @brief Выполнить команду
     * @param tape Лента машины
     * @param headPosition Позиция головки
     * @return Номер следующей инструкции
     */
    virtual int execute(std::map<int, bool>& tape, int& headPosition) const = 0;
};

/**
 * @brief Класс простой команды (безусловной)
 */
class SimpleCommand : public Command {
public:
    /**
     * @brief Конструктор простой команды
     * @param t Тип команды (не CONDITIONAL)
     * @param nextTrue Следующая инструкция
     */
    SimpleCommand(CommandType t, int nextTrue);

    int execute(std::map<int, bool>& tape, int& headPosition) const override;
};

/**
 * @brief Класс условной команды (ветвление по наличию метки)
 */
class ConditionalCommand : public Command {
public:
    /**
     * @brief Конструктор условной команды
     * @param nextIfMark Следующая инструкция, если метка есть
     * @param nextIfNotMark Следующая инструкция, если метки нет
     */
    ConditionalCommand(int nextIfMark, int nextIfNotMark);

    int execute(std::map<int, bool>& tape, int& headPosition) const override;
};

/**
 * @brief Класс машины Поста, реализующей пошаговое выполнение команд
 */
class PostMachine {
private:
    std::map<int, bool> tape;                               ///< Лента с метками
    int headPosition;                                       ///< Текущая позиция головки
    std::vector<std::unique_ptr<Command>> program;          ///< Программа (последовательность команд)
    int currentInstructionNumber;                           ///< Текущий номер инструкции

public:
    /// @brief Конструктор машины Поста
    PostMachine();

    /**
     * @brief Добавить команду в программу
     * @param command Указатель на команду
     */
    void addCommand(std::unique_ptr<Command> command);

    /**
     * @brief Установить начальное состояние ленты
     * @param inputString Строка из 0 и 1, где 1 — метка
     */
    void setInitialTape(const std::string& inputString);

    /// @brief Запустить выполнение программы
    void run();

    /**
     * @brief Получить фрагмент ленты
     * @param startIdx Начальный индекс
     * @param length Длина фрагмента
     * @return Строка из 0 и 1, представляющая состояние ленты
     */
    std::string getTapeFragment(int startIdx, int length) const;

    /**
     * @brief Проверить наличие метки по индексу
     * @param index Индекс на ленте
     * @return true, если метка есть
     */
    bool isMarked(int index) const;

    /// @brief Получить текущую позицию головки
    int getHeadPosition() const;

    /// @brief Получить номер текущей инструкции
    int getCurrentInstructionNumber() const;
};
