csp = {
    "variables": ["WA" , "NT" , "SA"] ,
    "domains": {
        "WA": ["red" , "green" , "blue"] ,
        "NT": ["red" , "green" , "blue"] ,
        "SA": ["red" , "green" , "blue"]
    } ,
    "constraints": [
        ("WA", "NT"), ("NT", "WA"),
        ("WA", "SA"), ("SA", "WA"),
        ("NT", "SA"), ("SA", "NT")
    ]
}

def revise (domains, Xi, Xj) :
    revised = False
    for x in domains[Xi][:]:
    # TO COMPLETE :
    # verify if there is a value y in domains [ Xj ]
    # such as x != y
        found_compatible = False
        for y in  domains[Xj]:
            if x != y:
                found_compatible = True
                break
    # TO COMPLETE :
    # if not delete x from the domain of Xi
    if not found_compatible:
        domains[Xi].remove(x)
        revised = True
    return revised


def ac3 (csp) :
    domains = {v : list (csp["domains"][v]) for v in csp["variables"]}
    queue = list (csp["constraints"])

    while queue :
        ( Xi , Xj ) = queue.pop(0)
        # TO COMPLETE :
        # apply revise
        if revise(domains, Xi, Xj):
            # TO COMPLETE :
            # if the domain of Xi is empty
            if len(domains[Xi]) == 0:
                return False
            # TO COMPLETE :
            # add new neighbours of Xi
            for (Xk, Xi2) in csp ["constraints"]:
                if Xi2 == Xi and Xk != Xj :
                    queue.append((Xk, Xi)) # bring back the neighbor for reevaluation
    return domains


def backtracking(assignment, csp):
    # TO COMPLETE :
    # if all variables are assigned
    if len(assignment) == len(csp["variables"]):
        return assignment
    # TO COMPLETE :
    # choose an unassigned variable
    var = next(v for v in csp["variables"] if v not in assignment)
    for value in csp["domains"][var]:
        # TO COMPLETE :
        # check consistency
        is_consistent = True
        for (v1, v2) in csp["constraints"]:
            if v1 == var and v2 in assignment:
                if assignment[v2] == value:
                    is_consistent = False
                    break
        
        if is_consistent:
            # TO COMPLETE :
            # assign the value
            assignment[var] = value
            result = backtracking(assignment, csp)
            # TO COMPLETE :
            # if solution found
            if result is not None:
                return result
            # TO COMPLETE :
            # remove assignment ( backtrack )
            del assignment[var]
    return None
solution = backtracking({} , csp)
print(" Solution :" , solution)


def select_unassigned_variable_mrv(csp, assignment) :
    unassigned = [v for v in csp["variables"] if v not in assignment]
    # TO COMPLETE :
    # return the variable with the smallest domain
    return min(unassigned, key=lambda v: len(csp["domains"][v]))


cspQ = {
    "variables": ["WA" , "NT" , "SA" , "Q"] ,
    "domains": {
        "WA": ["red" , "green" , "blue"],
        "NT": ["red" , "green" , "blue"],
        "SA": ["red" , "green" , "blue"], 
        "Q": ["red" , "green" , "blue"]

    } ,
    "constraints": [
        ("WA", "NT"), ("NT", "WA"),
        ("WA", "SA"), ("SA", "WA"),
        ("NT", "SA"), ("SA", "NT"),
        ("NT", "Q"), ("Q", "NT"),
        ("SA", "Q"), ("Q", "SA")
    ]
}

solutionQ = backtracking({}, cspQ)
print("Bonus Question Solution: ", solutionQ)