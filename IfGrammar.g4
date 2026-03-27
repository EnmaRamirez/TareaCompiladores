grammar IfGrammar;

// ===== PARSER (Reglas de Sintaxis) =====
prog: stat* EOF ;

stat
    : assignment

    | ifStatement
    | LBRACE stat* RBRACE
    ;

ifStatement
    : IF LPAREN expr RPAREN stat (elseIfStatement)* (elseStatement)?
    ;

elseIfStatement
    : ELSE IF LPAREN expr RPAREN stat
    ;

elseStatement
    : ELSE stat
    ;

assignment
    : ID ASSIGN expr SEMI
    ;

expr
    : LPAREN expr RPAREN                          # Parentesis

    | expr (MUL | DIV) expr                       # Multiplicacion
    | expr (ADD | SUB) expr                       # Suma
    | expr (EQ | NEQ | LT | LTE | GT | GTE) expr  # Comparacion
    | expr AND expr                               # Y_logico

    | expr OR expr                                # O_logico
    | INT                                         # Numero
    | ID                                          # Identificador
    ;

// ===== LEXER (Tokens / Vocabulario) =====

// Definir los tokens ANTES de usarlos para evitar "implicit definition"
IF      : 'if';
ELSE    : 'else';
LPAREN  : '(';
RPAREN  : ')';
LBRACE  : '{';
RBRACE  : '}';
SEMI    : ';';
ASSIGN  : '=';
AND     : '&&';
OR      : '||';
EQ      : '==';
NEQ     : '!=';
LT      : '<';
LTE     : '<=';
GT      : '>';
GTE     : '>=';
ADD     : '+';
SUB     : '-';
MUL     : '*';
DIV     : '/';

ID      : [a-zA-Z_][a-zA-Z0-9_]* ; 
INT     : [0-9]+ ;

// Separamos los comentarios en dos reglas para evitar el error 133
BLOCK_COMMENT : '/*' .*? '*/' -> skip ;
LINE_COMMENT  : '//' ~[\r\n]* -> skip ;

WS      : [ \t\r\n]+ -> skip ;
