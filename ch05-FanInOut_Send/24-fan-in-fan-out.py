# Fan-out	One node distributes work to multiple nodes.
# Fan-in	Multiple branches converge into one node.


from typing import TypedDict, NotRequired
from langgraph.graph import StateGraph, START, END

class MathState(TypedDict):
    number: int 
    square: NotRequired[int]
    cube: NotRequired[int]
    double: NotRequired[int]
    result: NotRequired[int]

def prepare(state:MathState):
    print("Prepare the number for calculation")
    return {"number":state['number']}

def double(state:MathState):
    print("Calculating double...")
    return {"double": state['number'] * 2}

def square(state:MathState):
    print("Calculating Square...")
    return{ "square":state['number'] ** 2}

def cube(state:MathState):
    print("Calculating Cube...")
    return {"cube":state["number"] ** 3}

def combine(state:MathState):
    return{
        "result":(
            f"Square : {state['square']}, "
            f"Cube : {state['cube']}, "
            f"Double : {state['double']}, "
        )
    }

build = StateGraph(MathState)

build.add_node(prepare)
build.add_node(square)
build.add_node(cube)
build.add_node(double)
build.add_node(combine)


nodes = ["double","cube","square"]

build.add_edge(START,"prepare")

#FAN OUT
for node in nodes:
    build.add_edge("prepare", node)

# build.add_edge("prepare",nodes)

#FAN IN
# for endnode in nodes:
#     build.add_edge(endnode,"combine")
build.add_edge(nodes, "combine")

build.add_edge("combine", END)

graph = build.compile()

result = graph.invoke({
    "number": 3
})

print(result["result"])
