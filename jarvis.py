import nltk
from nltk.chat.util import Chat, reflections
reflections = {
    "i am"      : "you are",
    "i was"     : "you were",
    "i"         : "you",
    "i'm"       : "you are",
    "i'd"       : "you would",
    "i've"      : "you have",
    "i'll"      : "you will",
    "my"        : "your",
    "you are"   : "I am",
    "you were"  : "I was",
    "you've"    : "I have",
    "you'll"    : "i will",
    "your"      : "my",
    "yours"     : "mine",
    "you"       : "me",
    "me"        : "you"

}
pairs = [
    r"my name is (.*)",
    ["Hello", "Hey there",]
],
[
    r"hi|hey|hello",
    ["Hello", "Hey there",]
],
[
    r"what is your name ?",
    ["I am a bot created by codingal Edu. pvt. Lim. you can call me jarvis!",]

],
[
    r"how are you ?",
    ["I'm doing goodnHow about you ?",]


],
[
    r"sorry (.*)",
    ["Its alright","Its OK, never mind",]

],