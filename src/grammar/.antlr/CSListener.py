# Generated from d:/CS-language-Project/CS-language-Project/src/grammar/CS.g4 by ANTLR 4.13.1
from antlr4 import *
if "." in __name__:
    from .CSParser import CSParser
else:
    from CSParser import CSParser

# This class defines a complete listener for a parse tree produced by CSParser.
class CSListener(ParseTreeListener):

    # Enter a parse tree produced by CSParser#program.
    def enterProgram(self, ctx:CSParser.ProgramContext):
        pass

    # Exit a parse tree produced by CSParser#program.
    def exitProgram(self, ctx:CSParser.ProgramContext):
        pass


    # Enter a parse tree produced by CSParser#type_system.
    def enterType_system(self, ctx:CSParser.Type_systemContext):
        pass

    # Exit a parse tree produced by CSParser#type_system.
    def exitType_system(self, ctx:CSParser.Type_systemContext):
        pass


    # Enter a parse tree produced by CSParser#statement.
    def enterStatement(self, ctx:CSParser.StatementContext):
        pass

    # Exit a parse tree produced by CSParser#statement.
    def exitStatement(self, ctx:CSParser.StatementContext):
        pass


    # Enter a parse tree produced by CSParser#const_stmt.
    def enterConst_stmt(self, ctx:CSParser.Const_stmtContext):
        pass

    # Exit a parse tree produced by CSParser#const_stmt.
    def exitConst_stmt(self, ctx:CSParser.Const_stmtContext):
        pass


    # Enter a parse tree produced by CSParser#call_stmt.
    def enterCall_stmt(self, ctx:CSParser.Call_stmtContext):
        pass

    # Exit a parse tree produced by CSParser#call_stmt.
    def exitCall_stmt(self, ctx:CSParser.Call_stmtContext):
        pass


    # Enter a parse tree produced by CSParser#literal.
    def enterLiteral(self, ctx:CSParser.LiteralContext):
        pass

    # Exit a parse tree produced by CSParser#literal.
    def exitLiteral(self, ctx:CSParser.LiteralContext):
        pass


    # Enter a parse tree produced by CSParser#expression.
    def enterExpression(self, ctx:CSParser.ExpressionContext):
        pass

    # Exit a parse tree produced by CSParser#expression.
    def exitExpression(self, ctx:CSParser.ExpressionContext):
        pass


    # Enter a parse tree produced by CSParser#expression1.
    def enterExpression1(self, ctx:CSParser.Expression1Context):
        pass

    # Exit a parse tree produced by CSParser#expression1.
    def exitExpression1(self, ctx:CSParser.Expression1Context):
        pass



del CSParser