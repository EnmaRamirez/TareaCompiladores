# Generated from IfGrammar.g4 by ANTLR 4.13.2
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,25,93,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,1,0,5,0,16,8,0,10,0,12,0,19,9,0,1,0,1,0,1,1,1,1,1,1,1,1,5,1,27,
        8,1,10,1,12,1,30,9,1,1,1,3,1,33,8,1,1,2,1,2,1,2,1,2,1,2,1,2,5,2,
        41,8,2,10,2,12,2,44,9,2,1,2,3,2,47,8,2,1,3,1,3,1,3,1,3,1,3,1,3,1,
        3,1,4,1,4,1,4,1,5,1,5,1,5,1,5,1,5,1,6,1,6,1,6,1,6,1,6,1,6,1,6,3,
        6,71,8,6,1,6,1,6,1,6,1,6,1,6,1,6,1,6,1,6,1,6,1,6,1,6,1,6,1,6,1,6,
        1,6,5,6,88,8,6,10,6,12,6,91,9,6,1,6,0,1,12,7,0,2,4,6,8,10,12,0,3,
        1,0,19,20,1,0,17,18,1,0,11,16,98,0,17,1,0,0,0,2,32,1,0,0,0,4,34,
        1,0,0,0,6,48,1,0,0,0,8,55,1,0,0,0,10,58,1,0,0,0,12,70,1,0,0,0,14,
        16,3,2,1,0,15,14,1,0,0,0,16,19,1,0,0,0,17,15,1,0,0,0,17,18,1,0,0,
        0,18,20,1,0,0,0,19,17,1,0,0,0,20,21,5,0,0,1,21,1,1,0,0,0,22,33,3,
        10,5,0,23,33,3,4,2,0,24,28,5,5,0,0,25,27,3,2,1,0,26,25,1,0,0,0,27,
        30,1,0,0,0,28,26,1,0,0,0,28,29,1,0,0,0,29,31,1,0,0,0,30,28,1,0,0,
        0,31,33,5,6,0,0,32,22,1,0,0,0,32,23,1,0,0,0,32,24,1,0,0,0,33,3,1,
        0,0,0,34,35,5,1,0,0,35,36,5,3,0,0,36,37,3,12,6,0,37,38,5,4,0,0,38,
        42,3,2,1,0,39,41,3,6,3,0,40,39,1,0,0,0,41,44,1,0,0,0,42,40,1,0,0,
        0,42,43,1,0,0,0,43,46,1,0,0,0,44,42,1,0,0,0,45,47,3,8,4,0,46,45,
        1,0,0,0,46,47,1,0,0,0,47,5,1,0,0,0,48,49,5,2,0,0,49,50,5,1,0,0,50,
        51,5,3,0,0,51,52,3,12,6,0,52,53,5,4,0,0,53,54,3,2,1,0,54,7,1,0,0,
        0,55,56,5,2,0,0,56,57,3,2,1,0,57,9,1,0,0,0,58,59,5,21,0,0,59,60,
        5,8,0,0,60,61,3,12,6,0,61,62,5,7,0,0,62,11,1,0,0,0,63,64,6,6,-1,
        0,64,65,5,3,0,0,65,66,3,12,6,0,66,67,5,4,0,0,67,71,1,0,0,0,68,71,
        5,22,0,0,69,71,5,21,0,0,70,63,1,0,0,0,70,68,1,0,0,0,70,69,1,0,0,
        0,71,89,1,0,0,0,72,73,10,7,0,0,73,74,7,0,0,0,74,88,3,12,6,8,75,76,
        10,6,0,0,76,77,7,1,0,0,77,88,3,12,6,7,78,79,10,5,0,0,79,80,7,2,0,
        0,80,88,3,12,6,6,81,82,10,4,0,0,82,83,5,9,0,0,83,88,3,12,6,5,84,
        85,10,3,0,0,85,86,5,10,0,0,86,88,3,12,6,4,87,72,1,0,0,0,87,75,1,
        0,0,0,87,78,1,0,0,0,87,81,1,0,0,0,87,84,1,0,0,0,88,91,1,0,0,0,89,
        87,1,0,0,0,89,90,1,0,0,0,90,13,1,0,0,0,91,89,1,0,0,0,8,17,28,32,
        42,46,70,87,89
    ]

