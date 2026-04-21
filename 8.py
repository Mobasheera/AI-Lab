# 8. Implementation of Resolution Techniques - Forward Chaining Inference Technique

'''
A,B

A -> C
B -> D
C,D -> E
done

E
'''

def forward_chaining_tree():
    facts_input=input("\nEnter known facts (comma-separated, e.g., A,B,C): ").strip()
    facts=set(f.strip().upper() for f in facts_input.split(",") if f.strip())
    print("\nEnter rules in the format: PREMISE1,PREMISE2->CONCLUSION")
    print("Type 'done' when finished.\n")
    rules=[]
    while True:
        rule_input=input("Rule: ").strip()
        if rule_input.lower()=="done":
            break
        if "->" not in rule_input:
            print("Invalid format! Use: PREMISE1,PREMISE2->CONCLUSION")
            continue
        try:
            premises_part,conclusion=rule_input.split("->")
            premises=set(p.strip().upper() for p in premises_part.split(",") if p.strip())
            conclusion=conclusion.strip().upper()
            if premises and conclusion:
                rules.append((premises,conclusion))
                print(f"Rule added: {' AND '.join(sorted(premises))} → {conclusion}")
            else:
                print("Premises and conclusion cannot be empty.")
        except ValueError:
            print("Invalid rule format!")
    goal=input("\nEnter the goal to prove (e.g., D): ").strip().upper()
    print("\n"+"="*50)
    print("FORWARD CHAINING EXECUTION")
    print("="*50)
    print(f"Initial Facts : {', '.join(sorted(facts))}")
    print(f"Goal          : {goal}")
    print(f"Rules         : {len(rules)}")
    print("-"*50)
    derivation_tree={fact:None for fact in facts}
    if goal in facts:
        print(f"\nGOAL '{goal}' IS ALREADY IN INITIAL FACTS!")
        print_tree(goal,derivation_tree)
        return
    iteration=1
    while True:
        print(f"\nIteration {iteration}:")
        new_fact_added=False
        for premises,conclusion in rules:
            if premises.issubset(facts) and conclusion not in facts:
                facts.add(conclusion)
                derivation_tree[conclusion]=sorted(premises)
                new_fact_added=True
                print(f"  Rule fired: {' AND '.join(sorted(premises))} → {conclusion}")
                if conclusion==goal:
                    print(f"\nGOAL '{goal}' PROVED SUCCESSFULLY!")
                    print_tree(goal,derivation_tree)
                    return
        if not new_fact_added:
            print("  No new facts derived.")
            break
        iteration+=1
    print(f"\nGOAL '{goal}' CANNOT BE PROVED.")
    print_tree(goal,derivation_tree)
def print_tree(goal,derivation_tree):
    print("\n"+"="*50)
    print("DERIVATION TREE")
    print("="*50)
    def draw(node,prefix="",is_last=True):
        connector="└── " if is_last else "├── "
        label=f"[{node}]" if derivation_tree.get(node) is None else f"({node})"
        print(prefix+connector+label)
        children=derivation_tree.get(node)
        if children:
            child_prefix=prefix+("    " if is_last else "│   ")
            for i,child in enumerate(children):
                draw(child,child_prefix,is_last=(i==len(children)-1))
    root_label=f"[{goal}]" if derivation_tree.get(goal) is None else f"({goal})"
    print(root_label)
    children=derivation_tree.get(goal)
    if children:
        for i,child in enumerate(children):
            draw(child,prefix="",is_last=(i==len(children)-1))
    print()
    print("Legend: (X) = derived fact   [X] = base fact")
if __name__=="__main__":
    forward_chaining_tree()