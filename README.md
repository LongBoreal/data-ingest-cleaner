# Ingest Data Cleaner
#### Video Demo:  [<URL HERE>](https://youtu.be/A805XYAotEI)
#### Description:


## Overview
This project is to solve the real-world problem of poor data ingestion for business companies. Users can type in many different of wrong inputs against the instructions. For example, users' name miscapitalization, fake phone number or wrong email address format data can accidentally pass into database which can break/crash the server when an employee tries to search for information inside.
My project "Ingest Data Cleaner" aims to take user incoming data, clean and sort them into different category: clean and bad files. So that valid user data can stay in real server database without causing problems, while invalid data stays in another file and is recorded so managers can access and read the reasons of data rejection.


## Design, Functions & Abilities
### main
Open, read and write three different files: incoming_data.csv, clean_data.csv and bad_data.csv. Create a reader from incoming_data.csv, DictWriter objects "clean_writer" and "bad_writer" for clean_data.csv and bad_data.csv respectively. Write headers to both csv files. User incoming data file is then processed by the function process_file with three arguments: reader, clean_writer, bad_writer. If file doesn't exist, it returns a FileNotFoundError.


### process_file
Iterate through each line in incoming_data.csv. I created a "row_errors" list to accumulate all three type of error reasons lists from 3 functions so that I can evaluate whether the list is empty (True) or not empty (False). The Duck helped me remove redundant lines of checking if each reason list is empty or not because eventually when we use .extend() that includes empty lists then "row_errors" list is still empty with no elements. If "row_errors" list is empty, then writer object writes the current line of user data to clean_data.csv. Otherwise, goes to bad_data.csv.


### validate_name
Takes the parameter "name" from user incoming data. There are two type of reasons for invalid name: "NAME_MISSING" and "NAME_NOT_ALL_CHARS". I created raw_name so that I can declare an explicit variable name for it later. CS50 Duck suggested that I could already access them in main function but I chose to return 3 items in a list to keep the consistency when unpacking all three items. I created a "reasons" list to act as a bucket that accumulate error reason strings so that I could return and use the list later in main function. If user's name is empty or contain whitespaces only, user's name gets the error reason "NAME_MISSING" accumulated to "reasons". Else if user's name doesn't only contain characters (e.g., digits) by looping every letter of the string and all() function will return True if all letters are alphabetic and vice versa, then user's name gets the error reasons "NAME_NOT_ALL_CHARS". At first, I added some redundant checks and wrong orders that add unnecessary reasons to user's name error reason so the Duck helped me a lot on this part. Return name, raw_name (original user input name) and "reasons" items that are accumulated after the checking process.


### validate_email
Takes the parameter "email" from user incoming data. There is one type of reason for invalid email address format: "INVALID_EMAIL_FORMAT". I used Regex from CS50P previous lecture along with the Duck help to know what's a valid email address is (perhaps this is not the best way, I believe that using a real-world database that store all valid email addresses so the business company website can actually contact and verify the email addresses). If email address doesn't match the format, then add error reason to the list. Return email in lowercase (users could accidentally write uppercase letters after the @ sign like HARVARD.EDU, so I decided to be tolerant on that by accepting all uppercased letters and clean them at the end), raw_email and "reasons" items list.


### validate_phone
Takes the parameter "phone" from user incoming data. There is one type of reason for invalid phone number: "INVALID_PHONE_NUMBER". At first, I tried to use Regex but then I realized that in my country, we don't always use the international phone number with the plus sign at the start and country code, so I decided to look for a library that can detect actual, valid existing phone numbers and I found a user's recommendation on StackOverflow to install Google "phonenumbers" library. To be honest, I thought it's gonna be complex and consume time to learn the syntax but after consulting the Duck, it turns out to be quite easy and quick. I used try-except to catch NumberParseException error when .parse() function return error if phone number is invalid. After the phone number is parsed (valid format), it is then checked by .is_possible_number() and .is_valid_number(), if phone number has valid length and actually exist, then it is reformatted according to E.164. Otherwise, add error reason to "reasons" list. Return phone, raw_phone and "reasons" items list,


## How to Run & Test
### project.py
Step 1: Change directory to "project" folder by using command: "cd project/".
Step 2: Make sure 3 files "incoming_data.csv", "clean_data.csv" and "bad_data.csv" exist.
Step 3 (optional): You can change or add your own inputs in csv format in "incoming_data.csv" as a simulation of user typing in their information on website.
Step 4: Run "python project.py" in Terminal


### test_project.py
Step 1: Change directory to "project" folder by using command: "cd project/".
Step 2: Run "pytest test_project.py" in Terminal
