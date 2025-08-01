dictionary={}

while True:
    print("\nMini Dictionary App")
    print("1. Add/Update A Word")
    print("2. Retrieve A Words's Definition")
    print("3. Delete A Word")
    print("4. View All Words")
    print("5. Exit")
    choice=input("Choose A Option(1-5):")


    if choice=="1":
        word=input("Enter The Word:").strip()
        definition=input("Enter The Defenition:").strip()
        dictionary[word]=definition
        print("word '{}' added/updated successfully!".format(word))
    elif choice=="2":
        word=input("Enter The Word To Retrive: ").strip()
        if word in dictionary:
            print("{}:{}".format(word, dictionary[word]))
        else:
            print("The Word '{}' Is Not In The Dictionary".format(word))

    elif choice=="3":
        word=input("enter the word to delete: ").strip()
        if word in dictionary:
            del dictionary[word]
            print("the word '{}' has been deleted".format(word))
        else:
            print("the word '{}' is not in the dictionary".format(word))
    elif choice=="4":
        if dictionary:
            print("\nwords in the dictionary:")
            for word in dictionary:
                print("{}:{}".format(word, dictionary[word]))
            else:
                print("the dictionary is empty")
    elif choice=="5":
        print("exiting mini dictionary app. Goobye!")
        break
    else:
        print("ivalid choice please try again")