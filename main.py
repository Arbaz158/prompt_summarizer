from src.zero_shot import zero_short
from src.few_shot import few_shots
from src.cot import chain_of_thought
from src.react import reason_and_act
from src.stop_tokens import stop_tokens
from src.temprature import get_temp
from src.system_prompt import system_prompt


def main():
    print("\n zero shot response:")
    zero_short()
    print("\n few shot response:")
    few_shots()
    print("\n chain of thoughts response :")
    chain_of_thought()
    print("\n reason and react response :")
    reason_and_act()
    print("\n stop tokens response :")
    stop_tokens()
    print("\n temperature response :")
    get_temp()
    print("\n system prompt response :")
    system_prompt()

if __name__ == '__main__':
    main()


