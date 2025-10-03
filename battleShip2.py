import random

totalScore = 0

class battleShip:

  def __init__(self, numShips, size):
    
    self.board = []
    self.numShips = numShips
    self.size = size

  def createBoard(self):
    self.board = []
    for j in range(self.size):
      listTemp = []
      for i in range(self.size):
       listTemp.append("~")
      self.board.append(listTemp)
    return None  
     
  def displayBoard(self):
    for j in range(self.size):
      for i in range(self.size):
       print(self.board[i][j], end = " ") 
      print("")  
    return None  
    

  def addShips(self):
    random_Index_pair = [(row, col) for row in range(self.size) for col in range(self.size)]
    random.shuffle(random_Index_pair)
    selected_positions = random_Index_pair[:self.numShips]           
    for k in range(self.numShips):
        self.board[selected_positions[k][0]][selected_positions[k][1]] = "S"
    return None
      
  def fireShot(self, row, col):
    hit = False
    value = self.board[row][col]
    if value == "S":
      self.board[row][col] = "X"
      hit = True
    else:
      self.board[row][col] = "O"
      hit = False

    return hit

  def checkFireError(self, row, col):
    err = False
    if(row >= 0 and row < self.size and col >= 0 and col < self.size):
        if(self.board[row][col] == "X" or self.board[row][col] == "O"):
            print("Already fired at that locaton. Enter new coordinates")
            err = True
        else:
            err = False
    else:
        print("You will need to enter valid coordinates")
        err = True
        
    return err

  def checkSetupError(self):
    output = False
    if(self.size >= 2 and self.size <= 5 and self.numShips >= 1 and self.numShips <= ((self.size*self.size) -2)):
        output = False
    else:
        output = True
        
    return output

  def playRound(self):
    shots = 1
    shots_hit = 0
    while(shots < self.numShips+1):
        row, col = input("Enter row and column to take a shot (e.g 2 3):").split()
        err = self.checkFireError(int(row),int(col))

        while(err):
            row, col = input("Enter row and column to take a shot (e.g 2 3):").split()
            err = self.checkFireError(int(row),int(col))
    
    
        hit =  self.fireShot(int(row),int(col))
        if(hit == True):
            shots_hit = shots_hit + 1
            print(f"Shot {shots} is a Hit!")
        else:
            print(f"Shot {shots} is a Miss!")


        self.displayBoard()
        shots = shots + 1

    print("End of round: ")   
    self.displayBoard()
    print("The number of ships shot", shots_hit)

    return shots_hit
   

def main():
    currentRound = 0
    numRounds = int(input("Enter the number of rounds of Battleship you want to play: "))
    flag = True
    while currentRound < numRounds:
        while flag:
            size = int(input("Enter the size of the board: "))
            numShips = int(input("Enter the number of ships: "))
            b = battleShip(numShips, size)
            flag = b.checkSetupError()
            if (flag == False):
                break
            else:
                print("You will need to enter the size of the board and number of ships again.")
            
        b.createBoard()
        b.addShips()
        print(f"\nRound {currentRound + 1}:\n")
        hits = b.playRound()
        global totalScore
        totalScore += hits
        currentRound += 1
        
    print(f"\nFinal Score after {numRounds} round(s) is {totalScore} out {numShips * numRounds}.")
    return None



if __name__ == '__main__':

  main()