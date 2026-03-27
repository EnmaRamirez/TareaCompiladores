# Generated from IfGrammar.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .IfGrammarParser import IfGrammarParser
else:
    from IfGrammarParser import IfGrammarParser

# This class defines a complete generic visitor for a parse tree produced by IfGrammarParser.

class IfGrammarVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by IfGrammarParser#prog.
    def visitProg(self, ctx:IfGrammarParser.ProgContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by IfGrammarParser#stat.
    def visitStat(self, ctx:IfGrammarParser.StatContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by IfGrammarParser#ifStatement.
    def visitIfStatement(self, ctx:IfGrammarParser.IfStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by IfGrammarParser#elseIfStatement.
    def visitElseIfStatement(self, ctx:IfGrammarParser.ElseIfStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by IfGrammarParser#elseStatement.
    def visitElseStatement(self, ctx:IfGrammarParser.ElseStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by IfGrammarParser#assignment.
    def visitAssignment(self, ctx:IfGrammarParser.AssignmentContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by IfGrammarParser#Numero.
    def visitNumero(self, ctx:IfGrammarParser.NumeroContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by IfGrammarParser#Suma.
    def visitSuma(self, ctx:IfGrammarParser.SumaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by IfGrammarParser#Comparacion.
    def visitComparacion(self, ctx:IfGrammarParser.ComparacionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by IfGrammarParser#O_logico.
    def visitO_logico(self, ctx:IfGrammarParser.O_logicoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by IfGrammarParser#Parentesis.
    def visitParentesis(self, ctx:IfGrammarParser.ParentesisContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by IfGrammarParser#Y_logico.
    def visitY_logico(self, ctx:IfGrammarParser.Y_logicoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by IfGrammarParser#Multiplicacion.
    def visitMultiplicacion(self, ctx:IfGrammarParser.MultiplicacionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by IfGrammarParser#Identificador.
    def visitIdentificador(self, ctx:IfGrammarParser.IdentificadorContext):
        return self.visitChildren(ctx)



del IfGrammarParser