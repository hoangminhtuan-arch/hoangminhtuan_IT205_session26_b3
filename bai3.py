from abc import ABC, abstractmethod


class Champion(ABC):
    """
    Lớp trừu tượng đại diện cho một quân cờ.
    """

    def __init__(self, champion_id, name, base_hp, base_atk):
        self.champion_id = champion_id
        self.name = name

        self.base_hp = base_hp if base_hp > 0 else 100
        self.base_atk = base_atk if base_atk > 0 else 100

    @abstractmethod
    def calculate_skill_damage(self):
        """
        Tính sát thương kỹ năng.
        """
        pass

    def get_combat_power(self):
        """
        Chiến lực = HP + Damage * 1.5
        """
        return self.base_hp + self.calculate_skill_damage() * 1.5

    def __add__(self, other):
        """
        Hỗ trợ:
        Champion + Champion
        Champion + number
        """
        if isinstance(other, Champion):
            return self.get_combat_power() + other.get_combat_power()

        if isinstance(other, (int, float)):
            return self.get_combat_power() + other

        return NotImplemented

    def __radd__(self, other):
        """
        Hỗ trợ:
        number + Champion
        """
        if isinstance(other, (int, float)):
            return other + self.get_combat_power()

        return NotImplemented

    def __gt__(self, other):
        """
        So sánh chiến lực.
        """
        return self.get_combat_power() > other.get_combat_power()


class Warrior(Champion):
    """
    Tướng hệ Warrior.
    """

    def __init__(
        self,
        champion_id,
        name,
        base_hp,
        base_atk,
        shield_bonus
    ):
        super().__init__(
            champion_id,
            name,
            base_hp,
            base_atk
        )

        self.shield_bonus = shield_bonus

    def calculate_skill_damage(self):
        return self.base_atk * 2 + self.shield_bonus


class Mage(Champion):
    """
    Tướng hệ Mage.
    """

    def __init__(
        self,
        champion_id,
        name,
        base_hp,
        base_atk,
        ability_power
    ):
        super().__init__(
            champion_id,
            name,
            base_hp,
            base_atk
        )

        self.ability_power = ability_power

    def calculate_skill_damage(self):
        return self.base_atk * self.ability_power


def find_champion(pool, champion_id):
    """
    Tìm tướng theo mã.
    """
    for champion in pool:
        if champion.champion_id.upper() == champion_id.upper():
            return champion

    return None


def input_number(message, number_type=int):
    """
    Nhập số có xử lý ngoại lệ.
    """
    while True:
        try:
            return number_type(input(message))
        except ValueError:
            print("Dữ liệu không hợp lệ. Vui lòng nhập số!")


def show_pool(pool):
    print("\n--- DANH SÁCH QUÂN CỜ TRONG BỂ TƯỚNG ---")

    print(
        f"{'Mã':<8}"
        f"{'Tên tướng':<20}"
        f"{'Hệ':<10}"
        f"{'HP':<8}"
        f"{'ATK':<8}"
        f"{'Chỉ số riêng':<20}"
        f"{'Chiến lực'}"
    )

    print("-" * 90)

    for champion in pool:

        if isinstance(champion, Warrior):
            race = "Warrior"
            special = f"Armor: {champion.shield_bonus}"

        else:
            race = "Mage"
            special = f"AP: {champion.ability_power}"

        print(
            f"{champion.champion_id:<8}"
            f"{champion.name:<20}"
            f"{race:<10}"
            f"{champion.base_hp:<8}"
            f"{champion.base_atk:<8}"
            f"{special:<20}"
            f"{champion.get_combat_power():.0f}"
        )

    print("-" * 90)


def add_champion(pool):

    print("\n1. Warrior")
    print("2. Mage")

    choice = input("Chọn hệ: ")

    champion_id = input("Nhập mã tướng: ").upper()

    if find_champion(pool, champion_id):
        print("Lỗi: Mã tướng đã tồn tại!")
        return

    name = input("Nhập tên tướng: ")

    hp = input_number("Nhập HP: ")
    atk = input_number("Nhập ATK: ")

    if choice == "1":

        armor = input_number("Nhập Armor: ")

        champion = Warrior(
            champion_id,
            name,
            hp,
            atk,
            armor
        )

    elif choice == "2":

        ap = input_number(
            "Nhập Ability Power: ",
            float
        )

        champion = Mage(
            champion_id,
            name,
            hp,
            atk,
            ap
        )

    else:
        print("Hệ không hợp lệ!")
        return

    pool.append(champion)

    print("\nThêm tướng thành công!")
    print(
        f"Mã: {champion.champion_id} | "
        f"Tên: {champion.name} | "
        f"Chiến lực: {champion.get_combat_power():.0f}"
    )


def compare_champions(pool):

    print("\n--- SO SÁNH QUÂN CỜ ---")

    id1 = input("Nhập mã tướng thứ nhất: ").upper()
    id2 = input("Nhập mã tướng thứ hai: ").upper()

    c1 = find_champion(pool, id1)
    c2 = find_champion(pool, id2)

    if not c1:
        print(f"Mã tướng {id1} không hợp lệ!")
        return

    if not c2:
        print(f"Mã tướng {id2} không hợp lệ!")
        return

    if c1 > c2:
        stronger = c1
        weaker = c2
    else:
        stronger = c2
        weaker = c1

    print(
        f"\nKết quả: "
        f"{stronger.champion_id} - {stronger.name} "
        f"mạnh hơn "
        f"{weaker.champion_id} - {weaker.name}"
    )


def team_power(pool):

    print("\n--- TÍNH CHIẾN LỰC ĐỘI HÌNH ---")

    ids = input(
        "Nhập danh sách mã tướng: "
    ).split(",")

    team = []

    for champion_id in ids:

        champion_id = champion_id.strip().upper()

        champion = find_champion(
            pool,
            champion_id
        )

        if champion:
            team.append(champion)
        else:
            print(
                f"Mã tướng "
                f"{champion_id} "
                f"không hợp lệ, bỏ qua!"
            )

    if not team:
        print("Không có tướng hợp lệ!")
        return

    total = sum(team)

    print("\nDanh sách đội hình:")

    for index, champion in enumerate(team, start=1):
        print(
            f"{index}. "
            f"{champion.champion_id} - "
            f"{champion.name} | "
            f"Chiến lực: "
            f"{champion.get_combat_power():.0f}"
        )

    print(
        f"\nTổng chiến lực đội hình: "
        f"{total:.0f}"
    )


def main():

    champion_pool = [

        Warrior(
            "WAR01",
            "Rikkei Knight",
            1200,
            300,
            150
        ),

        Warrior(
            "WAR02",
            "Steel Guardian",
            1500,
            250,
            200
        ),

        Mage(
            "MAG01",
            "Rikkei Wizard",
            800,
            500,
            2.0
        )
    ]

    while True:

        print("\n===== RIKKEI RPG =====")
        print("1. Xem bể tướng")
        print("2. Thêm tướng")
        print("3. So sánh tướng")
        print("4. Tính chiến lực đội hình")
        print("5. Thoát")

        choice = input(
            "Chọn chức năng (1-5): "
        )

        match choice:

            case "1":
                show_pool(champion_pool)

            case "2":
                add_champion(champion_pool)

            case "3":
                compare_champions(champion_pool)

            case "4":
                team_power(champion_pool)

            case "5":
                print(
                    "\nCảm ơn bạn đã sử dụng "
                    "Rikkei RPG!"
                )
                break

            case _:
                print("Lựa chọn không hợp lệ!")


if __name__ == "__main__":
    main()