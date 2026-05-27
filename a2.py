def prob_a_and_b(a, b,total):
    prob_a=orange/total

    prob_bga=blue/(total-1)

    prob_a_and_b=prob_a*prob_bga
    return round(prob_a_and_b, 3)

orange=int(input('Enter the number of orange balls: ' ))
blue=int(input('Enter the number of blue balls: ' ))
total=orange+blue

print("Here is the probability of both events occuring: ", prob_a_and_b(orange, blue,total))
