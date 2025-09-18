from mcp.server.fastmcp import FastMCP
mcp=FastMCP("Weather")
# That is how wie willl be defnining our tool n here
@mcp.tool()
def get_weather(location:str)->str:
    """
    Get the weather of the  location
    """
    return "The weather of the location is sunny"

    #Now as i want to stream  the shit down ther what i will do is use the stdio instead of the 
if __name__=="__main__":
    mcp.run(transport="streamable-http")
    