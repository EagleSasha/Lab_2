from vector import Vector
from binary_tree import BinaryTree
from factory import ObjectFactory

def main():
    print("=== Лабораторна 3.2 (варіант 9): Вектори ===\n")

    vectors = []

    while True:
        print("\nМеню:")
        print("1. Додати вектор")
        print("2. Показати всі вектори")
        print("3. Збільшити або зменшити довжину вектора")
        print("4. Пошук вектора за довжиною")
        print("5. Побудувати бінарне дерево та виконати обхід (inorder)")
        print("6. Вихід")

        choice = input("Ваш вибір: ")

        if choice == "1":
            vector = ObjectFactory.create_vector()
            vectors.append(vector)
            print("✅ Вектор додано.")
        elif choice == "2":
            if not vectors:
                print("⚠️ Список порожній.")
            else:
                for v in vectors:
                    print(v.info())
        elif choice == "3":
            if not vectors:
                print("⚠️ Немає векторів.")
                continue
            for i, v in enumerate(vectors, 1):
                print(f"{i}. {v.info()}")
            idx = int(input("Оберіть номер: ")) - 1
            action = input("Введіть дію (inc/dec): ")
            times = float(input("У скільки разів: "))
            if action == "inc":
                vectors[idx].increase(times)
            elif action == "dec":
                vectors[idx].decrease(times)
            print("✅ Оновлено.")
        elif choice == "4":
            target = float(input("Введіть довжину для пошуку: "))
            found = next((v for v in vectors if abs(v.length - target) < 1e-6), None)
            print(found.info() if found else "❌ Не знайдено.")
        elif choice == "5":
            if not vectors:
                print("⚠️ Додайте вектори спочатку.")
                continue
            tree = BinaryTree[Vector]()
            for v in vectors:
                tree.insert(v)
            print("\n🌳 Inorder обхід дерева:")
            for v in tree:
                print(v.info())
        elif choice == "6":
            print("👋 Завершення роботи.")
            break
        else:
            print("❌ Невірний вибір!")

if __name__ == "__main__":
    main()
