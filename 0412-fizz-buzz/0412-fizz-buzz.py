class Solution:
    def fizzBuzz(self, n: int) -> list[str]:
        tot=[]
        result=''
        for i in range(1,n+1):
            if i%3==0 and i%5==0:
                tot.append('FizzBuzz')
            elif i%3==0:
                tot.append('Fizz')
            elif i%5==0:
                tot.append('Buzz')
            else:
                tot.append(str(i))
        return tot