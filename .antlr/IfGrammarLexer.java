// Generated from c:/Users/enma2/OneDrive/Escritorio/Practica con python/GramaticaANTLR/IfGrammar.g4 by ANTLR 4.13.1
import org.antlr.v4.runtime.Lexer;
import org.antlr.v4.runtime.CharStream;
import org.antlr.v4.runtime.Token;
import org.antlr.v4.runtime.TokenStream;
import org.antlr.v4.runtime.*;
import org.antlr.v4.runtime.atn.*;
import org.antlr.v4.runtime.dfa.DFA;
import org.antlr.v4.runtime.misc.*;

@SuppressWarnings({"all", "warnings", "unchecked", "unused", "cast", "CheckReturnValue", "this-escape"})
public class IfGrammarLexer extends Lexer {
	static { RuntimeMetaData.checkVersion("4.13.1", RuntimeMetaData.VERSION); }

	protected static final DFA[] _decisionToDFA;
	protected static final PredictionContextCache _sharedContextCache =
		new PredictionContextCache();
	public static final int
		IF=1, ELSE=2, LPAREN=3, RPAREN=4, LBRACE=5, RBRACE=6, SEMI=7, ASSIGN=8, 
		AND=9, OR=10, EQ=11, NEQ=12, LT=13, LTE=14, GT=15, GTE=16, ADD=17, SUB=18, 
		MUL=19, DIV=20, ID=21, INT=22, BLOCK_COMMENT=23, LINE_COMMENT=24, WS=25;
	public static String[] channelNames = {
		"DEFAULT_TOKEN_CHANNEL", "HIDDEN"
	};

	public static String[] modeNames = {
		"DEFAULT_MODE"
	};

	private static String[] makeRuleNames() {
		return new String[] {
			"IF", "ELSE", "LPAREN", "RPAREN", "LBRACE", "RBRACE", "SEMI", "ASSIGN", 
			"AND", "OR", "EQ", "NEQ", "LT", "LTE", "GT", "GTE", "ADD", "SUB", "MUL", 
			"DIV", "ID", "INT", "BLOCK_COMMENT", "LINE_COMMENT", "WS"
		};
	}
	public static final String[] ruleNames = makeRuleNames();

	private static String[] makeLiteralNames() {
		return new String[] {
			null, "'if'", "'else'", "'('", "')'", "'{'", "'}'", "';'", "'='", "'&&'", 
			"'||'", "'=='", "'!='", "'<'", "'<='", "'>'", "'>='", "'+'", "'-'", "'*'", 
			"'/'"
		};
	}
	private static final String[] _LITERAL_NAMES = makeLiteralNames();
	private static String[] makeSymbolicNames() {
		return new String[] {
			null, "IF", "ELSE", "LPAREN", "RPAREN", "LBRACE", "RBRACE", "SEMI", "ASSIGN", 
			"AND", "OR", "EQ", "NEQ", "LT", "LTE", "GT", "GTE", "ADD", "SUB", "MUL", 
			"DIV", "ID", "INT", "BLOCK_COMMENT", "LINE_COMMENT", "WS"
		};
	}
	private static final String[] _SYMBOLIC_NAMES = makeSymbolicNames();
	public static final Vocabulary VOCABULARY = new VocabularyImpl(_LITERAL_NAMES, _SYMBOLIC_NAMES);

	/**
	 * @deprecated Use {@link #VOCABULARY} instead.
	 */
	@Deprecated
	public static final String[] tokenNames;
	static {
		tokenNames = new String[_SYMBOLIC_NAMES.length];
		for (int i = 0; i < tokenNames.length; i++) {
			tokenNames[i] = VOCABULARY.getLiteralName(i);
			if (tokenNames[i] == null) {
				tokenNames[i] = VOCABULARY.getSymbolicName(i);
			}

			if (tokenNames[i] == null) {
				tokenNames[i] = "<INVALID>";
			}
		}
	}

	@Override
	@Deprecated
	public String[] getTokenNames() {
		return tokenNames;
	}

	@Override

	public Vocabulary getVocabulary() {
		return VOCABULARY;
	}


	public IfGrammarLexer(CharStream input) {
		super(input);
		_interp = new LexerATNSimulator(this,_ATN,_decisionToDFA,_sharedContextCache);
	}

