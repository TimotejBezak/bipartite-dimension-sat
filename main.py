import sys

from pysat.solvers import Glucose42

def prvovyrok(vrchol, klika, k):
    return vrchol * (2 * k) + klika + 1  #partity klik cislujem od 0 do 2k-1 ; vrcholy od 0 do n-1


def r(vybrate, cnf, ret):
    if len(vybrate) == len(cnf):
        ret.append(vybrate)
        return 0
    for i in cnf[len(vybrate)]:
        nove = list(vybrate)
        nove.append(i)
        r(nove, cnf, ret)
    return 0


def dnf_to_cnf(cnf, ret):
    r([], cnf, ret)


def calculate_cnf(n, k, V):
    # skupiny su bipartitne kliky:
    cnf = []
    for u in range(n):
        for v in range(u, n):
            if (u, v) not in V:  # ak hrana (u,v) neexistuje, vratane toho ze u=v
                for i in range(k):
                    cnf.append([-prvovyrok(u, i, k), -prvovyrok(v, i + k, k)])
                    cnf.append([-prvovyrok(v, i, k), -prvovyrok(u, i + k, k)])

    # kazda hrana je v nejakej klike:
    for u in range(n):
        for v in range(u + 1, n):
            if (u, v) in V:
                dnf = []
                for i in range(k):
                    dnf.append([prvovyrok(u, i, k), prvovyrok(v, i + k, k)])
                    dnf.append([prvovyrok(v, i, k), prvovyrok(u, i + k, k)])
                dnf_to_cnf(dnf, cnf)
    return cnf


def solve_sat(cnf, n, k):
    solver = Glucose42()
    vars = [i + 1 for i in range(n * 2 * k)]
    for clause in cnf:
        values = []
        for literal in clause:
            value = abs(literal)
            if literal < 0:
                value = -value
            values.append(value)
        solver.add_clause(values)

    if solver.solve():
        model = solver.get_model()
        model_true = set(model)
        partitions = [[] for _ in range(2 * k)]
        for i in range(1,n*2*k + 1):
            if i in model_true:
                partitions[i % (2*k)].append(i // (2*k))

        ret = "The bipartite dimension is " + str(k) + ". These are the bipartite cliques containing all edges:\n"
        ret += "(each two consecutive lines are partitions of a bipartite clique)\n"
        for i in range(k):
            for j in partitions[i]:
                ret += str(j) + " "
            ret += "\n"
            for j in partitions[i+k]:
                ret += str(j) + " "
            ret += "\n\n"
        solver.delete()
        return ret

    solver.delete()
    return ""


def bin_search(l, r, n, V):
    stred = (l + r) // 2
    cnf = calculate_cnf(n, stred, V)
    vypis = solve_sat(cnf, n, stred)
    if l == r:
        print(vypis, end="")
        return 0
    if vypis != "":
        bin_search(l, stred, n, V)
    else:
        bin_search(stred + 1, r, n, V)
    return 0


def main():
    n, m = list(map(int, input().split()))
    V = set()
    for i in range(m):
        a,b = list(map(int, input().split()))
        V.add((a, b))
        V.add((b, a))

    bin_search(1, m, n, V)

if __name__ == "__main__":
    main()
