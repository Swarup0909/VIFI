import random
import csv
from collections import Counter

# Template categories with entity patterns (unchanged)
template_categories = {
    "account_no_only": [
        ("I need the account information for account number {account_no} .", ["account_no"]),
        ("Can you provide details for my account {account_no} ?", ["account_no"]),
        ("Please show me the information for account {account_no} .", ["account_no"]),
        ("Give me the account details for account number {account_no} .", ["account_no"]),
        ("Fetch the information related to account number {account_no} .", ["account_no"]),
        ("Retrieve the details of account {account_no} .", ["account_no"]),
        ("Can you display the account summary for account {account_no} ?", ["account_no"]),
        ("I want to check the details of account {account_no} .", ["account_no"]),
        ("Please pull up the details for account number {account_no} .", ["account_no"]),
        ("Show me the account information for account {account_no} .", ["account_no"]),
        ("What are the details of my account {account_no} ?", ["account_no"]),
        ("I need to verify my account information for {account_no} .", ["account_no"]),
        ("Can you confirm the details of account {account_no} ?", ["account_no"]),
        ("Find my account information for account number {account_no} .", ["account_no"]),
        ("Check my account details for {account_no} .", ["account_no"]),
        ("Look up my account {account_no} and display the details .", ["account_no"]),
        ("I would like to review my account information for {account_no} .", ["account_no"]),
        ("Please pull up my account details for account number {account_no} .", ["account_no"]),
        ("Give me a summary of my account {account_no} .", ["account_no"]),
        ("Can you check the current details of my account {account_no} ?", ["account_no"]),
        ("Provide full details for my account {account_no} .", ["account_no"]),
        ("Retrieve and display my account information for {account_no} .", ["account_no"]),
        ("I need access to my account details for {account_no} .", ["account_no"]),
        ("Can you give me the registered information for account {account_no} ?", ["account_no"]),
        ("Please show me my account information for {account_no} .", ["account_no"]),
        ("Show the details of my account {account_no} .", ["account_no"]),
        ("I need a quick check on my account {account_no} .", ["account_no"]),
        ("Check the account information for my number {account_no} .", ["account_no"]),
        ("Find and show my account details for {account_no} .", ["account_no"]),
        ("Please confirm the registered details of my account {account_no} .", ["account_no"]),
        ("I want to verify the account number {account_no} details .", ["account_no"]),
        ("Does my account {account_no} have any linked information ?", ["account_no"]),
        ("Please give me a breakdown of my account {account_no} .", ["account_no"]),
        ("I want to know all details associated with my account {account_no} .", ["account_no"]),
        ("Check and verify my account number {account_no} .", ["account_no"]),
        ("Show me my full account profile for account number {account_no} .", ["account_no"]),
        ("Give me the complete details for account {account_no} .", ["account_no"]),
        ("Pull the registration details for my account {account_no} .", ["account_no"]),
        ("I need to see my account details for number {account_no} .", ["account_no"]),
        ("Find out if my account {account_no} is active and show the details .", ["account_no"]),
        ("Check my account {account_no} and provide the relevant details .", ["account_no"]),
        ("Can you tell me the status of my account {account_no} ?", ["account_no"]),
        ("List the available details for my account {account_no} .", ["account_no"]),
        ("Can you pull up the account {account_no} information for verification ?", ["account_no"]),
        ("Confirm my account details for number {account_no} .", ["account_no"]),
        ("Show all relevant information for my account {account_no} .", ["account_no"]),
        ("Find and display the basic information for account {account_no} .", ["account_no"]),
        ("Show my account number {account_no} details now .", ["account_no"]),
        ("I want to retrieve my account details for {account_no} .", ["account_no"]),
        ("Please check and fetch my account details for {account_no} .", ["account_no"])
],
    "account_type_only": [
        ("Show my {account_type} account details .", ["account_type"]),
        ("Display information for my {account_type} account .", ["account_type"]),
        ("I need details about my {account_type} account .", ["account_type"]),
        ("Can you provide information on my {account_type} account ?", ["account_type"]),
        ("Give me the details of my {account_type} account .", ["account_type"]),
        ("Please fetch the information for my {account_type} account .", ["account_type"]),
        ("Retrieve the latest details of my {account_type} account .", ["account_type"]),
        ("I'd like to see my {account_type} account summary .", ["account_type"]),
        ("Can you display the balance and details of my {account_type} account ?", ["account_type"]),
        ("Provide me with the latest updates on my {account_type} account .", ["account_type"]),
        ("Tell me about my {account_type} account .", ["account_type"]),
        ("I want to check my {account_type} account information .", ["account_type"]),
        ("What are the details of my {account_type} account ?", ["account_type"]),
        ("Help me with my {account_type} account details .", ["account_type"]),
        ("Show the latest info about my {account_type} account .", ["account_type"]),
        ("Can you look up my {account_type} account details ?", ["account_type"]),
        ("Fetch my {account_type} account summary .", ["account_type"]),
        ("Show my recent transactions for my {account_type} account .", ["account_type"]),
        ("How much money is in my {account_type} account ?", ["account_type"]),
        ("Check the balance of my {account_type} account .", ["account_type"]),
        ("Get the account details for my {account_type} account .", ["account_type"]),
        ("I need my {account_type} account summary .", ["account_type"]),
        ("Give me my {account_type} account overview .", ["account_type"]),
        ("Look up my {account_type} account details .", ["account_type"]),
        ("I need to see my {account_type} account statement .", ["account_type"]),
        ("Show me my {account_type} account summary .", ["account_type"]),
        ("Can you find details about my {account_type} account ?", ["account_type"]),
        ("What’s the balance of my {account_type} account ?", ["account_type"]),
        ("Show me the latest update on my {account_type} account .", ["account_type"]),
        ("I want to know my {account_type} account balance .", ["account_type"]),
        ("How can I check my {account_type} account details ?", ["account_type"]),
        ("Give me a breakdown of my {account_type} account .", ["account_type"]),
        ("Fetch my last transactions for my {account_type} account .", ["account_type"]),
        ("I need the last few transactions from my {account_type} account .", ["account_type"]),
        ("Can you tell me my available balance in my {account_type} account ?", ["account_type"]),
        ("I want to see my latest {account_type} account transactions .", ["account_type"]),
        ("Show me my last five transactions from my {account_type} account .", ["account_type"]),
        ("Check my {account_type} account and tell me the details .", ["account_type"]),
        ("I need a summary of my {account_type} account activity .", ["account_type"]),
        ("Display my latest {account_type} account transactions .", ["account_type"]),
        ("Show me my recent {account_type} account activity .", ["account_type"]),
        ("Tell me my {account_type} account balance and transaction details .", ["account_type"]),
        ("Fetch the last transaction from my {account_type} account .", ["account_type"]),
        ("Give me an overview of my {account_type} account .", ["account_type"]),
        ("Can I get my {account_type} account summary ?", ["account_type"]),
        ("Let me see my {account_type} account balance .", ["account_type"]),
        ("Check my {account_type} account balance and history .", ["account_type"]),
        ("Give me my most recent {account_type} account details .", ["account_type"]),
        ("Pull up my {account_type} account summary .", ["account_type"]),
        ("I want to verify the balance in my {account_type} account .", ["account_type"]),
        ("How do I check my {account_type} account information ?", ["account_type"]),
        ("Show me my current balance in my {account_type} account .", ["account_type"])
    ],
    "start_combinations": [
        ("Account information for an account starting with {account_start} .", ["account_start", "no_start"]),
        ("Show details for the account that begins with {account_start} .", ["account_start", "no_start"]),
        ("Retrieve details of an account whose number starts with {account_start} .", ["account_start", "no_start"]),
        ("Can you fetch information for an account that begins with {account_start} ?", ["account_start", "no_start"]),
        ("Give me details of an account where the number starts as {account_start} .", ["account_start", "no_start"]),
        ("Please provide account information for an account that starts with {account_start} .", ["account_start", "no_start"]),
        ("Fetch details for an account that has a number beginning with {account_start} .", ["account_start", "no_start"]),
        ("I need details of an account where the number starts from {account_start} .", ["account_start", "no_start"]),
        ("Can you retrieve the information for an account starting as {account_start} ?", ["account_start", "no_start"]),
        ("Please show the details for an account that starts like {account_start} .", ["account_start", "no_start"]),
        ("Find the account that begins with {account_start} and show details .", ["account_start", "no_start"]),
        ("Retrieve account details where the number starts with {account_start} .", ["account_start", "no_start"]),
        ("I want to check an account that starts from {account_start} .", ["account_start", "no_start"]),
        ("Tell me the details of an account that has an initial number of {account_start} .", ["account_start", "no_start"]),
        ("Find me an account that starts with {account_start} .", ["account_start", "no_start"]),
        ("I need information on an account beginning with {account_start} .", ["account_start", "no_start"]),
        ("Can you pull details for an account whose number starts as {account_start} ?", ["account_start", "no_start"]),
        ("Look up an account that has an initial number starting with {account_start} .", ["account_start", "no_start"]),
        ("Fetch details for an account where the number begins with {account_start} .", ["account_start", "no_start"]),
        ("Can you display account details for an account that begins as {account_start} ?", ["account_start", "no_start"]),
        ("I need my account details for an account that begins from {account_start} .", ["account_start", "no_start"]),
        ("Show me an account that has a number starting with {account_start} .", ["account_start", "no_start"]),
        ("Please get the details for an account that begins as {account_start} .", ["account_start", "no_start"]),
        ("Which of my accounts has a number beginning with {account_start} ?", ["account_start", "no_start"]),
        ("Fetch my account summary for an account starting with {account_start} .", ["account_start", "no_start"]),
        ("Find account details for an account that starts as {account_start} .", ["account_start", "no_start"]),
        ("Please retrieve account details where the number begins with {account_start} .", ["account_start", "no_start"]),
        ("I am looking for account information that starts with {account_start} .", ["account_start", "no_start"]),
        ("Can you tell me the details of an account beginning with {account_start} ?", ["account_start", "no_start"]),
        ("Find the account that starts from {account_start} and give me the details .", ["account_start", "no_start"]),
        ("Look up an account that begins as {account_start} .", ["account_start", "no_start"]),
        ("Please check for an account where the number begins with {account_start} .", ["account_start", "no_start"]),
        ("Find me details of an account where the initial number is {account_start} .", ["account_start", "no_start"]),
        ("Can you check for an account whose number starts with {account_start} ?", ["account_start", "no_start"]),
        ("I want to retrieve my account information for an account that begins from {account_start} .", ["account_start", "no_start"]),
        ("Show me an account summary for an account whose number starts with {account_start} .", ["account_start", "no_start"]),
        ("Please check for an account whose number starts as {account_start} .", ["account_start", "no_start"]),
        ("I need details of my account with a number beginning with {account_start} .", ["account_start", "no_start"]),
        ("Tell me which of my accounts starts with {account_start} .", ["account_start", "no_start"]),
        ("Find an account that starts as {account_start} and show me its details .", ["account_start", "no_start"]),
        ("I need to fetch details of an account where the number begins from {account_start} .", ["account_start", "no_start"]),
        ("Please get my account summary for an account starting from {account_start} .", ["account_start", "no_start"]),
        ("Show me the latest details of an account whose number begins as {account_start} .", ["account_start", "no_start"]),
        ("Can you fetch the details of an account that starts from {account_start} ?", ["account_start", "no_start"]),
        ("Retrieve the account summary for an account whose number begins from {account_start} .", ["account_start", "no_start"]),
        ("Tell me the balance of an account where the number begins as {account_start} .", ["account_start", "no_start"]),
        ("I need to verify my account with a number that begins with {account_start} .", ["account_start", "no_start"]),
        ("Fetch the latest transaction details for an account starting with {account_start} .", ["account_start", "no_start"]),
        ("Pull the details of an account where the number starts from {account_start} .", ["account_start", "no_start"])
    ],
    "end_combinations": [
        ("Account information ending with {account_end} .", ["account_end", "no_end"]),
        ("Show details for account ending with {account_end} .", ["account_end", "no_end"]),
        ("Information for account ending as {account_end} .", ["account_end", "no_end"]),
        ("Can you provide details for the account that ends with {account_end} ?", ["account_end", "no_end"]),
        ("Give me the information of the account that ends with {account_end} .", ["account_end", "no_end"]),
        ("Please show the account details ending with {account_end} .", ["account_end", "no_end"]),
        ("Fetch the account information that ends with {account_end} .", ["account_end", "no_end"]),
        ("I need the details of the account ending as {account_end} .", ["account_end", "no_end"]),
        ("Can you retrieve the account info ending with {account_end} ?", ["account_end", "no_end"]),
        ("Please provide information for the account that ends with {account_end} .", ["account_end", "no_end"]),
        ("Show me the account details whose number concludes with {account_end} .", ["account_end", "no_end"]),
        ("Retrieve details for an account with a number that ends as {account_end} .", ["account_end", "no_end"]),
        ("I need to check an account where the number is closing as {account_end} .", ["account_end", "no_end"]),
        ("Tell me the details of an account with a number that ends with {account_end} .", ["account_end", "no_end"]),
        ("Find me an account whose number is final as {account_end} .", ["account_end", "no_end"]),
        ("I need information on an account with a number that concludes with {account_end} .", ["account_end", "no_end"]),
        ("Can you pull details for an account whose number ends as {account_end} ?", ["account_end", "no_end"]),
        ("Look up an account whose number concludes as {account_end} .", ["account_end", "no_end"]),
        ("Fetch details for an account where the number ends with {account_end} .", ["account_end", "no_end"]),
        ("Can you display account details for an account with a final number of {account_end} ?", ["account_end", "no_end"]),
        ("I need my account details for an account whose number closes with {account_end} .", ["account_end", "no_end"]),
        ("Show me an account that has a number ending as {account_end} .", ["account_end", "no_end"]),
        ("Please get the details for an account where the number is last as {account_end} .", ["account_end", "no_end"]),
        ("Which of my accounts has a number that ends with {account_end} ?", ["account_end", "no_end"]),
        ("Fetch my account summary for an account whose number concludes with {account_end} .", ["account_end", "no_end"]),
        ("Find account details for an account where the number is final as {account_end} .", ["account_end", "no_end"]),
        ("Please retrieve account details where the number is closing as {account_end} .", ["account_end", "no_end"]),
        ("I am looking for account information that has a last number of {account_end} .", ["account_end", "no_end"]),
        ("Can you tell me the details of an account that ends from {account_end} ?", ["account_end", "no_end"]),
        ("Find the account that concludes with {account_end} and give me the details .", ["account_end", "no_end"]),
        ("Look up an account whose number is final as {account_end} .", ["account_end", "no_end"]),
        ("Please check for an account where the number ends like {account_end} .", ["account_end", "no_end"]),
        ("Find me details of an account where the last number is {account_end} .", ["account_end", "no_end"]),
        ("Can you check for an account whose number is closing with {account_end} ?", ["account_end", "no_end"]),
        ("I want to retrieve my account information for an account whose number concludes as {account_end} .", ["account_end", "no_end"]),
        ("Show me an account summary for an account whose number ends as {account_end} .", ["account_end", "no_end"]),
        ("Please check for an account whose number is final with {account_end} .", ["account_end", "no_end"]),
        ("I need details of my account with a number that concludes as {account_end} .", ["account_end", "no_end"]),
        ("Tell me which of my accounts has a number that ends with {account_end} .", ["account_end", "no_end"]),
        ("Find an account that concludes with {account_end} and show me its details .", ["account_end", "no_end"]),
        ("I need to fetch details of an account where the number is last as {account_end} .", ["account_end", "no_end"]),
        ("Please get my account summary for an account with a number closing as {account_end} .", ["account_end", "no_end"]),
        ("Show me the latest details of an account whose number is final as {account_end} .", ["account_end", "no_end"]),
        ("Can you fetch the details of an account where the number ends from {account_end} ?", ["account_end", "no_end"]),
        ("Retrieve the account summary for an account whose number concludes as {account_end} .", ["account_end", "no_end"]),
        ("Tell me the balance of an account where the number is final with {account_end} .", ["account_end", "no_end"]),
        ("I need to verify my account with a number that ends as {account_end} .", ["account_end", "no_end"]),
        ("Fetch the latest transaction details for an account where the number concludes with {account_end} .", ["account_end", "no_end"]),
        ("Pull the details of an account where the number is last as {account_end} .", ["account_end", "no_end"])
    ],
    "type_start_combinations": [
         ("{account_type} account information starting with {account_start}", ["account_type", "account_start", "no_start"]),
    ("Show details for {account_type} account beginning {account_start}", ["account_type", "account_start", "no_start"]),
    ("Information for {account_type} account starting {account_start}", ["account_type", "account_start", "no_start"]),
    ("Can you provide details for the {account_type} account starting with {account_start} ?", ["account_type", "account_start", "no_start"]),
    ("Give me the information of my {account_type} account that starts with {account_start}", ["account_type", "account_start", "no_start"]),
    ("Please show my {account_type} account details starting like {account_start}", ["account_type", "account_start", "no_start"]),
    ("Fetch my {account_type} account information that begins with {account_start}", ["account_type", "account_start", "no_start"]),
    ("I need the details of my {account_type} account starting as {account_start}", ["account_type", "account_start", "no_start"]),
    ("Can you retrieve the info for my {account_type} account beginning with {account_start} ?", ["account_type", "account_start", "no_start"]),
    ("Please provide the information for my {account_type} account that starts with {account_start}", ["account_type", "account_start", "no_start"]),
    ("Retrieve details for my {account_type} account that begins with {account_start}", ["account_type", "account_start", "no_start"]),
    ("Show me my {account_type} account that starts with {account_start}", ["account_type", "account_start", "no_start"]),
    ("I need information for my {account_type} account beginning as {account_start}", ["account_type", "account_start", "no_start"]),
    ("Look up my {account_type} account where the number starts as {account_start}", ["account_type", "account_start", "no_start"]),
    ("Find details for my {account_type} account that begins from {account_start}", ["account_type", "account_start", "no_start"]),
    ("Tell me the details of my {account_type} account starting from {account_start}", ["account_type", "account_start", "no_start"]),
    ("Can you check my {account_type} account that starts from {account_start} ?", ["account_type", "account_start", "no_start"]),
    ("Fetch the latest info for my {account_type} account beginning with {account_start}", ["account_type", "account_start", "no_start"]),
    ("Get me my {account_type} account details that begin with {account_start}", ["account_type", "account_start", "no_start"]),
    ("I need my {account_type} account summary that starts with {account_start}", ["account_type", "account_start", "no_start"]),
    ("Can you display details for my {account_type} account whose number begins with {account_start} ?", ["account_type", "account_start", "no_start"]),
    ("Please show information for my {account_type} account which starts from {account_start}", ["account_type", "account_start", "no_start"]),
    ("Get the latest updates for my {account_type} account starting as {account_start}", ["account_type", "account_start", "no_start"]),
    ("Look up my {account_type} account that has a number beginning with {account_start}", ["account_type", "account_start", "no_start"]),
    ("Provide my {account_type} account details where the number begins with {account_start}", ["account_type", "account_start", "no_start"]),
    ("Give me a summary of my {account_type} account that starts as {account_start}", ["account_type", "account_start", "no_start"]),
    ("Show my {account_type} account balance where the number starts from {account_start}", ["account_type", "account_start", "no_start"]),
    ("Find me the details of my {account_type} account where the number begins as {account_start}", ["account_type", "account_start", "no_start"]),
    ("Check my {account_type} account where the number is beginning as {account_start}", ["account_type", "account_start", "no_start"]),
    ("Can you verify my {account_type} account that starts as {account_start} ?", ["account_type", "account_start", "no_start"]),
    ("Retrieve the transactions for my {account_type} account that begins with {account_start}", ["account_type", "account_start", "no_start"]),
    ("Look up the latest details of my {account_type} account that starts with {account_start}", ["account_type", "account_start", "no_start"]),
    ("Tell me the last transactions for my {account_type} account beginning with {account_start}", ["account_type", "account_start", "no_start"]),
    ("Can you check the status of my {account_type} account that begins with {account_start} ?", ["account_type", "account_start", "no_start"]),
    ("Fetch the recent transactions of my {account_type} account that starts from {account_start}", ["account_type", "account_start", "no_start"]),
    ("I need my {account_type} account history for an account that begins as {account_start}", ["account_type", "account_start", "no_start"]),
    ("Please verify the last transaction in my {account_type} account starting as {account_start}", ["account_type", "account_start", "no_start"]),
    ("Find me an account that has a number starting from {account_start} and belongs to {account_type}", ["account_type", "account_start", "no_start"]),
    ("Check my {account_type} account details where the number starts with {account_start}", ["account_type", "account_start", "no_start"]),
    ("Show the latest transactions for my {account_type} account that begins as {account_start}", ["account_type", "account_start", "no_start"]),
    ("Give me the latest updates for my {account_type} account that starts as {account_start}", ["account_type", "account_start", "no_start"]),
    ("Retrieve all details for my {account_type} account that starts with {account_start}", ["account_type", "account_start", "no_start"]),
    ("Please check my {account_type} account and confirm if it starts with {account_start}", ["account_type", "account_start", "no_start"]),
    ("Look up an account of type {account_type} that has a number beginning as {account_start}", ["account_type", "account_start", "no_start"]),
    ("Can you display my {account_type} account details where the number begins with {account_start} ?", ["account_type", "account_start", "no_start"]),
    ("Find my {account_type} account where the number initially starts as {account_start}", ["account_type", "account_start", "no_start"]),
    ("Show details for my {account_type} account where the number begins as {account_start}", ["account_type", "account_start", "no_start"]),
    ("Fetch my {account_type} account info for an account that starts like {account_start}", ["account_type", "account_start", "no_start"]),
    ("Can you confirm if my {account_type} account starts with {account_start} ?", ["account_type", "account_start", "no_start"])
    ],
    "type_end_combinations": [
         ("{account_type} account ending with {account_end}", ["account_type", "account_end", "no_end"]),
    ("Display {account_type} account ending in {account_end}", ["account_type", "account_end", "no_end"]),
    ("Show information for {account_type} account ending {account_end}", ["account_type", "account_end", "no_end"]),
    ("Can you provide details for my {account_type} account ending as {account_end} ?", ["account_type", "account_end", "no_end"]),
    ("Give me the information for my {account_type} account that ends like {account_end}", ["account_type", "account_end", "no_end"]),
    ("Please show the details for my {account_type} account ending in {account_end}", ["account_type", "account_end", "no_end"]),
    ("Fetch the details for my {account_type} account that ends with {account_end}", ["account_type", "account_end", "no_end"]),
    ("I need the information for my {account_type} account ending as {account_end}", ["account_type", "account_end", "no_end"]),
    ("Can you retrieve the account details for my {account_type} account that ends in {account_end} ?", ["account_type", "account_end", "no_end"]),
    ("Please provide information for my {account_type} account that ends with {account_end}", ["account_type", "account_end", "no_end"]),
    ("Get me details of my {account_type} account whose number concludes with {account_end}", ["account_type", "account_end", "no_end"]),
    ("Fetch my {account_type} account details where the number closes with {account_end}", ["account_type", "account_end", "no_end"]),
    ("Can you retrieve my {account_type} account which concludes at {account_end} ?", ["account_type", "account_end", "no_end"]),
    ("Give me my {account_type} account information where the number ends at {account_end}", ["account_type", "account_end", "no_end"]),
    ("Look up my {account_type} account with the final digits {account_end}", ["account_type", "account_end", "no_end"]),
    ("Can you check my {account_type} account whose last numbers are {account_end} ?", ["account_type", "account_end", "no_end"]),
    ("Retrieve my {account_type} account which has the last part as {account_end}", ["account_type", "account_end", "no_end"]),
    ("Find my {account_type} account details where the number closes as {account_end}", ["account_type", "account_end", "no_end"]),
    ("Please display my {account_type} account ending at {account_end}", ["account_type", "account_end", "no_end"]),
    ("Show me the information for my {account_type} account with the final digits {account_end}", ["account_type", "account_end", "no_end"]),
    ("Look up my {account_type} account where the number concludes with {account_end}", ["account_type", "account_end", "no_end"]),
    ("Check details of my {account_type} account that has the closing digits {account_end}", ["account_type", "account_end", "no_end"]),
    ("Retrieve the latest transactions of my {account_type} account ending at {account_end}", ["account_type", "account_end", "no_end"]),
    ("Please verify my {account_type} account with the final sequence {account_end}", ["account_type", "account_end", "no_end"]),
    ("Find my {account_type} account where the number has the last sequence {account_end}", ["account_type", "account_end", "no_end"]),
    ("Look up my {account_type} account details where the number ends in {account_end}", ["account_type", "account_end", "no_end"]),
    ("Show me the last few transactions of my {account_type} account that concludes at {account_end}", ["account_type", "account_end", "no_end"]),
    ("Fetch my {account_type} account summary where the number closes at {account_end}", ["account_type", "account_end", "no_end"]),
    ("Can you confirm if my {account_type} account closes with {account_end} ?", ["account_type", "account_end", "no_end"]),
    ("Please check if my {account_type} account's last digits match {account_end}", ["account_type", "account_end", "no_end"]),
    ("Find details for my {account_type} account with the last sequence {account_end}", ["account_type", "account_end", "no_end"]),
    ("Can you fetch details for my {account_type} account that has the closing digits {account_end} ?", ["account_type", "account_end", "no_end"]),
    ("Retrieve my {account_type} account details for the number that ends with {account_end}", ["account_type", "account_end", "no_end"]),
    ("Show the balance of my {account_type} account whose number concludes at {account_end}", ["account_type", "account_end", "no_end"]),
    ("Please verify my {account_type} account with the last part being {account_end}", ["account_type", "account_end", "no_end"]),
    ("Look up my {account_type} account with a number closing in {account_end}", ["account_type", "account_end", "no_end"]),
    ("Can you find my {account_type} account where the number ends at {account_end} ?", ["account_type", "account_end", "no_end"]),
    ("Fetch all details for my {account_type} account which has its final digits as {account_end}", ["account_type", "account_end", "no_end"]),
    ("Show my {account_type} account summary for the one that ends in {account_end}", ["account_type", "account_end", "no_end"]),
    ("Please confirm if my {account_type} account ends in {account_end}", ["account_type", "account_end", "no_end"]),
    ("Get the recent transactions for my {account_type} account whose number concludes as {account_end}", ["account_type", "account_end", "no_end"]),
    ("Fetch details for my {account_type} account with the number closing as {account_end}", ["account_type", "account_end", "no_end"]),
    ("Show me my {account_type} account where the last part of the number is {account_end}", ["account_type", "account_end", "no_end"]),
    ("Find out if my {account_type} account's last part matches {account_end}", ["account_type", "account_end", "no_end"]),
    ("Can you look up my {account_type} account details with the number concluding in {account_end} ?", ["account_type", "account_end", "no_end"]),
    ("Tell me if my {account_type} account is the one that closes in {account_end}", ["account_type", "account_end", "no_end"])
    ],
    "type_start_end_combinations": [
         ("{account_type} account information starting with {account_start} and ending with {account_end} .", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("Show details for my {account_type} account that begins with {account_start} and concludes with {account_end} .", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("Retrieve information for a {account_type} account where the number starts with {account_start} and ends at {account_end} .", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("Can you fetch details for my {account_type} account that starts at {account_start} and closes at {account_end} ?", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("Provide information for my {account_type} account beginning with {account_start} and concluding at {account_end} .", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("Please show me the details of my {account_type} account that starts from {account_start} and finishes with {account_end} .", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("Fetch details for a {account_type} account where the number begins at {account_start} and ends at {account_end} .", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("I need information about my {account_type} account starting with {account_start} and ending at {account_end} .", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("Retrieve my {account_type} account details if it starts with {account_start} and concludes with {account_end} .", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("Can you display my {account_type} account details that start at {account_start} and end with {account_end} ?", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("Show my {account_type} account information where the number starts with {account_start} and concludes with {account_end} .", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("Please fetch my {account_type} account details if it begins at {account_start} and ends with {account_end} .", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("Retrieve the details of my {account_type} account that starts at {account_start} and ends in {account_end} .", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("Can you get my {account_type} account info for an account that starts at {account_start} and closes at {account_end} ?", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("Fetch the information of my {account_type} account beginning at {account_start} and finishing with {account_end} .", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("Show me the details of my {account_type} account where the number starts at {account_start} and ends at {account_end} .", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("I'd like to see my {account_type} account details if it starts with {account_start} and concludes with {account_end} .", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("Please provide my {account_type} account details for the account that starts at {account_start} and ends with {account_end} .", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("Fetch my {account_type} account summary for the one that begins at {account_start} and ends at {account_end} .", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("Can you retrieve my {account_type} account details where the number begins at {account_start} and concludes at {account_end} ?", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("Give me details of my {account_type} account that starts with {account_start} and ends in {account_end} .", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("Provide the information for my {account_type} account that begins with {account_start} and finishes with {account_end} .", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("Retrieve my {account_type} account summary where the number starts with {account_start} and concludes at {account_end} .", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("Show me my {account_type} account details if my account starts with {account_start} and ends in {account_end} .", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("Fetch the {account_type} account information for an account starting with {account_start} and ending at {account_end} .", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("Can you show details for my {account_type} account where the number starts at {account_start} and ends at {account_end} ?", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("Please provide my {account_type} account information if my account starts with {account_start} and ends at {account_end} .", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("I need the details for my {account_type} account that starts at {account_start} and concludes with {account_end} .", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("Give me the account information for my {account_type} account beginning at {account_start} and closing with {account_end} .", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("Fetch my {account_type} account details where the number begins at {account_start} and ends in {account_end} .", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("Can you retrieve the account summary for my {account_type} account beginning at {account_start} and concluding with {account_end} ?", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("Please display my {account_type} account details where the number starts at {account_start} and ends at {account_end} .", ["account_type", "account_start", "no_start", "account_end", "no_end"])
    ]
}

account_types = ["savings", "current", "checking", "business", "student"]
account_numbers = [f"{random.randint(10**15, 10**16-1)}" for _ in range(10000)]

START_INDICATORS = {"starting", "start","starts", "begins", "beginning", "begin", "initial"}
END_INDICATORS = {"ending", "end", "ends", "last", "final", "closing","concludes"}

def format_account(number):
    """Format account number into segments and return parts"""
    formatted = f"{number[:4]} {number[4:8]} {number[8:12]} {number[12:]}"
    return formatted, formatted.split()

def split_segment(segment):
    """Split 4-digit segment into two 2-digit parts"""
    return [segment[:2], segment[2:]]

def label_sentence(sentence, entities):
    """Enhanced labeling with sequential tagging and punctuation handling"""
    words = sentence.split()
    labels = ["O"] * len(words)
    cleaned_words = [word.strip(".,?!").lower() for word in words]

    # Label full account number with sequential tags
    if "account_no" in entities:
        acc_parts = [part.lower() for part in entities["account_no_parts"]]
        part_indices = []
        current_idx = 0

        for part in acc_parts:
            try:
                # Find next occurrence starting from current index
                found_idx = cleaned_words.index(part, current_idx)
                part_indices.append(found_idx)
                current_idx = found_idx + 1
            except ValueError:
                # Break if any part not found in sequence
                part_indices = []
                break

        if len(part_indices) == len(acc_parts):
            for i, idx in enumerate(part_indices):
                labels[idx] = "B-account_no" if i == 0 else "I-account_no"

    # Label account start segments (unchanged)
    if "account_start" in entities:
        start_parts = [p.lower() for p in entities["account_start_parts"]]
        for i in range(len(words) - len(start_parts) + 1):
            if cleaned_words[i:i+len(start_parts)] == start_parts:
                labels[i] = "B-account_start"
                for j in range(1, len(start_parts)):
                    labels[i+j] = "I-account_start"
                break

    # Label account end segments (unchanged)
    if "account_end" in entities:
        end_parts = [p.lower() for p in entities["account_end_parts"]]
        for i in range(len(words) - len(end_parts) + 1):
            if cleaned_words[i:i+len(end_parts)] == end_parts:
                labels[i] = "B-account_end"
                for j in range(1, len(end_parts)):
                    labels[i+j] = "I-account_end"
                break

    # Label account type (unchanged)
    if "account_type" in entities:
        acc_type = entities["account_type"].lower()
        for i, word in enumerate(cleaned_words):
            if word == acc_type and labels[i] == "O":
                labels[i] = "B-account_type"
                break

    # Label indicators (unchanged)
    for i, word in enumerate(cleaned_words):
        if word in START_INDICATORS and labels[i] == "O":
            labels[i] = "B-no_start"
        elif word in END_INDICATORS and labels[i] == "O":
            labels[i] = "B-no_end"

    return words, labels

# Generate the complete dataset (unchanged)
def generate_full_dataset(samples_per_category=600):
    """Generate consolidated dataset with all categories"""
    full_dataset = []
    label_counter = Counter()
    sentence_id = 1

    for category, templates in template_categories.items():
        print(f"Processing category: {category}")

        for _ in range(samples_per_category):
            template, required_entities = random.choice(templates)
            base_account = random.choice(account_numbers)

            # Generate account components (unchanged)
            formatted_acc, acc_parts = format_account(base_account)
            account_start = base_account[:4]
            account_end = base_account[-4:]

            account_data = {
                "account_type": random.choice(account_types),
                "account_no": formatted_acc,
                "account_no_parts": acc_parts,
                "account_start": " ".join(split_segment(account_start)),
                "account_start_parts": split_segment(account_start),
                "account_end": " ".join(split_segment(account_end)),
                "account_end_parts": split_segment(account_end)
            }

            try:
                sentence = template.format(**{
                    k: v for k, v in account_data.items()
                    if k in required_entities and k != "account_no_parts"
                })
                words, labels = label_sentence(sentence, account_data)
                label_counter.update(labels)

                # Add to dataset (unchanged)
                for word, label in zip(words, labels):
                    full_dataset.append([
                        sentence_id,
                        "get_account_info()",
                        word,
                        label
                    ])

                sentence_id += 1

            except KeyError as e:
                print(f"Skipping template due to missing key: {e}")
                continue

    return full_dataset, label_counter

# Generate and save dataset (unchanged)
dataset, label_counts = generate_full_dataset()

with open("entity_account_info_dataset.csv", "w", newline="", encoding="utf-8") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(["Sentence_ID", "Intent", "Word", "Label"])
    writer.writerows(dataset)

print("\nDataset generation complete!")
print(f"Total sentences generated: {dataset[-1][0] if dataset else 0}")
print(f"Total word entries: {len(dataset)}")
print("\nLabel distribution:")
for label, count in label_counts.most_common():
    print(f"{label}: {count}")
print(f"\nDataset saved to 'entity_account_info_dataset.csv'")