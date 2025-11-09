import random

grid=[

]
def placeoft():
    for i in range(8):
        row=[]
        for g in range(8):
            row.append('-')

        grid.append(row)

def randomt():
    row=random.randint(0,7)
    collem=random.randint(0,7)
    return row,collem

def hint(row,collem,userrow,usercollem):
    if userrow<row:
        print('move down')

    elif userrow>row:
        print('move up')

    elif usercollem<collem:
        print('go right')

    elif usercollem>collem:
        print('go left')


def game():
    etempts=0
    placeoft()
    row,collem=randomt()
    while True:

        print(f'current grid place: ')
        for i in grid:
            print(' '.join(i))
            
        userrow=int(input('enter the row number(0-7)'))
        usercollem=int(input('enter the collem number(0-7)'))
        etempts=etempts+1
        
        if row==userrow and collem==usercollem:
            print(f'you found the threasure in {etempts} attempts!')
            
            break

        else:
            print('HINT:')
            hint(row,collem,userrow,usercollem)

    


game()