class IfGrammarParser ( Parser ):

    grammarFileName = "IfGrammar.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'if'", "'else'", "'('", "')'", "'{'", 
                     "'}'", "';'", "'='", "'&&'", "'||'", "'=='", "'!='", 
                     "'<'", "'<='", "'>'", "'>='", "'+'", "'-'", "'*'", 
                     "'/'" ]

    symbolicNames = [ "<INVALID>", "IF", "ELSE", "LPAREN", "RPAREN", "LBRACE", 
                      "RBRACE", "SEMI", "ASSIGN", "AND", "OR", "EQ", "NEQ", 
                      "LT", "LTE", "GT", "GTE", "ADD", "SUB", "MUL", "DIV", 
                      "ID", "INT", "BLOCK_COMMENT", "LINE_COMMENT", "WS" ]

    RULE_prog = 0
    RULE_stat = 1
    RULE_ifStatement = 2
    RULE_elseIfStatement = 3
    RULE_elseStatement = 4
    RULE_assignment = 5
    RULE_expr = 6

    ruleNames =  [ "prog", "stat", "ifStatement", "elseIfStatement", "elseStatement", 
                   "assignment", "expr" ]

    EOF = Token.EOF
    IF=1
    ELSE=2
    LPAREN=3
    RPAREN=4
    LBRACE=5
    RBRACE=6
    SEMI=7
    ASSIGN=8
    AND=9
    OR=10
    EQ=11
    NEQ=12
    LT=13
    LTE=14
    GT=15
    GTE=16
    ADD=17
    SUB=18
    MUL=19
    DIV=20
    ID=21
    INT=22
    BLOCK_COMMENT=23
    LINE_COMMENT=24
    WS=25

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class ProgContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def EOF(self):
            return self.getToken(IfGrammarParser.EOF, 0)

        def stat(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(IfGrammarParser.StatContext)
            else:
                return self.getTypedRuleContext(IfGrammarParser.StatContext,i)


        def getRuleIndex(self):
            return IfGrammarParser.RULE_prog

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterProg" ):
                listener.enterProg(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitProg" ):
                listener.exitProg(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitProg" ):
                return visitor.visitProg(self)
            else:
                return visitor.visitChildren(self)




    def prog(self):

        localctx = IfGrammarParser.ProgContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_prog)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 17
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 2097186) != 0):
                self.state = 14
                self.stat()
                self.state = 19
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 20
            self.match(IfGrammarParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class StatContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def assignment(self):
            return self.getTypedRuleContext(IfGrammarParser.AssignmentContext,0)


        def ifStatement(self):
            return self.getTypedRuleContext(IfGrammarParser.IfStatementContext,0)


        def LBRACE(self):
            return self.getToken(IfGrammarParser.LBRACE, 0)

        def RBRACE(self):
            return self.getToken(IfGrammarParser.RBRACE, 0)

        def stat(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(IfGrammarParser.StatContext)
            else:
                return self.getTypedRuleContext(IfGrammarParser.StatContext,i)


        def getRuleIndex(self):
            return IfGrammarParser.RULE_stat

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterStat" ):
                listener.enterStat(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitStat" ):
                listener.exitStat(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStat" ):
                return visitor.visitStat(self)
            else:
                return visitor.visitChildren(self)




    def stat(self):

        localctx = IfGrammarParser.StatContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_stat)
        self._la = 0 # Token type
        try:
            self.state = 32
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [21]:
                self.enterOuterAlt(localctx, 1)
                self.state = 22
                self.assignment()
                pass
            elif token in [1]:
                self.enterOuterAlt(localctx, 2)
                self.state = 23
                self.ifStatement()
                pass
            elif token in [5]:
                self.enterOuterAlt(localctx, 3)
                self.state = 24
                self.match(IfGrammarParser.LBRACE)
                self.state = 28
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while (((_la) & ~0x3f) == 0 and ((1 << _la) & 2097186) != 0):
                    self.state = 25
                    self.stat()
                    self.state = 30
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                self.state = 31
                self.match(IfGrammarParser.RBRACE)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class IfStatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def IF(self):
            return self.getToken(IfGrammarParser.IF, 0)

        def LPAREN(self):
            return self.getToken(IfGrammarParser.LPAREN, 0)

        def expr(self):
            return self.getTypedRuleContext(IfGrammarParser.ExprContext,0)


        def RPAREN(self):
            return self.getToken(IfGrammarParser.RPAREN, 0)

        def stat(self):
            return self.getTypedRuleContext(IfGrammarParser.StatContext,0)


        def elseIfStatement(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(IfGrammarParser.ElseIfStatementContext)
            else:
                return self.getTypedRuleContext(IfGrammarParser.ElseIfStatementContext,i)


        def elseStatement(self):
            return self.getTypedRuleContext(IfGrammarParser.ElseStatementContext,0)


        def getRuleIndex(self):
            return IfGrammarParser.RULE_ifStatement

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterIfStatement" ):
                listener.enterIfStatement(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitIfStatement" ):
                listener.exitIfStatement(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIfStatement" ):
                return visitor.visitIfStatement(self)
            else:
                return visitor.visitChildren(self)




    def ifStatement(self):

        localctx = IfGrammarParser.IfStatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_ifStatement)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 34
            self.match(IfGrammarParser.IF)
            self.state = 35
            self.match(IfGrammarParser.LPAREN)
            self.state = 36
            self.expr(0)
            self.state = 37
            self.match(IfGrammarParser.RPAREN)
            self.state = 38
            self.stat()
            self.state = 42
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,3,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    self.state = 39
                    self.elseIfStatement() 
                self.state = 44
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,3,self._ctx)

            self.state = 46
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,4,self._ctx)
            if la_ == 1:
                self.state = 45
                self.elseStatement()


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ElseIfStatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ELSE(self):
            return self.getToken(IfGrammarParser.ELSE, 0)

        def IF(self):
            return self.getToken(IfGrammarParser.IF, 0)

        def LPAREN(self):
            return self.getToken(IfGrammarParser.LPAREN, 0)

        def expr(self):
            return self.getTypedRuleContext(IfGrammarParser.ExprContext,0)


        def RPAREN(self):
            return self.getToken(IfGrammarParser.RPAREN, 0)

        def stat(self):
            return self.getTypedRuleContext(IfGrammarParser.StatContext,0)


        def getRuleIndex(self):
            return IfGrammarParser.RULE_elseIfStatement

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterElseIfStatement" ):
                listener.enterElseIfStatement(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitElseIfStatement" ):
                listener.exitElseIfStatement(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitElseIfStatement" ):
                return visitor.visitElseIfStatement(self)
            else:
                return visitor.visitChildren(self)




    def elseIfStatement(self):

        localctx = IfGrammarParser.ElseIfStatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_elseIfStatement)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 48
            self.match(IfGrammarParser.ELSE)
            self.state = 49
            self.match(IfGrammarParser.IF)
            self.state = 50
            self.match(IfGrammarParser.LPAREN)
            self.state = 51
            self.expr(0)
            self.state = 52
            self.match(IfGrammarParser.RPAREN)
            self.state = 53
            self.stat()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ElseStatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ELSE(self):
            return self.getToken(IfGrammarParser.ELSE, 0)

        def stat(self):
            return self.getTypedRuleContext(IfGrammarParser.StatContext,0)


        def getRuleIndex(self):
            return IfGrammarParser.RULE_elseStatement

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterElseStatement" ):
                listener.enterElseStatement(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitElseStatement" ):
                listener.exitElseStatement(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitElseStatement" ):
                return visitor.visitElseStatement(self)
            else:
                return visitor.visitChildren(self)




    def elseStatement(self):

        localctx = IfGrammarParser.ElseStatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_elseStatement)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 55
            self.match(IfGrammarParser.ELSE)
            self.state = 56
            self.stat()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AssignmentContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(IfGrammarParser.ID, 0)

        def ASSIGN(self):
            return self.getToken(IfGrammarParser.ASSIGN, 0)

        def expr(self):
            return self.getTypedRuleContext(IfGrammarParser.ExprContext,0)


        def SEMI(self):
            return self.getToken(IfGrammarParser.SEMI, 0)

        def getRuleIndex(self):
            return IfGrammarParser.RULE_assignment

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAssignment" ):
                listener.enterAssignment(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAssignment" ):
                listener.exitAssignment(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAssignment" ):
                return visitor.visitAssignment(self)
            else:
                return visitor.visitChildren(self)




    def assignment(self):

        localctx = IfGrammarParser.AssignmentContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_assignment)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 58
            self.match(IfGrammarParser.ID)
            self.state = 59
            self.match(IfGrammarParser.ASSIGN)
            self.state = 60
            self.expr(0)
            self.state = 61
            self.match(IfGrammarParser.SEMI)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return IfGrammarParser.RULE_expr

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)


    class NumeroContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a IfGrammarParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def INT(self):
            return self.getToken(IfGrammarParser.INT, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterNumero" ):
                listener.enterNumero(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitNumero" ):
                listener.exitNumero(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitNumero" ):
                return visitor.visitNumero(self)
            else:
                return visitor.visitChildren(self)


    class SumaContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a IfGrammarParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(IfGrammarParser.ExprContext)
            else:
                return self.getTypedRuleContext(IfGrammarParser.ExprContext,i)

        def ADD(self):
            return self.getToken(IfGrammarParser.ADD, 0)
        def SUB(self):
            return self.getToken(IfGrammarParser.SUB, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterSuma" ):
                listener.enterSuma(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitSuma" ):
                listener.exitSuma(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSuma" ):
                return visitor.visitSuma(self)
            else:
                return visitor.visitChildren(self)


    class ComparacionContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a IfGrammarParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(IfGrammarParser.ExprContext)
            else:
                return self.getTypedRuleContext(IfGrammarParser.ExprContext,i)

        def EQ(self):
            return self.getToken(IfGrammarParser.EQ, 0)
        def NEQ(self):
            return self.getToken(IfGrammarParser.NEQ, 0)
        def LT(self):
            return self.getToken(IfGrammarParser.LT, 0)
        def LTE(self):
            return self.getToken(IfGrammarParser.LTE, 0)
        def GT(self):
            return self.getToken(IfGrammarParser.GT, 0)
        def GTE(self):
            return self.getToken(IfGrammarParser.GTE, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterComparacion" ):
                listener.enterComparacion(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitComparacion" ):
                listener.exitComparacion(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitComparacion" ):
                return visitor.visitComparacion(self)
            else:
                return visitor.visitChildren(self)


    class O_logicoContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a IfGrammarParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(IfGrammarParser.ExprContext)
            else:
                return self.getTypedRuleContext(IfGrammarParser.ExprContext,i)

        def OR(self):
            return self.getToken(IfGrammarParser.OR, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterO_logico" ):
                listener.enterO_logico(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitO_logico" ):
                listener.exitO_logico(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitO_logico" ):
                return visitor.visitO_logico(self)
            else:
                return visitor.visitChildren(self)


    class ParentesisContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a IfGrammarParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def LPAREN(self):
            return self.getToken(IfGrammarParser.LPAREN, 0)
        def expr(self):
            return self.getTypedRuleContext(IfGrammarParser.ExprContext,0)

        def RPAREN(self):
            return self.getToken(IfGrammarParser.RPAREN, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterParentesis" ):
                listener.enterParentesis(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitParentesis" ):
                listener.exitParentesis(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitParentesis" ):
                return visitor.visitParentesis(self)
            else:
                return visitor.visitChildren(self)


    class Y_logicoContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a IfGrammarParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(IfGrammarParser.ExprContext)
            else:
                return self.getTypedRuleContext(IfGrammarParser.ExprContext,i)

        def AND(self):
            return self.getToken(IfGrammarParser.AND, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterY_logico" ):
                listener.enterY_logico(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitY_logico" ):
                listener.exitY_logico(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitY_logico" ):
                return visitor.visitY_logico(self)
            else:
                return visitor.visitChildren(self)


    class MultiplicacionContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a IfGrammarParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(IfGrammarParser.ExprContext)
            else:
                return self.getTypedRuleContext(IfGrammarParser.ExprContext,i)

        def MUL(self):
            return self.getToken(IfGrammarParser.MUL, 0)
        def DIV(self):
            return self.getToken(IfGrammarParser.DIV, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterMultiplicacion" ):
                listener.enterMultiplicacion(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitMultiplicacion" ):
                listener.exitMultiplicacion(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMultiplicacion" ):
                return visitor.visitMultiplicacion(self)
            else:
                return visitor.visitChildren(self)


    class IdentificadorContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a IfGrammarParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ID(self):
            return self.getToken(IfGrammarParser.ID, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterIdentificador" ):
                listener.enterIdentificador(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitIdentificador" ):
                listener.exitIdentificador(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIdentificador" ):
                return visitor.visitIdentificador(self)
            else:
                return visitor.visitChildren(self)



    def expr(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = IfGrammarParser.ExprContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 12
        self.enterRecursionRule(localctx, 12, self.RULE_expr, _p)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 70
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [3]:
                localctx = IfGrammarParser.ParentesisContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx

                self.state = 64
                self.match(IfGrammarParser.LPAREN)
                self.state = 65
                self.expr(0)
                self.state = 66
                self.match(IfGrammarParser.RPAREN)
                pass
            elif token in [22]:
                localctx = IfGrammarParser.NumeroContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 68
                self.match(IfGrammarParser.INT)
                pass
            elif token in [21]:
                localctx = IfGrammarParser.IdentificadorContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 69
                self.match(IfGrammarParser.ID)
                pass
            else:
                raise NoViableAltException(self)

            self._ctx.stop = self._input.LT(-1)
            self.state = 89
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,7,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    self.state = 87
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,6,self._ctx)
                    if la_ == 1:
                        localctx = IfGrammarParser.MultiplicacionContext(self, IfGrammarParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 72
                        if not self.precpred(self._ctx, 7):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 7)")
                        self.state = 73
                        _la = self._input.LA(1)
                        if not(_la==19 or _la==20):
                            self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 74
                        self.expr(8)
                        pass

                    elif la_ == 2:
                        localctx = IfGrammarParser.SumaContext(self, IfGrammarParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 75
                        if not self.precpred(self._ctx, 6):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 6)")
                        self.state = 76
                        _la = self._input.LA(1)
                        if not(_la==17 or _la==18):
                            self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 77
                        self.expr(7)
                        pass

                    elif la_ == 3:
                        localctx = IfGrammarParser.ComparacionContext(self, IfGrammarParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 78
                        if not self.precpred(self._ctx, 5):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 5)")
                        self.state = 79
                        _la = self._input.LA(1)
                        if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 129024) != 0)):
                            self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 80
                        self.expr(6)
                        pass

                    elif la_ == 4:
                        localctx = IfGrammarParser.Y_logicoContext(self, IfGrammarParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 81
                        if not self.precpred(self._ctx, 4):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 4)")
                        self.state = 82
                        self.match(IfGrammarParser.AND)
                        self.state = 83
                        self.expr(5)
                        pass

                    elif la_ == 5:
                        localctx = IfGrammarParser.O_logicoContext(self, IfGrammarParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 84
                        if not self.precpred(self._ctx, 3):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 3)")
                        self.state = 85
                        self.match(IfGrammarParser.OR)
                        self.state = 86
                        self.expr(4)
                        pass

             
                self.state = 91
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,7,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx



    def sempred(self, localctx:RuleContext, ruleIndex:int, predIndex:int):
        if self._predicates == None:
            self._predicates = dict()
        self._predicates[6] = self.expr_sempred
        pred = self._predicates.get(ruleIndex, None)
        if pred is None:
            raise Exception("No predicate with index:" + str(ruleIndex))
        else:
            return pred(localctx, predIndex)

    def expr_sempred(self, localctx:ExprContext, predIndex:int):
            if predIndex == 0:
                return self.precpred(self._ctx, 7)
         

            if predIndex == 1:
                return self.precpred(self._ctx, 6)
         

            if predIndex == 2:
                return self.precpred(self._ctx, 5)
         

            if predIndex == 3:
                return self.precpred(self._ctx, 4)
         

            if predIndex == 4:
                return self.precpred(self._ctx, 3)
         




