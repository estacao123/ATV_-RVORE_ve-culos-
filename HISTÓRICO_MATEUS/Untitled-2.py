class Node:
    def __init__(self, value):
        self.content = value
        self.left = None
        self.right = None


class Tree:
    def __init__(self):
        self.root = None

    def add(self, plate, root=None):
        if self.root is None:
            self.root = Node(plate)
            return

        if root is None:
            root = self.root

        if plate > root.content:
            if root.right is None:
                root.right = Node(plate)
            else:
                self.add(plate, root.right)
        else:
            if root.left is None:
                root.left = Node(plate)
            else:
                self.add(plate, root.left)

    def search(self, plate, root=None):
        if root is None:
            root = self.root

        if root is None:
            return None

        if plate == root.content:
            return root

        if plate < root.content:
            if root.left:
                return self.search(plate, root.left)
        else:
            if root.right:
                return self.search(plate, root.right)

        return None

    def find_min(self, node):
        current = node
        while current.left:
            current = current.left
        return current

    def remove(self, root, plate):
        if root is None:
            return root

        if plate < root.content:
            root.left = self.remove(root.left, plate)

        elif plate > root.content:
            root.right = self.remove(root.right, plate)

        else:
            if root.left is None and root.right is None:
                return None

            if root.left is None:
                return root.right

            if root.right is None:
                return root.left

            temp = self.find_min(root.right)
            root.content = temp.content
            root.right = self.remove(root.right, temp.content)

        return root

    def in_order(self, root=None):
        if root is None:
            root = self.root

        if root:
            if root.left:
                self.in_order(root.left)

            print(root.content)

            if root.right:
                self.in_order(root.right)

    def pre_order(self, root=None):
        if root is None:
            root = self.root

        if root:
            print(root.content)

            if root.left:
                self.pre_order(root.left)

            if root.right:
                self.pre_order(root.right)

    def post_order(self, root=None):
        if root is None:
            root = self.root

        if root:
            if root.left:
                self.post_order(root.left)

            if root.right:
                self.post_order(root.right)

            print(root.content)


tree = Tree()

while True:
    print("\n===== WORKSHOP SYSTEM =====")
    print("1 - Cadastrar veículo")
    print("2 - Buscar veículo")
    print("3 - Remover veículo")
    print("4 - Listar veículos em ordem")
    print("5 - Pré-ordem")
    print("6 - Pós-ordem")
    print("0 - Sair")

    option = input("Escolha: ")

    if option == "1":
        plate = input("Digite a placa: ").upper()
        tree.add(plate)
        print("Veículo cadastrado.")

    elif option == "2":
        plate = input("Digite a placa: ").upper()
        result = tree.search(plate)

        if result:
            print("Veículo encontrado:", result.content)
        else:
            print("Veículo não encontrado.")

    elif option == "3":
        plate = input("Digite a placa para remover: ").upper()
        tree.root = tree.remove(tree.root, plate)
        print("Remoção realizada.")

    elif option == "4":
        print("\nVeículos em ordem:")
        tree.in_order()

    elif option == "5":
        print("\nPré-ordem:")
        tree.pre_order()

    elif option == "6":
        print("\nPós-ordem:")
        tree.post_order()

    elif option == "0":
        print("Programa encerrado.")
        break

    else:
        print("Opção inválida.")