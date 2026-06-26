def analyze_branches(*args):
    plan = args[0]
    count = 0
    total = 0
    for branch in args[1:]:
        total += branch
        if branch > plan:
            count += 1
    print(f"Total sales are: {total}")
    print(f"Total stores which completed plan is: {count}")

analyze_branches(50000, 45000, 52000, 60000, 30000)

