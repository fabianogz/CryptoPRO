"""
CryptoPro - Sistema de Criptografia
https://github.com/fabianogz
"""
import sys
import os

def main():
    try:
        if sys.platform == 'win32':
            import locale
            try:
                locale.setlocale(locale.LC_ALL, 'Portuguese_Brazil.UTF-8')
            except:
                pass 
        from crypto_gui import ModernCryptoGUI
        app = ModernCryptoGUI()
        app.run()
    except ImportError as e:
        print(f"❌ Erro: Dependências não encontradas - {e}")
        print("📦 Instale: pip install cryptography tkinterdnd2 pillow")
        input("Pressione Enter para sair...")
    except Exception as e:
        print(f"❌ Erro inesperado: {e}")
        input("Pressione Enter para sair...")

if __name__ == "__main__":
    main()