# Resolution Proof: John Likes Peanuts

print("KNOWLEDGE BASE")
print("a. ∀x food(x) → likes(John,x)")
print("b. food(Apple) ∧ food(Vegetables)")
print("c. ∀x∀y eats(x,y) ∧ ¬killed(x) → food(y)")
print("d. eats(Anil,Peanuts) ∧ alive(Anil)")
print("e. ∀x eats(Anil,x) → eats(Harry,x)")
print("f. ∀x ¬killed(x) → alive(x)")
print("g. ∀x alive(x) → ¬killed(x)")
print("h. Goal: likes(John,Peanuts)")
print()

# Facts from KB
alive_anil = True
eats_anil_peanuts = True

print("Applying Rule g:")
if alive_anil:
    not_killed_anil = True
    print("alive(Anil) -> ¬killed(Anil)")

print()

print("Applying Rule c:")
if eats_anil_peanuts and not_killed_anil:
    food_peanuts = True
    print("eats(Anil,Peanuts) ∧ ¬killed(Anil) -> food(Peanuts)")

print()

print("Applying Rule a:")
if food_peanuts:
    likes_john_peanuts = True
    print("food(Peanuts) -> likes(John,Peanuts)")

print("\nDERIVED FACTS")
print("alive(Anil)")
print("eats(Anil,Peanuts)")
print("¬killed(Anil)")
print("food(Peanuts)")
print("likes(John,Peanuts)")

print("\nGOAL TEST")
if likes_john_peanuts:
    print("Goal achieved: likes(John,Peanuts)")
    print("PROVED BY RESOLUTION")
else:
    print("Goal not proved")
