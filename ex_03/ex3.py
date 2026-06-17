from abc import ABC, abstractmethod


class Champion(ABC):
    def __init__(self, champion_id, name, base_hp, base_atk):
        self.champion_id = champion_id
        self.name = name
        self.base_hp = base_hp if base_hp > 0 else 100
        self.base_atk = base_atk if base_atk > 0 else 100

    @abstractmethod
    def calculate_skill_damage(self):
        pass

    def get_combat_power(self):
        return self.base_hp + (self.calculate_skill_damage() * 1.5)

    def __add__(self, other):
        if isinstance(other, Champion):
            return self.get_combat_power() + other.get_combat_power()
        elif isinstance(other, (int, float)):
            return self.get_combat_power() + other
        return NotImplemented

    def __gt__(self, other):
        return self.get_combat_power() > other.get_combat_power()


class Warrior(Champion):
    def __init__(self, champion_id, name, base_hp, base_atk, shield_bonus):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.shield_bonus = shield_bonus

    def calculate_skill_damage(self):
        return self.base_atk * 2 + self.shield_bonus


class Mage(Champion):

    def __init__(self, champion_id, name, base_hp, base_atk, ability_power):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.ability_power = ability_power

    def calculate_skill_damage(self):
        return self.base_atk * self.ability_power


champion_pool = [
    Warrior("WAR01", "Rikkei Knight", 1200, 300, 150),
    Warrior("WAR02", "Steel Guardian", 1500, 250, 200),
    Mage("MAG01", "Rikkei Wizard", 800, 500, 2.0)
]


def find_champion_by_id(champion_id):
    for champ in champion_pool:
        if champ.champion_id == champion_id:
            return champ
    return None


def show_champions():
    print("\n--- DANH SÁCH QUÂN CỜ ---")
    for champ in champion_pool:
        if isinstance(champ, Warrior):
            extra = f"Armor: {champ.shield_bonus}"
            role = "Warrior"
        else:
            extra = f"Mana: {champ.ability_power}"
            role = "Mage"

        print(f"{champ.champion_id} | {champ.name} | {role} | HP: {champ.base_hp} | ATK: {champ.base_atk} | {extra} | Power: {champ.get_combat_power()}")


def add_champion():
    try:
        role = int(input("Chọn hệ (1-Warrior, 2-Mage): "))
        champion_id = input("Nhập mã tướng: ")

        if find_champion_by_id(champion_id):
            print("Mã tướng đã tồn tại!")
            return

        name = input("Nhập tên tướng: ")
        hp = int(input("Nhập HP: "))
        atk = int(input("Nhập ATK: "))

        if role == 1:
            armor = int(input("Nhập Armor: "))
            champ = Warrior(champion_id, name, hp, atk, armor)

        elif role == 2:
            ap = float(input("Nhập Ability Power: "))
            champ = Mage(champion_id, name, hp, atk, ap)

        else:
            print("Hệ không hợp lệ!")
            return

        champion_pool.append(champ)
        print("Thêm tướng thành công!")

    except ValueError:
        print("Dữ liệu nhập không hợp lệ!")


def compare_champions():
    id1 = input("Nhập mã tướng thứ nhất: ")
    id2 = input("Nhập mã tướng thứ hai: ")

    c1 = find_champion_by_id(id1)
    c2 = find_champion_by_id(id2)

    if not c1:
        print(f"Mã tướng {id1} không hợp lệ!")
        return

    if not c2:
        print(f"Mã tướng {id2} không hợp lệ!")
        return

    if c1 > c2:
        print(f"{c1.name} mạnh hơn {c2.name}")
    else:
        print(f"{c2.name} mạnh hơn hoặc bằng {c1.name}")


def team_power():
    ids = input("Nhập danh sách mã tướng (cách nhau dấu phẩy): ").split(",")
    total = 0

    for champion_id in ids:
        champion_id = champion_id.strip()
        champ = find_champion_by_id(champion_id)

        if champ:
            total = champ + total
        else:
            print(f"Mã tướng {champion_id} không hợp lệ, bỏ qua!")

    print("Tổng chiến lực đội hình:", total)


def main():
    while True:
        print("\n===== RIKKEI RPG =====")
        print("1. Hiển thị bể tướng")
        print("2. Thêm quân cờ")
        print("3. So sánh quân cờ")
        print("4. Tính tổng chiến lực đội hình")
        print("5. Thoát")

        choice = input("Chọn chức năng: ")

        if choice == "1":
            show_champions()
        elif choice == "2":
            add_champion()
        elif choice == "3":
            compare_champions()
        elif choice == "4":
            team_power()
        elif choice == "5":
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break
        else:
            print("Lựa chọn không hợp lệ!")


main()