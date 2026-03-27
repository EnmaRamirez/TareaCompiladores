import sys
from antlr4 import *
from output.IfGrammarLexer import IfGrammarLexer
from output.IfGrammarParser import IfGrammarParser

def test_grammar(filename):
    # 1. Cargar el archivo de prueba
    try:
        inp = FileStream(filename, encoding='utf-8')
    except FileNotFoundError:
        print(f"❌ Error: El archivo '{filename}' no existe.")
        return

    lexer = IfGrammarLexer(inp)
    stream = CommonTokenStream(lexer)
    parser = IfGrammarParser(stream)
    
    # 2. Ejecutar el análisis (regla principal 'prog')
    tree = parser.prog()
    
    # 3. Mostrar el Árbol de Análisis
    print("\n--- Árbol de Análisis ---")
    print(tree.toStringTree(recog=parser))
    
    # 4. Verificar errores sintácticos
    if parser.getNumberOfSyntaxErrors() == 0:
        print("\n✅ ¡Sintaxis válida!")
    else:
        print(f"\n❌ Se encontraron {parser.getNumberOfSyntaxErrors()} errores de sintaxis.")

    # 5. Listado de LEXEMA -> TOKEN (Corregido)
    print("\nLEXEMA         ->  TIPO (NOMBRE)")
    print("---------------------------------")
    
    # Reiniciar lexer para listar tokens
    lexer.reset()
    
    # Obtener nombres de tokens de forma segura desde el Lexer
    symbolic_names = lexer.symbolicNames
    
    for t in lexer.getAllTokens():
        # t.type es el número, buscamos su nombre en la lista symbolic_names
        if t.type < len(symbolic_names) and symbolic_names[t.type]:
            name = symbolic_names[t.type]
        else:
            name = f"Token_{t.type}"
            
        print(f"{t.text!r:14} ->  {t.type} ({name})")

if __name__ == "__main__":
    # Usa 'prueva.txt' por defecto si no pasas un argumento
    file = sys.argv[1] if len(sys.argv) > 1 else "prueva.txt"
    test_grammar(file)
