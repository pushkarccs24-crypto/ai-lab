def forward_chaining(initial_facts, rules):
    # Convert initial facts to a set to avoid duplicates and enable fast lookups
    facts = set(initial_facts)
    
    while True:
        new_facts_added = False
        
        for conditions, conclusion in rules:
            # Check if all conditions for a rule are met and the conclusion isn't already known
            if conditions.issubset(facts) and conclusion not in facts:
                facts.add(conclusion)
                new_facts_added = True
                print(f"Rule fired: {set(conditions)} -> '{conclusion}'")
                
        # Stop looping once a full pass yields no new facts
        if not new_facts_added:
            break
            
    return facts

# --- Example Usage ---
# Rules formatted as: (frozenset_of_conditions, conclusion)
rules = [
    (frozenset({"has_feathers", "lays_eggs"}), "is_bird"),
    (frozenset({"is_bird", "can_fly"}), "can_migrate"),
    (frozenset({"is_bird", "cannot_fly", "swims"}), "is_penguin")
]

# Starting knowledge base
facts = ["has_feathers", "lays_eggs", "cannot_fly", "swims"]

# Run the inference engine
final_facts = forward_chaining(facts, rules)
print("\nFinal Derived Facts:", final_facts)
