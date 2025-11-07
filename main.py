"""
Aplicação de Nutrição - Ponto de entrada principal.
"""
from menuUser import MenuUser


def main():
    """Função principal da aplicação."""
    print("=" * 50)
    print("  APLICAÇÃO DE NUTRIÇÃO v1.0")
    print("=" * 50)
    print()

    menu = MenuUser()
    try:
        menu.run()
    except KeyboardInterrupt:
        print("\nSaindo...")
    except Exception as e:
        print(f"\nErro inesperado: {e}")


if __name__ == "__main__":
    main()