from dotenv import load_dotenv,find_dotenv
from typing import Annotated, Literal
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langchain.chat_models import init_chat_model
from pydantic import BaseModel,Field
from typing_extensions import TypedDict
from langgraph.prebuilt import ToolNode, tools_condition
from langchain_core.messages import HumanMessage,SystemMessage,AIMessage
from langchain.agents import Tool
import sqlite3
from langgraph.checkpoint.sqlite import SqliteSaver
from BackEnd.Tools.SubTool import Sub_tool
from BackEnd.Tools.RetriveBooksTool import RetriveBooksByName,RetriveBooksByCatgory,RetriveGenarel
from BackEnd.Tools.RetriveUserInfoTool import RetriveUserinfo

load_dotenv(find_dotenv())
class BookSearchInput(BaseModel):
    Field: str
    Field_value: str
class Chat():
    def __init__(self,_id):
        self.userid = _id
        class State(TypedDict):
            messages:Annotated[list,add_messages]
        self.llm = init_chat_model("gemini-2.5-flash",model_provider="google_genai",temperature=0)
        tools_sub = Sub_tool
        tools_retrive_byname = Tool(
            name="Books_search_ByName",
            func=RetriveBooksByName,
            description="""
        This tool searches for a book by its name. If a match is found, it returns success = True along with the full book details and the book ID. Otherwise, it returns success = False.

        Args:

            -Name (str): The book name, provided by the user.
"""
        )
        tools_retrive_bycatgory = Tool(
            name="Books_search_ByCategory",
            func=RetriveBooksByName,
            
            description="""
        This tool searches for books by category. If one or more matches are found, it returns success = True along with the full details and IDs of the matching books. Otherwise, it returns success = False.

        Args:

            -cat (str): The book category, provided by the user.
"""
        )
        tools_retrive_bygenarel = RetriveGenarel
        tools_Userinfo = Tool(
            name="UserInfo",
            func=RetriveUserinfo,
            description="""
            This tool retrieves user information, including their name, account balance, and the list of books they have borrowed.

            Args:

                -userid (str): The unique user ID provided by the system.
    """
        )
        tools = [tools_sub,tools_retrive_byname,tools_retrive_bycatgory,tools_retrive_bygenarel,tools_Userinfo]
        self.llm_with_tools = self.llm.bind_tools(tools)
        
        graph_builder = StateGraph(State)
        def ChatBot(state:State)->State:
            # print(f"ChatBot Invoked for user {state}")
            system_messages = [
                SystemMessage(content=f"""
            You are a library assistant that helps users search for books and borrow them.
            The userid will be provided by the system as: {self.userid}
            importent: Use as many tools as you need
"""),
    *state["messages"]
                # HumanMessage(content=state["messages"][-1].content)
            ]
            return {"messages": [self.llm_with_tools.invoke(system_messages)]}
        graph_builder.add_node("ChatBot",ChatBot)
        graph_builder.add_node("tools",ToolNode(tools=tools))
        graph_builder.add_conditional_edges("ChatBot",tools_condition)
        graph_builder.add_edge("tools","ChatBot")
        graph_builder.add_edge(START,"ChatBot")
        db_path = 'chat_checkpoints.db'
        conn = sqlite3.connect(db_path,check_same_thread=False)
        Memory = SqliteSaver(conn)
        
        self.graph = graph_builder.compile(checkpointer=Memory)
        self.graph.get_graph().draw_mermaid_png(
output_file_path="graph.png"
)
    def ChatBot(self,message):
        print(f"User id {self.userid}")
        config = {"configurable": {"thread_id": str(self.userid)}}
        state = self.graph.invoke({"messages":HumanMessage(content=message)}, config=config)
        return state["messages"][-1].content
