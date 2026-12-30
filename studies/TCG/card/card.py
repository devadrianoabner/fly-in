from soul import Aspect


class Card:
    def __init__(self,
                 name: str = "Unknown name",
                 type_: int = 0,
                 aspect: Aspect = Aspect.ALL,
                 status: int = 0,
                 is_used: bool = False) -> None:
        self._name = name
        self._type = type_
        self._aspect = aspect
        self._status = status
        self._is_used = is_used

    def show(self) -> None:
        if self._name == "Unknown name":
            print("Unlabeled card")
        else:
            print(f"Card name {self._name}")


if __name__ == "__main__":
    first_card = Card("The First")
    second_card = Card()
    first_card.show()
    second_card.show()
