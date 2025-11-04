#include "MachinePost.h"
#include <gtest/gtest.h>

// Проверка базовой команды SET_MARK
TEST(SimpleCommandTest, SetMarkCommand) {
    std::map<int, bool> tape;
    int head = 0;
    SimpleCommand cmd(CommandType::SET_MARK, 2);
    int next = cmd.execute(tape, head);
    EXPECT_TRUE(tape[0]);
    EXPECT_EQ(next, 2);
}

// Проверка команды ERASE_MARK
TEST(SimpleCommandTest, EraseMarkCommand) {
    std::map<int, bool> tape = {{0, true}};
    int head = 0;
    SimpleCommand cmd(CommandType::ERASE_MARK, 2);
    int next = cmd.execute(tape, head);
    EXPECT_FALSE(tape.count(0));
    EXPECT_EQ(next, 2);
}

// Проверка MOVE_LEFT
TEST(SimpleCommandTest, MoveLeftCommand) {
    std::map<int, bool> tape;
    int head = 1;
    SimpleCommand cmd(CommandType::MOVE_LEFT, 3);
    int next = cmd.execute(tape, head);
    EXPECT_EQ(head, 0);
    EXPECT_EQ(next, 3);
}

// Проверка MOVE_RIGHT
TEST(SimpleCommandTest, MoveRightCommand) {
    std::map<int, bool> tape;
    int head = 0;
    SimpleCommand cmd(CommandType::MOVE_RIGHT, 4);
    int next = cmd.execute(tape, head);
    EXPECT_EQ(head, 1);
    EXPECT_EQ(next, 4);
}

// Проверка STOP
TEST(SimpleCommandTest, StopCommand) {
    std::map<int, bool> tape;
    int head = 0;
    SimpleCommand cmd(CommandType::STOP, 0);
    int next = cmd.execute(tape, head);
    EXPECT_EQ(next, 0);
}

// Проверка выброса исключения при создании условной команды через SimpleCommand
TEST(SimpleCommandTest, ThrowsOnConditionalType) {
    EXPECT_THROW(SimpleCommand(CommandType::CONDITIONAL, 1), std::invalid_argument);
}

// Проверка ConditionalCommand при наличии метки
TEST(ConditionalCommandTest, WithMark) {
    std::map<int, bool> tape = {{0, true}};
    int head = 0;
    ConditionalCommand cmd(2, 3);
    int next = cmd.execute(tape, head);
    EXPECT_EQ(next, 2);
}

// Проверка ConditionalCommand при отсутствии метки
TEST(ConditionalCommandTest, WithoutMark) {
    std::map<int, bool> tape;
    int head = 0;
    ConditionalCommand cmd(2, 3);
    int next = cmd.execute(tape, head);
    EXPECT_EQ(next, 3);
}

// Проверка установки начальной ленты
TEST(PostMachineTest, SetInitialTape) {
    PostMachine machine;
    machine.setInitialTape("101");
    EXPECT_TRUE(machine.isMarked(0));
    EXPECT_FALSE(machine.isMarked(1));
    EXPECT_TRUE(machine.isMarked(2));
}

// Проверка выполнения простой программы
TEST(PostMachineTest, RunSimpleProgram) {
    PostMachine machine;
    machine.setInitialTape("0");

    machine.addCommand(std::make_unique<SimpleCommand>(CommandType::SET_MARK, 2));
    machine.addCommand(std::make_unique<SimpleCommand>(CommandType::MOVE_RIGHT, 3));
    machine.addCommand(std::make_unique<SimpleCommand>(CommandType::SET_MARK, 4));
    machine.addCommand(std::make_unique<SimpleCommand>(CommandType::STOP, 0));

    machine.run();

    EXPECT_TRUE(machine.isMarked(0));
    EXPECT_TRUE(machine.isMarked(1));
    EXPECT_EQ(machine.getHeadPosition(), 1);
    EXPECT_EQ(machine.getCurrentInstructionNumber(), 0);
}

// Проверка getTapeFragment
TEST(PostMachineTest, TapeFragment) {
    PostMachine machine;
    machine.setInitialTape("10101");
    std::string frag = machine.getTapeFragment(0, 5);
    EXPECT_EQ(frag, "10101");
}

// Проверка ошибки при выходе за пределы программы
TEST(PostMachineTest, InvalidInstructionThrows) {
    PostMachine machine;
    machine.addCommand(std::make_unique<SimpleCommand>(CommandType::MOVE_RIGHT, 99)); // 99 не существует
    EXPECT_THROW(machine.run(), std::out_of_range);
}
