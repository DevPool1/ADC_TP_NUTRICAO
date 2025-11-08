"""
Aplicação de Nutrição - Ponto de entrada principal.
"""
from menuUser import MenuUser
import sys

def main():
    """Função principal da aplicação."""
    menu = MenuUser()
    try:
        menu.run()
    except KeyboardInterrupt:
        print("\nSaindo...")
    except Exception as e:
        print(f"\nErro inesperado: {e}", file=sys.stderr)
    finally:
        try:
            menu.db.close()
        except Exception:
            pass

if __name__ == "__main__":
    main()