from pydantic import BaseModel
class Stack:
    def __init__(self,data=None):
        self.arr = [data]
        self.top = 0 if data else -1 
    
    def push(self,data):
        self.arr.append(data)
        self.top+= 1
    
    def pop(self):
        self.arr.pop()
        self.top-= 1

    def peek(self):
        return self.arr[self.top]

class ChatRequest(BaseModel):
    session_id: str 
    messages: List[Dict[str,str]]
    task: Literal["chat" , "autocomplete" , "agent"]
    strategy_hint: Literal["cot" , "react" , "tot" , "auto"]
    tools_enabled: bool
    skills_enabled: bool
    rag_collections: List[str]




class ChatResponse(BaseModel):
    session_id: str 
    content: str 
    tool_calls: Stack
    artifacts: List[Dict[str,str]]
    strategy_used: str 
    skill_used: str 
    confidence: int # for layer 2        


