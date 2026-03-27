# Generated from IfGrammar.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .IfGrammarParser import IfGrammarParser
else:
    from IfGrammarParser import IfGrammarParser

# This class defines a complete listener for a parse tree produced by IfGrammarParser.
class IfGrammarListener(ParseTreeListener):

    # Enter a parse tree produced by IfGrammarParser#prog.
    def enterProg(self, ctx:IfGrammarParser.ProgContext):
        pass

    # Exit a parse tree produced by IfGrammarParser#prog.
    def exitProg(self, ctx:IfGrammarParser.ProgContext):
        pass


    # Enter a parse tree produced by IfGrammarParser#stat.
    def enterStat(self, ctx:IfGrammarParser.StatContext):
        pass

    # Exit a parse tree produced by IfGrammarParser#stat.
    def exitStat(self, ctx:IfGrammarParser.StatContext):
        pass


    # Enter a parse tree produced by IfGrammarParser#ifStatement.
    def enterIfStatement(self, ctx:IfGrammarParser.IfStatementContext):
        pass

    # Exit a parse tree produced by IfGrammarParser#ifStatement.
    def exitIfStatement(self, ctx:IfGrammarParser.IfStatementContext):
        pass


    # Enter a parse tree produced by IfGrammarParser#elseIfStatement.
    def enterElseIfStatement(self, ctx:IfGrammarParser.ElseIfStatementContext):
        pass

    # Exit a parse tree produced by IfGrammarParser#elseIfStatement.
    def exitElseIfStatement(self, ctx:IfGrammarParser.ElseIfStatementContext):
        pass


    # Enter a parse tree produced by IfGrammarParser#elseStatement.
    def enterElseStatement(self, ctx:IfGrammarParser.ElseStatementContext):
        pass

    # Exit a parse tree produced by IfGrammarParser#elseStatement.
    def exitElseStatement(self, ctx:IfGrammarParser.ElseStatementContext):
        pass


    # Enter a parse tree produced by IfGrammarParser#assignment.
    def enterAssignment(self, ctx:IfGrammarParser.AssignmentContext):
        pass

    # Exit a parse tree produced by IfGrammarParser#assignment.
    def exitAssignment(self, ctx:IfGrammarParser.AssignmentContext):
        pass


    # Enter a parse tree produced by IfGrammarParser#Numero.
    def enterNumero(self, ctx:IfGrammarParser.NumeroContext):
        pass

    # Exit a parse tree produced by IfGrammarParser#Numero.
    def exitNumero(self, ctx:IfGrammarParser.NumeroContext):
        pass


    # Enter a parse tree produced by IfGrammarParser#Suma.
    def enterSuma(self, ctx:IfGrammarParser.SumaContext):
        pass

    # Exit a parse tree produced by IfGrammarParser#Suma.
    def exitSuma(self, ctx:IfGrammarParser.SumaContext):
        pass


    # Enter a parse tree produced by IfGrammarParser#Comparacion.
    def enterComparacion(self, ctx:IfGrammarParser.ComparacionContext):
        pass

    # Exit a parse tree produced by IfGrammarParser#Comparacion.
    def exitComparacion(self, ctx:IfGrammarParser.ComparacionContext):
        pass


    # Enter a parse tree produced by IfGrammarParser#O_logico.
    def enterO_logico(self, ctx:IfGrammarParser.O_logicoContext):
        pass

    # Exit a parse tree produced by IfGrammarParser#O_logico.
    def exitO_logico(self, ctx:IfGrammarParser.O_logicoContext):
        pass


    # Enter a parse tree produced by IfGrammarParser#Parentesis.
    def enterParentesis(self, ctx:IfGrammarParser.ParentesisContext):
        pass

    # Exit a parse tree produced by IfGrammarParser#Parentesis.
    def exitParentesis(self, ctx:IfGrammarParser.ParentesisContext):
        pass


    # Enter a parse tree produced by IfGrammarParser#Y_logico.
    def enterY_logico(self, ctx:IfGrammarParser.Y_logicoContext):
        pass

    # Exit a parse tree produced by IfGrammarParser#Y_logico.
    def exitY_logico(self, ctx:IfGrammarParser.Y_logicoContext):
        pass


    # Enter a parse tree produced by IfGrammarParser#Multiplicacion.
    def enterMultiplicacion(self, ctx:IfGrammarParser.MultiplicacionContext):
        pass

    # Exit a parse tree produced by IfGrammarParser#Multiplicacion.
    def exitMultiplicacion(self, ctx:IfGrammarParser.MultiplicacionContext):
        pass


    # Enter a parse tree produced by IfGrammarParser#Identificador.
    def enterIdentificador(self, ctx:IfGrammarParser.IdentificadorContext):
        pass

    # Exit a parse tree produced by IfGrammarParser#Identificador.
    def exitIdentificador(self, ctx:IfGrammarParser.IdentificadorContext):
        pass



del IfGrammarParser