	@Override
	public String getGrammarFileName() { return "IfGrammar.g4"; }

	@Override
	public String[] getRuleNames() { return ruleNames; }

	@Override
	public String getSerializedATN() { return _serializedATN; }

	@Override
	public String[] getChannelNames() { return channelNames; }

	@Override
	public String[] getModeNames() { return modeNames; }

	@Override
	public ATN getATN() { return _ATN; }

	public static final String _serializedATN =
		"\u0004\u0000\u0019\u0091\u0006\uffff\uffff\u0002\u0000\u0007\u0000\u0002"+
		"\u0001\u0007\u0001\u0002\u0002\u0007\u0002\u0002\u0003\u0007\u0003\u0002"+
		"\u0004\u0007\u0004\u0002\u0005\u0007\u0005\u0002\u0006\u0007\u0006\u0002"+
		"\u0007\u0007\u0007\u0002\b\u0007\b\u0002\t\u0007\t\u0002\n\u0007\n\u0002"+
		"\u000b\u0007\u000b\u0002\f\u0007\f\u0002\r\u0007\r\u0002\u000e\u0007\u000e"+
		"\u0002\u000f\u0007\u000f\u0002\u0010\u0007\u0010\u0002\u0011\u0007\u0011"+
		"\u0002\u0012\u0007\u0012\u0002\u0013\u0007\u0013\u0002\u0014\u0007\u0014"+
		"\u0002\u0015\u0007\u0015\u0002\u0016\u0007\u0016\u0002\u0017\u0007\u0017"+
		"\u0002\u0018\u0007\u0018\u0001\u0000\u0001\u0000\u0001\u0000\u0001\u0001"+
		"\u0001\u0001\u0001\u0001\u0001\u0001\u0001\u0001\u0001\u0002\u0001\u0002"+
		"\u0001\u0003\u0001\u0003\u0001\u0004\u0001\u0004\u0001\u0005\u0001\u0005"+
		"\u0001\u0006\u0001\u0006\u0001\u0007\u0001\u0007\u0001\b\u0001\b\u0001"+
		"\b\u0001\t\u0001\t\u0001\t\u0001\n\u0001\n\u0001\n\u0001\u000b\u0001\u000b"+
		"\u0001\u000b\u0001\f\u0001\f\u0001\r\u0001\r\u0001\r\u0001\u000e\u0001"+
		"\u000e\u0001\u000f\u0001\u000f\u0001\u000f\u0001\u0010\u0001\u0010\u0001"+
		"\u0011\u0001\u0011\u0001\u0012\u0001\u0012\u0001\u0013\u0001\u0013\u0001"+
		"\u0014\u0001\u0014\u0005\u0014h\b\u0014\n\u0014\f\u0014k\t\u0014\u0001"+
		"\u0015\u0004\u0015n\b\u0015\u000b\u0015\f\u0015o\u0001\u0016\u0001\u0016"+
		"\u0001\u0016\u0001\u0016\u0005\u0016v\b\u0016\n\u0016\f\u0016y\t\u0016"+
		"\u0001\u0016\u0001\u0016\u0001\u0016\u0001\u0016\u0001\u0016\u0001\u0017"+
		"\u0001\u0017\u0001\u0017\u0001\u0017\u0005\u0017\u0084\b\u0017\n\u0017"+
		"\f\u0017\u0087\t\u0017\u0001\u0017\u0001\u0017\u0001\u0018\u0004\u0018"+
		"\u008c\b\u0018\u000b\u0018\f\u0018\u008d\u0001\u0018\u0001\u0018\u0001"+
		"w\u0000\u0019\u0001\u0001\u0003\u0002\u0005\u0003\u0007\u0004\t\u0005"+
		"\u000b\u0006\r\u0007\u000f\b\u0011\t\u0013\n\u0015\u000b\u0017\f\u0019"+
		"\r\u001b\u000e\u001d\u000f\u001f\u0010!\u0011#\u0012%\u0013\'\u0014)\u0015"+
		"+\u0016-\u0017/\u00181\u0019\u0001\u0000\u0005\u0003\u0000AZ__az\u0004"+
		"\u000009AZ__az\u0001\u000009\u0002\u0000\n\n\r\r\u0003\u0000\t\n\r\r "+
		" \u0095\u0000\u0001\u0001\u0000\u0000\u0000\u0000\u0003\u0001\u0000\u0000"+
		"\u0000\u0000\u0005\u0001\u0000\u0000\u0000\u0000\u0007\u0001\u0000\u0000"+
		"\u0000\u0000\t\u0001\u0000\u0000\u0000\u0000\u000b\u0001\u0000\u0000\u0000"+
		"\u0000\r\u0001\u0000\u0000\u0000\u0000\u000f\u0001\u0000\u0000\u0000\u0000"+
		"\u0011\u0001\u0000\u0000\u0000\u0000\u0013\u0001\u0000\u0000\u0000\u0000"+
		"\u0015\u0001\u0000\u0000\u0000\u0000\u0017\u0001\u0000\u0000\u0000\u0000"+
		"\u0019\u0001\u0000\u0000\u0000\u0000\u001b\u0001\u0000\u0000\u0000\u0000"+
		"\u001d\u0001\u0000\u0000\u0000\u0000\u001f\u0001\u0000\u0000\u0000\u0000"+
		"!\u0001\u0000\u0000\u0000\u0000#\u0001\u0000\u0000\u0000\u0000%\u0001"+
		"\u0000\u0000\u0000\u0000\'\u0001\u0000\u0000\u0000\u0000)\u0001\u0000"+
		"\u0000\u0000\u0000+\u0001\u0000\u0000\u0000\u0000-\u0001\u0000\u0000\u0000"+
		"\u0000/\u0001\u0000\u0000\u0000\u00001\u0001\u0000\u0000\u0000\u00013"+
		"\u0001\u0000\u0000\u0000\u00036\u0001\u0000\u0000\u0000\u0005;\u0001\u0000"+
		"\u0000\u0000\u0007=\u0001\u0000\u0000\u0000\t?\u0001\u0000\u0000\u0000"+
		"\u000bA\u0001\u0000\u0000\u0000\rC\u0001\u0000\u0000\u0000\u000fE\u0001"+
		"\u0000\u0000\u0000\u0011G\u0001\u0000\u0000\u0000\u0013J\u0001\u0000\u0000"+
		"\u0000\u0015M\u0001\u0000\u0000\u0000\u0017P\u0001\u0000\u0000\u0000\u0019"+
		"S\u0001\u0000\u0000\u0000\u001bU\u0001\u0000\u0000\u0000\u001dX\u0001"+
		"\u0000\u0000\u0000\u001fZ\u0001\u0000\u0000\u0000!]\u0001\u0000\u0000"+
		"\u0000#_\u0001\u0000\u0000\u0000%a\u0001\u0000\u0000\u0000\'c\u0001\u0000"+
		"\u0000\u0000)e\u0001\u0000\u0000\u0000+m\u0001\u0000\u0000\u0000-q\u0001"+
		"\u0000\u0000\u0000/\u007f\u0001\u0000\u0000\u00001\u008b\u0001\u0000\u0000"+
		"\u000034\u0005i\u0000\u000045\u0005f\u0000\u00005\u0002\u0001\u0000\u0000"+
		"\u000067\u0005e\u0000\u000078\u0005l\u0000\u000089\u0005s\u0000\u0000"+
		"9:\u0005e\u0000\u0000:\u0004\u0001\u0000\u0000\u0000;<\u0005(\u0000\u0000"+
		"<\u0006\u0001\u0000\u0000\u0000=>\u0005)\u0000\u0000>\b\u0001\u0000\u0000"+
		"\u0000?@\u0005{\u0000\u0000@\n\u0001\u0000\u0000\u0000AB\u0005}\u0000"+
		"\u0000B\f\u0001\u0000\u0000\u0000CD\u0005;\u0000\u0000D\u000e\u0001\u0000"+
		"\u0000\u0000EF\u0005=\u0000\u0000F\u0010\u0001\u0000\u0000\u0000GH\u0005"+
		"&\u0000\u0000HI\u0005&\u0000\u0000I\u0012\u0001\u0000\u0000\u0000JK\u0005"+
		"|\u0000\u0000KL\u0005|\u0000\u0000L\u0014\u0001\u0000\u0000\u0000MN\u0005"+
		"=\u0000\u0000NO\u0005=\u0000\u0000O\u0016\u0001\u0000\u0000\u0000PQ\u0005"+
		"!\u0000\u0000QR\u0005=\u0000\u0000R\u0018\u0001\u0000\u0000\u0000ST\u0005"+
		"<\u0000\u0000T\u001a\u0001\u0000\u0000\u0000UV\u0005<\u0000\u0000VW\u0005"+
		"=\u0000\u0000W\u001c\u0001\u0000\u0000\u0000XY\u0005>\u0000\u0000Y\u001e"+
		"\u0001\u0000\u0000\u0000Z[\u0005>\u0000\u0000[\\\u0005=\u0000\u0000\\"+
		" \u0001\u0000\u0000\u0000]^\u0005+\u0000\u0000^\"\u0001\u0000\u0000\u0000"+
		"_`\u0005-\u0000\u0000`$\u0001\u0000\u0000\u0000ab\u0005*\u0000\u0000b"+
		"&\u0001\u0000\u0000\u0000cd\u0005/\u0000\u0000d(\u0001\u0000\u0000\u0000"+
		"ei\u0007\u0000\u0000\u0000fh\u0007\u0001\u0000\u0000gf\u0001\u0000\u0000"+
		"\u0000hk\u0001\u0000\u0000\u0000ig\u0001\u0000\u0000\u0000ij\u0001\u0000"+
		"\u0000\u0000j*\u0001\u0000\u0000\u0000ki\u0001\u0000\u0000\u0000ln\u0007"+
		"\u0002\u0000\u0000ml\u0001\u0000\u0000\u0000no\u0001\u0000\u0000\u0000"+
		"om\u0001\u0000\u0000\u0000op\u0001\u0000\u0000\u0000p,\u0001\u0000\u0000"+
		"\u0000qr\u0005/\u0000\u0000rs\u0005*\u0000\u0000sw\u0001\u0000\u0000\u0000"+
		"tv\t\u0000\u0000\u0000ut\u0001\u0000\u0000\u0000vy\u0001\u0000\u0000\u0000"+
		"wx\u0001\u0000\u0000\u0000wu\u0001\u0000\u0000\u0000xz\u0001\u0000\u0000"+
		"\u0000yw\u0001\u0000\u0000\u0000z{\u0005*\u0000\u0000{|\u0005/\u0000\u0000"+
		"|}\u0001\u0000\u0000\u0000}~\u0006\u0016\u0000\u0000~.\u0001\u0000\u0000"+
		"\u0000\u007f\u0080\u0005/\u0000\u0000\u0080\u0081\u0005/\u0000\u0000\u0081"+
		"\u0085\u0001\u0000\u0000\u0000\u0082\u0084\b\u0003\u0000\u0000\u0083\u0082"+
		"\u0001\u0000\u0000\u0000\u0084\u0087\u0001\u0000\u0000\u0000\u0085\u0083"+
		"\u0001\u0000\u0000\u0000\u0085\u0086\u0001\u0000\u0000\u0000\u0086\u0088"+
		"\u0001\u0000\u0000\u0000\u0087\u0085\u0001\u0000\u0000\u0000\u0088\u0089"+
		"\u0006\u0017\u0000\u0000\u00890\u0001\u0000\u0000\u0000\u008a\u008c\u0007"+
		"\u0004\u0000\u0000\u008b\u008a\u0001\u0000\u0000\u0000\u008c\u008d\u0001"+
		"\u0000\u0000\u0000\u008d\u008b\u0001\u0000\u0000\u0000\u008d\u008e\u0001"+
		"\u0000\u0000\u0000\u008e\u008f\u0001\u0000\u0000\u0000\u008f\u0090\u0006"+
		"\u0018\u0000\u0000\u00902\u0001\u0000\u0000\u0000\u0006\u0000iow\u0085"+
		"\u008d\u0001\u0006\u0000\u0000";
	public static final ATN _ATN =
		new ATNDeserializer().deserialize(_serializedATN.toCharArray());
	static {
		_decisionToDFA = new DFA[_ATN.getNumberOfDecisions()];
		for (int i = 0; i < _ATN.getNumberOfDecisions(); i++) {
			_decisionToDFA[i] = new DFA(_ATN.getDecisionState(i), i);
		}
	}
}