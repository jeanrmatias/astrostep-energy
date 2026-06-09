class AstroStepEnergy:
    def __init__(self):
        self.astronauts = {}
        self.gravity_map = {'Lua': 1.62, 'Marte': 3.71}
        self.battery_capacity = 5000  # Joules
        self.piezo_efficiency = 0.01

    def register(self):
        """Registers a new astronaut in the system."""
        try:
            user_id = input("Digite o ID do astronauta: ")
            name = input("Digite o nome do astronauta: ")
            self.astronauts[user_id] = {'name': name, 'mass': 0}
            print(f"Astronauta {name} cadastrado/a com sucesso!")
        except Exception as e:
            print(f"Erro ao cadastrar: {e}")

    def login(self):
        """Authenticates an astronaut and initiates the energy calculation flow."""
        user_id = input("Digite o ID para login: ")
        if user_id not in self.astronauts:
            print("ID não encontrado.")
            return

        try:
            mass = float(input("Digite sua massa (kg): "))
            print("Selecione o local: 1 - Lua, 2 - Marte")
            choice = input("Opção: ")
            location = 'Lua' if choice == '1' else 'Marte'
            gravity = self.gravity_map.get(location, 1.62)

            steps = int(input("Digite a quantidade de passos dados: "))

            # Calculation: Force = mass * gravity; Energy = Force * efficiency * steps
            energy_generated = (mass * gravity) * self.piezo_efficiency * steps
            battery_gain = (energy_generated / self.battery_capacity) * 100

            print(f"\n--- Resumo AstroStep ---")
            print(f"Local: {location}")
            print(f"Energia Gerada: {energy_generated:.2f} Joules")
            print(f"Ganho em Autonomia: {battery_gain:.2f}%")
        except ValueError:
            print("Erro: Entrada inválida. Por favor, insira números para massa e passos.")

    def run(self):
        """Main menu loop."""
        while True:
            print("\n--- AstroStep Energy ---")
            print("1. Cadastrar Astronauta")
            print("2. Login")
            print("3. Sair")
            option = input("Escolha uma opção: ")

            if option == '1':
                self.register()
            elif option == '2':
                self.login()
            elif option == '3':
                break
            else:
                print("Opção inválida.")


if __name__ == '__main__':
    app = AstroStepEnergy()
    app.run()