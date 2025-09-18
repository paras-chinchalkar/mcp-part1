#defining  the server i which we will be working with 
from mcp.server.fastmcp import FastMCP
mcp=FastMCP("Math")
#now this is just a serve  name\
mcp.tool()
def add(a:int,b:int)->int:
    """
    Add two numbers
    """
    return a+b
@mcp.tool()
def multiply(a:int,b:int)->int:
    """
    Returning what we will  be getting as  an prdocut in this"""
    return a*b
    

if __name__=="__main__":
    mcp.run(transport="stdio")
    #why is this server used in  this
    #this is used to run the server in the terminal
    #this is a good way to run the server in the terminal
    