#include "MachinePost.h"

Command::Command(CommandType t, int nextTrue, int nextFalse) 
    : type(t), nextInstructionIfTrue(nextTrue), nextInstructionIfFalse(nextFalse), instructionNumber(-1) {}

void Command::setInstructionNumber(int num){
    instructionNumber = num;
}

SimpleCommand::SimpleCommand(CommandType t, int nextTrue)
    : Command(t, nextTrue) {
    if(t == CommandType::CONDITIONAL){
        throw std::invalid_argument("Conditional commands must use ConditionalCommands class");
    }
}

int SimpleCommand::execute(std::map<int, bool>& tape, int& headPosition) const {
    switch (getType()) {
        case CommandType::SET_MARK:
            tape[headPosition] = true;
            break;
        case CommandType::ERASE_MARK:
            if (tape.count(headPosition)) {
                tape.erase(headPosition);
            }
            break;
        case CommandType::MOVE_LEFT:
            headPosition--;
            break;
        case CommandType::MOVE_RIGHT:
            headPosition++;
            break;
        case CommandType::STOP:
            return 0;
        default:
            break;
    }
    return getNextInstructionIfTrue();
}

ConditionalCommand::ConditionalCommand(int nextIfMark, int nextIfNoMark)
    : Command(CommandType::CONDITIONAL, nextIfMark, nextIfNoMark) {}

int ConditionalCommand::execute(std::map<int, bool>& tape, int& headPosition) const {
    if(tape.count(headPosition)){
        return getNextInstructionIfTrue();
    } else {
        return getNextInstructionIfFalse();
    }
}

PostMachine::PostMachine()
    : headPosition(INITIAL_POSITION), currentInstructionNumber(1) {}

void PostMachine::addCommand(std::unique_ptr<Command> command){
    command->setInstructionNumber(static_cast<int>(program.size()) + 1);
    program.push_back(std::move(command));
}

void PostMachine::setInitialTape(const std::string& inputString){
    tape.clear();
    for(size_t i = 0; i < inputString.length(); i++){
        if(inputString[i] == '1'){
            tape[INITIAL_POSITION + static_cast<int>(i)] = true;
        }
    }
    headPosition = INITIAL_POSITION;
}

void PostMachine::run(){
    currentInstructionNumber = 1;
    while(currentInstructionNumber != 0){
        if(currentInstructionNumber < 1 || 
           static_cast<size_t>(currentInstructionNumber) > program.size()){
            throw std::out_of_range("Invalid instruction number or program flow error.");
        }

        const Command& currentCommand = *program[currentInstructionNumber - 1];
        int next = currentCommand.execute(tape, headPosition);
        currentInstructionNumber = next;
    }
}

std::string PostMachine::getTapeFragment(int startIdx, int length) const {
    std::string fragment = "";
    for(int i = 0; i < length; ++i){
        if(tape.count(startIdx + i)){
            fragment += '1';
        } else {
            fragment += '0';
        }
    }
    return fragment;
}

bool PostMachine::isMarked(int index) const {
    return tape.count(index) != 0;
}
