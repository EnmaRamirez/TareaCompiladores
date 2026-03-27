// Generated from c:/Users/enma2/OneDrive/Escritorio/Practica con python/GramaticaANTLR/IfGrammar.g4 by ANTLR 4.13.1
import org.antlr.v4.runtime.tree.ParseTreeListener;

/**
 * This interface defines a complete listener for a parse tree produced by
 * {@link IfGrammarParser}.
 */
public interface IfGrammarListener extends ParseTreeListener {
	/**
	 * Enter a parse tree produced by {@link IfGrammarParser#prog}.
	 * @param ctx the parse tree
	 */
	void enterProg(IfGrammarParser.ProgContext ctx);
	/**
	 * Exit a parse tree produced by {@link IfGrammarParser#prog}.
	 * @param ctx the parse tree
	 */
	void exitProg(IfGrammarParser.ProgContext ctx);
	/**
	 * Enter a parse tree produced by {@link IfGrammarParser#stat}.
	 * @param ctx the parse tree
	 */
	void enterStat(IfGrammarParser.StatContext ctx);
	/**
	 * Exit a parse tree produced by {@link IfGrammarParser#stat}.
	 * @param ctx the parse tree
	 */
	void exitStat(IfGrammarParser.StatContext ctx);
	/**
	 * Enter a parse tree produced by {@link IfGrammarParser#ifStatement}.
	 * @param ctx the parse tree
	 */
	void enterIfStatement(IfGrammarParser.IfStatementContext ctx);
	/**
	 * Exit a parse tree produced by {@link IfGrammarParser#ifStatement}.
	 * @param ctx the parse tree
	 */
	void exitIfStatement(IfGrammarParser.IfStatementContext ctx);
	/**
	 * Enter a parse tree produced by {@link IfGrammarParser#elseIfStatement}.
	 * @param ctx the parse tree
	 */
	void enterElseIfStatement(IfGrammarParser.ElseIfStatementContext ctx);
	/**
	 * Exit a parse tree produced by {@link IfGrammarParser#elseIfStatement}.
	 * @param ctx the parse tree
	 */
	void exitElseIfStatement(IfGrammarParser.ElseIfStatementContext ctx);
	/**
	 * Enter a parse tree produced by {@link IfGrammarParser#elseStatement}.
	 * @param ctx the parse tree
	 */
	void enterElseStatement(IfGrammarParser.ElseStatementContext ctx);
	/**
	 * Exit a parse tree produced by {@link IfGrammarParser#elseStatement}.
	 * @param ctx the parse tree
	 */
	void exitElseStatement(IfGrammarParser.ElseStatementContext ctx);
	/**
	 * Enter a parse tree produced by {@link IfGrammarParser#assignment}.
	 * @param ctx the parse tree
	 */
	void enterAssignment(IfGrammarParser.AssignmentContext ctx);
	/**
	 * Exit a parse tree produced by {@link IfGrammarParser#assignment}.
	 * @param ctx the parse tree
	 */
	void exitAssignment(IfGrammarParser.AssignmentContext ctx);
	/**
	 * Enter a parse tree produced by {@link IfGrammarParser#expr}.
	 * @param ctx the parse tree
	 */
	void enterExpr(IfGrammarParser.ExprContext ctx);
	/**
	 * Exit a parse tree produced by {@link IfGrammarParser#expr}.
	 * @param ctx the parse tree
	 */
	void exitExpr(IfGrammarParser.ExprContext ctx);
}