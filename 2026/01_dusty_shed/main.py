from collections import Counter
from math import inf

def read_input(filename:str="input.txt"):
	ids = [int(x.replace("\n", "")) for x in open(filename, "r").readlines()]
	return ids

def find_max(cids):
	M = -1
	K = None
	for k, v in cids.items():
		if v >= M:
			M = v
			K = k
	return K, M

def find_min(cids):
	M = inf
	K = None
	for k, v in cids.items():
		if v <= M:
			M = v
			K = k
	return K, M

def solve(puzzle):
	cids = Counter(puzzle)
	k1, _ = find_max(cids)
	del cids[k1]
	k2, _ = find_max(cids)
	del cids[k2]
	k3, _ = find_max(cids)
	
	return k1 * k2 * k3	
		

def solve2(puzzle):
	cids = Counter(puzzle)
	k1, _ = find_min(cids)
	del cids[k1]
	k2, _ = find_min(cids)
	del cids[k2]
	k3, _ = find_min(cids)

	return k1 * k2 * k3

ans = (solve(read_input("input2.txt")), solve2(read_input("input2.txt")))
print(ans)
