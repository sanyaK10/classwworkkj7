def rivaldo(ronaldo,messi):
    if messi == 0:
        return 1
    else:
        return ronaldo * rivaldo(ronaldo ,messi -1)

print(rivaldo(2,5))
print(rivaldo(3, 8))
print(rivaldo( 67, 52))