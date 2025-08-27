# -*- coding: utf-8 -*-
"""
CIS 106         Program 9   

Programmer: Volodymyr Sakva


Date Due: Next Sunday after it was assigned by 11:59 PM

Purpose: The purpose of this program is to write a code in order to read a story
         and indentify how many time certain words appears, average length and the longest
         word in the story
P.S: Mr. Lavin im so sorry i couldn't make a program in the way it should be made because my
laptop just don't want to read the file. I sent you the email with example. Overall program
works exactly the same and how it should be with the excaption of taking story from a file
(i used a variable which sotred a story for me)

"""




"""
Function: count_word(tale)
    
Use: counting how many times does word 'ginger' and 'pumpkin' appeared

Arguments: Tale represent a variable story which hold a story

Returns: the amount of how many times does word appears

Notes: Nothing specific
"""
#count word function
def count_word(tale):
    
  #list with the words that it need to count
   words_to_count = ['ginger', 'pumpkin']
   #checking with lowercase
   tale = tale.lower()
   #holder for words
   word_holder = {}
   #for loop for reading through the code and finding words
   for word in words_to_count:
       
       word_holder[word] = tale.count(word)
   
   return word_holder


        
"""
Function: longest_word(tale)
    
Use: finding the longest word and identifying how many letters it have 

Arguments: Tale represent a variable story which hold a story

Returns: the length of the longest word and the word itself

Notes: I used commans such .strip to remove spaces and newlines and .split() to seperate string in a story 
       into seperate ones

"""
#longest word function
def longest_word(tale):
    #spliting the story into seperate words
    all_words = tale.split()
    longest = ""
    # for loop for reading throught the story and identifying the word and it's length
    for word in all_words:
        #this step was made in order to not count any punctuation signs by using .strip()
        clean_text = word.strip(".,!?")  
        #If statement for adding word to a place holder 'longest'
        if len(clean_text) > len(longest):
            longest = clean_text
    return len(longest), longest


"""
Function: average_length(tale)
    
Use: finding the average length of the words in the story

Arguments: Tale represent a variable story which hold a story

Returns: the avergae length of words

Notes: Same as in previous function, I used commans such .strip to remove spaces and 
       newlines and .split() to seperate string in a story into seperate ones
"""
    
def average_length(story):
    #spliting the story into seperate words
    words = story.split()
    #variables for counting the average
    total_length = 0
    total_words = 0
    #for loop for counting
    for word in words:
        #also removing punctuation again
        clean_text = word.strip(".,!?")  
        total_length += len(clean_text)
        total_words += 1
    #If statemn in order to return the average
    if total_words > 0:
        average = total_length / total_words
    return average


    
"""
Function: words_length(tale, length)
    
Use: finding the words that matches the given length

Arguments: Tale represent a variable story which hold a story
           Length represent the amount of letters in the word
Returns: the amount of words that matches the length

Notes: Same as in previous function, I used commans such .strip to remove spaces and 
       newlines and .split() to seperate string in a story into seperate ones
"""


def words_length(story, length):
    #spliting the story into seperate words
    words = story.split()
    
    #count is made in order to count how many words with given length appeared
    count = 0
    
    #loop which runs throught the story
    for word in words:
        #clearing the punctuation signs
        cleaned_word = word.strip(".,!?")
        
        #if statement that checks if word meet the requirment
        if len(cleaned_word) == length:
            #if so then count is adding +1
            count += 1
    return count


"""
Function: words_length(tale)
    
Use: finding when the word kitten appears fro the first time

Arguments: Tale represent a variable story which hold a story
           
Returns: the line number where it appeared for the first time

Notes: I don't actually know if it make sense because i did the program in a different way 
       than it should be, so the result will probably always be 1. Sorry for that!!
"""


def first_kitten_line(story):
    #splitlines was actually the only one method to give me the correct answer so i used it there
    lines = story.splitlines()  #it's like makeing a story in a seperate lines
    
    #Loop through each line in the story
    for line_number in range(len(lines)):  
        #Checking through all lowercase words in the story
        line = lines[line_number].lower()
        
        #Check if word kitten has appeared in the line
        if 'kitten' in line:
            #line_number is +1 becasue we start from number 1
            cat = line_number + 1
            return cat

"""
Function: main()
    
Use: playing the entire code with all the functions included
    
Arguments: There is no real arguments, except the one that are used in other functions

Returns: There is no Returns

Notes: This function contins all the other functions in order to make code easier to read
and overall code work
"""




def main():
    #story holder
    story = "Once upon a time, there was a dog named Ginger. She was a sweet and loyal golden retriever who loved nothing more than spending time with her owner, Sarah. Sarah loved Ginger just as much and they were the best of friends. One day, Sarah decided to adopt a cat to keep Ginger company while she was at work. She found a small orange kitten at the local animal shelter and named her Pumpkin. At first, Ginger was a bit unsure of the new addition to her home. She had never been around a cat before and wasn't sure if she would like it. But, as it turned out, Ginger and Pumpkin quickly became the best of friends. They would play together in the yard and cuddle up on the couch together. Sarah was thrilled to see how well the two got along and was happy to have two loving pets to come home to. Ginger and Pumpkin did everything together, from chasing each other around the house to taking long naps in the sun. They were so close that they even started to look alike, with Ginger's golden fur blending in with Pumpkin's orange coat. One day, Sarah came home to find that Ginger and Pumpkin had gotten into the pantry and eaten all the treats. She was a little upset, but she couldn't stay mad at the two of them for long. They had become such an important part of her life and she couldn't imagine her home without them. From that day on, Sarah made sure to keep a closer eye on the pantry, but she also made sure to give her two furry friends even more love and affection. Ginger and Pumpkin lived happily ever after, always by each other's side, and the best of friends."
    
    #all the variables that connected to a functions
    word_count = count_word(story)
    longest_len, longest_word_result = longest_word(story)
    avg_length = average_length(story)
    six_length_words = words_length(story, 6)
    kitten_line = first_kitten_line(story)
    
    #opening a file with ability to write in it
    outFile = open("outcome.txt", "w")
    
    #all the textx and values for the file
    outFile.write("The name ''ginger'' is mentioned " + str(word_count['ginger']) + " times." + "\n")
    outFile.write("The name ''pumpkin'' is mentioned " + str(word_count['pumpkin']) + " times." + "\n")
    outFile.write("The longest word is '" + longest_word_result + "' with length " + str(longest_len) + "\n")
    outFile.write("The average length of words in the story is " + str(round(avg_length)) + "\n")
    outFile.write("The number of words with a length of 6 is " + str(six_length_words) + "\n")
    outFile.write("The word 'kitten' first appears on line " + str(kitten_line) + "\n")
    
    #closing a file
    outFile.close()
    
main()

