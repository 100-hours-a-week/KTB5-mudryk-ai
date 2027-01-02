import click
from dataclasses import dataclass

@dataclass
class Pet:
    name: str
    fullness: int = 50
    happiness: int = 50
    health: int = 50
    

@click.command()
def play():
    # 펫의 이름을 입력받는 질문 받기
    pet_name = click.prompt("펫의 이름을 입력하세요", type=str)
    pet = Pet(name=pet_name)
    click.echo(f"""
        ================================
                     MY LITTLE PET
        ================================


                 /\_/\ 
                ( o.o )
                 > ^ <

            이름     : {pet.name}
            포만감   : {pet.fullness} / 100
            행복도   : {pet.happiness} / 100
            체력     : {pet.health} / 100

--------------------------------
 1. 밥 주기
 2. 놀아주기
 3. 재우기
 4. 종료하기
--------------------------------
    """)
    while True:
        user_choice = click.prompt("원하는 행동을 선택하세요", type=int)
        if user_choice == 1:
            pet.fullness = min(pet.fullness + 10, 100)
            click.echo(f"{pet.name}에게 밥을 주었습니다. 포만감이 {pet.fullness}로 증가했습니다.")
        elif user_choice == 2:
            pet.happiness = min(pet.happiness + 10, 100)
            click.echo(f"{pet.name}과 놀아주었습니다. 행복도가 {pet.happiness}로 증가했습니다.")
        elif user_choice == 3:
            pet.health = min(pet.health + 10, 100)
            click.echo(f"{pet.name}을 재웠습니다. 체력이 {pet.health}로 증가했습니다.")
        elif user_choice == 4:
            click.echo(f"{pet.name}(이)랑 놀아줘서 고맙다냥!")
            break
    

if __name__ == "__main__":
    play()