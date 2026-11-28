s=input("enter string")
vowel="aeiou"
count1=0
count2=0
for i in s:
  if i in vowel:
      count1+=1
  else:
      count2+=1
print("no.of vowels-",count1)            
print("no.of consonants-",count2)