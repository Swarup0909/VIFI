import random
import csv
from collections import Counter

# Template categories with entity patterns (unchanged)
template_categories = {
    "account_no_only": [
        ("What's the balance for account {account_no} ?", ["account_no"]),
    ("Show me the balance of account {account_no} .", ["account_no"]),
    ("Current balance for account {account_no} ?", ["account_no"]),
    ("How much is in account {account_no} ?", ["account_no"]),
    ("Check balance for account {account_no} .", ["account_no"]),
    ("Account {account_no} balance ?", ["account_no"]),
    ("What's the current amount in account {account_no} ?", ["account_no"]),
    ("Display balance for {account_no} .", ["account_no"]),
    ("Can I get the balance for account {account_no} ?", ["account_no"]),
    ("Balance inquiry for account {account_no} .", ["account_no"]),
    ("I need the balance of account {account_no} .", ["account_no"]),
    ("Tell me the current balance of account {account_no} .", ["account_no"]),
    ("Fetch the balance for account {account_no} .", ["account_no"]),
    ("How much money is available in account {account_no} ?", ["account_no"]),
    ("What’s my account {account_no} balance ?", ["account_no"]),
    ("Please check the balance for account {account_no} .", ["account_no"]),
    ("Give me the latest balance of account {account_no} .", ["account_no"]),
    ("Can you tell me the balance for account {account_no} ?", ["account_no"]),
    ("I'd like to know the balance of account {account_no} .", ["account_no"]),
    ("Check my account {account_no} balance now .", ["account_no"]),
    ("How much do I have in account {account_no} ?", ["account_no"]),
    ("Give me an update on my balance for account {account_no} .", ["account_no"]),
    ("What’s left in account {account_no} ?", ["account_no"]),
    ("Provide the current balance for account {account_no} .", ["account_no"]),
    ("What’s the total amount in my account {account_no} ?", ["account_no"]),
    ("How much funds are in account {account_no} ?", ["account_no"]),
    ("Can you fetch the latest balance for account {account_no} ?", ["account_no"]),
    ("Check available funds in account {account_no} .", ["account_no"]),
    ("Tell me how much is in my account {account_no} .", ["account_no"]),
    ("Retrieve balance for account {account_no} .", ["account_no"]),
    ("I need an account balance check for {account_no} .", ["account_no"]),
    ("Check my current funds in account {account_no} .", ["account_no"]),
    ("Confirm the balance for account {account_no} .", ["account_no"]),
    ("Give me my account {account_no} balance summary .", ["account_no"]),
    ("What’s the available balance in account {account_no} ?", ["account_no"]),
    ("Tell me the exact balance in my account {account_no} .", ["account_no"]),
    ("I need to check how much is left in account {account_no} .", ["account_no"]),
    ("Pull up the latest balance for account {account_no} .", ["account_no"]),
    ("Get me the available funds for account {account_no} .", ["account_no"]),
    ("How much do I currently have in account {account_no} ?", ["account_no"]),
    ("Please display the balance of account {account_no} .", ["account_no"]),
    ("Can you check and show my account {account_no} balance ?", ["account_no"]),
    ("Let me know the remaining balance in account {account_no} .", ["account_no"]),
    ("How much can I withdraw from account {account_no} ?", ["account_no"]),
    ("How much money is in my account {account_no} right now?", ["account_no"]),
    ("Tell me my available account balance for {account_no} .", ["account_no"]),
    ("Pull my balance details for account {account_no} .", ["account_no"]),
    ("Look up my current balance for account {account_no} .", ["account_no"]),
    ("I want to see the latest balance for account {account_no} .", ["account_no"]),
    ("How much cash is present in my account {account_no} ?", ["account_no"]),
    ("Give me a balance report for account {account_no} .", ["account_no"])
    ],
    "account_type_only": [
        ("What's my {account_type} account balance ?", ["account_type"]),
    ("Show balance for my {account_type} account .", ["account_type"]),
    ("Current balance in {account_type} account ?", ["account_type"]),
    ("How much is in my {account_type} account ?", ["account_type"]),
    ("Check {account_type} account balance .", ["account_type"]),
    ("Balance for {account_type} account ?", ["account_type"]),
    ("Display {account_type} account funds .", ["account_type"]),
    ("What's the available balance in my {account_type} account ?", ["account_type"]),
    ("Can you show my {account_type} account balance ?", ["account_type"]),
    ("Available funds in {account_type} account ?", ["account_type"]),
    ("I need the balance for my {account_type} account .", ["account_type"]),
    ("Tell me the balance of my {account_type} account .", ["account_type"]),
    ("Fetch the balance for my {account_type} account .", ["account_type"]),
    ("How much money do I have in my {account_type} account ?", ["account_type"]),
    ("What’s my latest {account_type} account balance ?", ["account_type"]),
    ("Please check the balance of my {account_type} account .", ["account_type"]),
    ("Give me the most recent balance of my {account_type} account .", ["account_type"]),
    ("Can you tell me the current balance in my {account_type} account ?", ["account_type"]),
    ("I'd like to know how much is in my {account_type} account .", ["account_type"]),
    ("Check my {account_type} account balance now .", ["account_type"]),
    ("How much do I currently have in my {account_type} account ?", ["account_type"]),
    ("Give me an update on my {account_type} account balance .", ["account_type"]),
    ("What’s left in my {account_type} account ?", ["account_type"]),
    ("Provide the current balance of my {account_type} account .", ["account_type"]),
    ("What’s the total amount in my {account_type} account ?", ["account_type"]),
    ("How much money is available in my {account_type} account ?", ["account_type"]),
    ("Can you fetch the latest balance for my {account_type} account ?", ["account_type"]),
    ("Check available funds in my {account_type} account .", ["account_type"]),
    ("Tell me how much is in my {account_type} account right now .", ["account_type"]),
    ("Retrieve balance details for my {account_type} account .", ["account_type"]),
    ("I need an account balance check for my {account_type} account .", ["account_type"]),
    ("Check my current funds in my {account_type} account .", ["account_type"]),
    ("Confirm the balance for my {account_type} account .", ["account_type"]),
    ("Give me my {account_type} account balance summary .", ["account_type"]),
    ("What’s the available balance in my {account_type} account today?", ["account_type"]),
    ("Tell me the exact balance in my {account_type} account .", ["account_type"]),
    ("I need to check how much is left in my {account_type} account .", ["account_type"]),
    ("Pull up the latest balance for my {account_type} account .", ["account_type"]),
    ("Get me the available funds in my {account_type} account .", ["account_type"]),
    ("How much money do I have left in my {account_type} account ?", ["account_type"]),
    ("Please display the balance of my {account_type} account .", ["account_type"]),
    ("Can you check and show my {account_type} account balance ?", ["account_type"]),
    ("Let me know the remaining balance in my {account_type} account .", ["account_type"]),
    ("How much can I withdraw from my {account_type} account ?", ["account_type"]),
    ("How much money is in my {account_type} account at the moment ?", ["account_type"]),
    ("Tell me my available balance in my {account_type} account .", ["account_type"]),
    ("Pull my balance details for my {account_type} account .", ["account_type"]),
    ("Look up my current balance for my {account_type} account .", ["account_type"]),
    ("I want to see the latest balance for my {account_type} account .", ["account_type"]),
    ("How much cash is present in my {account_type} account ?", ["account_type"]),
    ("Give me a balance report for my {account_type} account .", ["account_type"])
    ],
    "start_combinations": [
        ("Balance for account starting {account_start} .", ["account_start", "no_start"]),
    ("Show funds in account beginning {account_start} .", ["account_start", "no_start"]),
    ("What's the balance for account starting {account_start} ?", ["account_start", "no_start"]),
    ("Check balance for account starting with {account_start} .", ["account_start", "no_start"]),
    ("Amount available in account that starts with {account_start} .", ["account_start", "no_start"]),
    ("Display balance for account starting {account_start} .", ["account_start", "no_start"]),
    ("Current balance for account beginning {account_start} .", ["account_start", "no_start"]),
    ("How much is in the account starting {account_start} ?", ["account_start", "no_start"]),
    ("Balance inquiry for account starting with {account_start} .", ["account_start", "no_start"]),
    ("Available funds in account starting {account_start} .", ["account_start", "no_start"]),
    ("I need the balance for my account starting {account_start} .", ["account_start", "no_start"]),
    ("Tell me the balance of my account that starts with {account_start} .", ["account_start", "no_start"]),
    ("Fetch the balance for my account beginning {account_start} .", ["account_start", "no_start"]),
    ("How much money do I have in the account starting {account_start} ?", ["account_start", "no_start"]),
    ("What’s the latest balance for my account that starts with {account_start} ?", ["account_start", "no_start"]),
    ("Please check the balance of my account beginning {account_start} .", ["account_start", "no_start"]),
    ("Give me the most recent balance for my account that starts with {account_start} .", ["account_start", "no_start"]),
    ("Can you tell me the current balance in my account starting {account_start} ?", ["account_start", "no_start"]),
    ("I'd like to know how much is in my account that begins with {account_start} .", ["account_start", "no_start"]),
    ("Check my account balance for the account starting {account_start} .", ["account_start", "no_start"]),
    ("How much do I currently have in my account that starts with {account_start} ?", ["account_start", "no_start"]),
    ("Give me an update on my account balance for the account beginning {account_start} .", ["account_start", "no_start"]),
    ("What’s left in my account starting {account_start} ?", ["account_start", "no_start"]),
    ("Provide the current balance of my account that starts with {account_start} .", ["account_start", "no_start"]),
    ("What’s the total amount in my account starting {account_start} ?", ["account_start", "no_start"]),
    ("How much money is available in my account that starts with {account_start} ?", ["account_start", "no_start"]),
    ("Can you fetch the latest balance for my account starting {account_start} ?", ["account_start", "no_start"]),
    ("Check available funds in my account that begins with {account_start} .", ["account_start", "no_start"]),
    ("Tell me how much is in my account that starts with {account_start} right now .", ["account_start", "no_start"]),
    ("Retrieve balance details for my account starting {account_start} .", ["account_start", "no_start"]),
    ("I need an account balance check for my account beginning {account_start} .", ["account_start", "no_start"]),
    ("Check my current funds in my account that starts with {account_start} .", ["account_start", "no_start"]),
    ("Confirm the balance for my account beginning {account_start} .", ["account_start", "no_start"]),
    ("Give me my account balance summary for the account starting {account_start} .", ["account_start", "no_start"]),
    ("What’s the available balance in my account that begins with {account_start} ?", ["account_start", "no_start"]),
    ("Tell me the exact balance in my account that starts with {account_start} .", ["account_start", "no_start"]),
    ("I need to check how much is left in my account starting {account_start} .", ["account_start", "no_start"]),
    ("Pull up the latest balance for my account that begins with {account_start} .", ["account_start", "no_start"]),
    ("Get me the available funds in my account starting {account_start} .", ["account_start", "no_start"]),
    ("How much money do I have left in my account that begins with {account_start} ?", ["account_start", "no_start"]),
    ("Please display the balance of my account starting {account_start} .", ["account_start", "no_start"]),
    ("Can you check and show my account balance for the account beginning {account_start} ?", ["account_start", "no_start"]),
    ("Let me know the remaining balance in my account starting {account_start} .", ["account_start", "no_start"]),
    ("How much can I withdraw from my account that starts with {account_start} ?", ["account_start", "no_start"]),
    ("How much money is in my account that begins with {account_start} at the moment ?", ["account_start", "no_start"]),
    ("Tell me my available balance in my account starting {account_start} .", ["account_start", "no_start"]),
    ("Pull my balance details for my account that starts with {account_start} .", ["account_start", "no_start"]),
    ("Look up my current balance for my account beginning {account_start} .", ["account_start", "no_start"]),
    ("I want to see the latest balance for my account that starts with {account_start} .", ["account_start", "no_start"]),
    ("How much cash is present in my account that begins with {account_start} ?", ["account_start", "no_start"]),
    ("Give me a balance report for my account that starts with {account_start} .", ["account_start", "no_start"])
    ],
    "end_combinations": [
        ("Balance for account ending {account_end} .", ["account_end", "no_end"]),
    ("Show funds in account closing with {account_end} .", ["account_end", "no_end"]),
    ("What's the balance for account ending {account_end} ?", ["account_end", "no_end"]),
    ("Check balance for account ending with {account_end} .", ["account_end", "no_end"]),
    ("Amount available in account that ends with {account_end} .", ["account_end", "no_end"]),
    ("Display balance for account ending {account_end} .", ["account_end", "no_end"]),
    ("Current balance for account concluding with {account_end} .", ["account_end", "no_end"]),
    ("How much is in the account ending {account_end} ?", ["account_end", "no_end"]),
    ("Balance inquiry for account ending with {account_end} .", ["account_end", "no_end"]),
    ("Available funds in account ending {account_end} .", ["account_end", "no_end"]),
    ("I need the balance for my account ending {account_end} .", ["account_end", "no_end"]),
    ("Tell me the balance of my account that ends with {account_end} .", ["account_end", "no_end"]),
    ("Fetch the balance for my account concluding with {account_end} .", ["account_end", "no_end"]),
    ("How much money do I have in the account ending {account_end} ?", ["account_end", "no_end"]),
    ("What’s the latest balance for my account that ends with {account_end} ?", ["account_end", "no_end"]),
    ("Please check the balance of my account finishing with {account_end} .", ["account_end", "no_end"]),
    ("Give me the most recent balance for my account that ends with {account_end} .", ["account_end", "no_end"]),
    ("Can you tell me the current balance in my account ending {account_end} ?", ["account_end", "no_end"]),
    ("I'd like to know how much is in my account that concludes with {account_end} .", ["account_end", "no_end"]),
    ("Check my account balance for the account ending {account_end} .", ["account_end", "no_end"]),
    ("How much do I currently have in my account that ends with {account_end} ?", ["account_end", "no_end"]),
    ("Give me an update on my account balance for the account concluding {account_end} .", ["account_end", "no_end"]),
    ("What’s left in my account ending {account_end} ?", ["account_end", "no_end"]),
    ("Provide the current balance of my account that ends with {account_end} .", ["account_end", "no_end"]),
    ("What’s the total amount in my account ending {account_end} ?", ["account_end", "no_end"]),
    ("How much money is available in my account that ends with {account_end} ?", ["account_end", "no_end"]),
    ("Can you fetch the latest balance for my account ending {account_end} ?", ["account_end", "no_end"]),
    ("Check available funds in my account that concludes with {account_end} .", ["account_end", "no_end"]),
    ("Tell me how much is in my account that ends with {account_end} right now .", ["account_end", "no_end"]),
    ("Retrieve balance details for my account ending {account_end} .", ["account_end", "no_end"]),
    ("I need an account balance check for my account finishing with {account_end} .", ["account_end", "no_end"]),
    ("Check my current funds in my account that ends with {account_end} .", ["account_end", "no_end"]),
    ("Confirm the balance for my account concluding with {account_end} .", ["account_end", "no_end"]),
    ("Give me my account balance summary for the account ending {account_end} .", ["account_end", "no_end"]),
    ("What’s the available balance in my account that ends with {account_end} ?", ["account_end", "no_end"]),
    ("Tell me the exact balance in my account that ends with {account_end} .", ["account_end", "no_end"]),
    ("I need to check how much is left in my account ending {account_end} .", ["account_end", "no_end"]),
    ("Pull up the latest balance for my account that finishes with {account_end} .", ["account_end", "no_end"]),
    ("Get me the available funds in my account ending {account_end} .", ["account_end", "no_end"]),
    ("How much money do I have left in my account that concludes with {account_end} ?", ["account_end", "no_end"]),
    ("Please display the balance of my account ending {account_end} .", ["account_end", "no_end"]),
    ("Can you check and show my account balance for the account finishing with {account_end} ?", ["account_end", "no_end"]),
    ("Let me know the remaining balance in my account ending {account_end} .", ["account_end", "no_end"]),
    ("How much can I withdraw from my account that ends with {account_end} ?", ["account_end", "no_end"]),
    ("How much money is in my account that concludes with {account_end} at the moment ?", ["account_end", "no_end"]),
    ("Tell me my available balance in my account ending {account_end} .", ["account_end", "no_end"]),
    ("Pull my balance details for my account that ends with {account_end} .", ["account_end", "no_end"]),
    ("Look up my current balance for my account finishing with {account_end} .", ["account_end", "no_end"]),
    ("I want to see the latest balance for my account that ends with {account_end} .", ["account_end", "no_end"]),
    ("How much cash is present in my account that concludes with {account_end} ?", ["account_end", "no_end"]),
    ("Give me a balance report for my account that ends with {account_end} .", ["account_end", "no_end"])
    ],
    "type_start_combinations": [
        ("{account_type} account starting {account_start} balance .", ["account_type", "account_start", "no_start"]),
    ("Show balance for {account_type} account beginning {account_start} .", ["account_type", "account_start", "no_start"]),
    ("Current balance in {account_type} account starting {account_start} .", ["account_type", "account_start", "no_start"]),
    ("Check {account_type} account balance starting with {account_start} .", ["account_type", "account_start", "no_start"]),
    ("Available funds in {account_type} account beginning {account_start} .", ["account_type", "account_start", "no_start"]),
    ("What's the balance for my {account_type} account starting {account_start} ?", ["account_type", "account_start", "no_start"]),
    ("Display {account_type} account balance starting with {account_start} .", ["account_type", "account_start", "no_start"]),
    ("Amount in {account_type} account that starts with {account_start} .", ["account_type", "account_start", "no_start"]),
    ("Balance inquiry for {account_type} account starting {account_start} .", ["account_type", "account_start", "no_start"]),
    ("How much is in my {account_type} account starting {account_start} ?", ["account_type", "account_start", "no_start"]),
    ("Check my {account_type} account balance for account beginning {account_start} .", ["account_type", "account_start", "no_start"]),
    ("How much money is in my {account_type} account starting {account_start} ?", ["account_type", "account_start", "no_start"]),
    ("Give me the current balance of my {account_type} account that starts with {account_start} .", ["account_type", "account_start", "no_start"]),
    ("Retrieve balance details for my {account_type} account starting {account_start} .", ["account_type", "account_start", "no_start"]),
    ("Can you show the balance for my {account_type} account beginning with {account_start} ?", ["account_type", "account_start", "no_start"]),
    ("I need the latest balance for my {account_type} account that starts with {account_start} .", ["account_type", "account_start", "no_start"]),
    ("Tell me how much money is in my {account_type} account beginning {account_start} .", ["account_type", "account_start", "no_start"]),
    ("Available funds in my {account_type} account starting {account_start} .", ["account_type", "account_start", "no_start"]),
    ("Check the amount in my {account_type} account that begins with {account_start} .", ["account_type", "account_start", "no_start"]),
    ("What’s my {account_type} account balance for the one that starts with {account_start} ?", ["account_type", "account_start", "no_start"]),
    ("Pull up the latest balance for my {account_type} account starting {account_start} .", ["account_type", "account_start", "no_start"]),
    ("Can you fetch the balance of my {account_type} account that starts with {account_start} ?", ["account_type", "account_start", "no_start"]),
    ("Give me a report on my {account_type} account balance for the one starting {account_start} .", ["account_type", "account_start", "no_start"]),
    ("I need to check my {account_type} account balance for the one that begins with {account_start} .", ["account_type", "account_start", "no_start"]),
    ("Please tell me the current balance in my {account_type} account that starts with {account_start} .", ["account_type", "account_start", "no_start"]),
    ("Fetch my {account_type} account balance where the account starts with {account_start} .", ["account_type", "account_start", "no_start"]),
    ("Check available funds in my {account_type} account beginning with {account_start} .", ["account_type", "account_start", "no_start"]),
    ("Tell me how much is available in my {account_type} account that starts with {account_start} .", ["account_type", "account_start", "no_start"]),
    ("I want to see the balance in my {account_type} account that starts with {account_start} .", ["account_type", "account_start", "no_start"]),
    ("How much can I withdraw from my {account_type} account that begins with {account_start} ?", ["account_type", "account_start", "no_start"]),
    ("What’s the available balance in my {account_type} account that starts with {account_start} ?", ["account_type", "account_start", "no_start"]),
    ("How much money is in my {account_type} account that starts with {account_start} at the moment ?", ["account_type", "account_start", "no_start"]),
    ("Tell me my available balance in my {account_type} account that starts with {account_start} .", ["account_type", "account_start", "no_start"]),
    ("Check my {account_type} account balance where the account begins with {account_start} .", ["account_type", "account_start", "no_start"]),
    ("Look up my current balance for my {account_type} account that starts with {account_start} .", ["account_type", "account_start", "no_start"]),
    ("I need to confirm the balance in my {account_type} account that begins with {account_start} .", ["account_type", "account_start", "no_start"]),
    ("Tell me the latest balance for my {account_type} account starting {account_start} .", ["account_type", "account_start", "no_start"]),
    ("What’s the total amount in my {account_type} account that starts with {account_start} ?", ["account_type", "account_start", "no_start"]),
    ("How much money is available in my {account_type} account starting {account_start} ?", ["account_type", "account_start", "no_start"]),
    ("Check my account funds for my {account_type} account that starts with {account_start} .", ["account_type", "account_start", "no_start"]),
    ("How much do I currently have in my {account_type} account that starts with {account_start} ?", ["account_type", "account_start", "no_start"]),
    ("Get me the available funds in my {account_type} account that starts with {account_start} .", ["account_type", "account_start", "no_start"]),
    ("Tell me my account balance for my {account_type} account beginning {account_start} .", ["account_type", "account_start", "no_start"]),
    ("Fetch the balance for my {account_type} account that starts with {account_start} .", ["account_type", "account_start", "no_start"]),
    ("I need a balance inquiry for my {account_type} account that starts with {account_start} .", ["account_type", "account_start", "no_start"]),
    ("Can you provide the latest balance for my {account_type} account starting {account_start} ?", ["account_type", "account_start", "no_start"]),
    ("Tell me my remaining balance in my {account_type} account that starts with {account_start} .", ["account_type", "account_start", "no_start"]),
    ("Display the latest balance for my {account_type} account beginning {account_start} .", ["account_type", "account_start", "no_start"]),
    ("I want to check my available balance in my {account_type} account that starts with {account_start} .", ["account_type", "account_start", "no_start"])
    ],
    "type_end_combinations": [
        ("{account_type} account ending {account_end} balance .", ["account_type", "account_end", "no_end"]),
    ("Show balance for {account_type} account closing with {account_end} .", ["account_type", "account_end", "no_end"]),
    ("Current balance in {account_type} account ending {account_end} .", ["account_type", "account_end", "no_end"]),
    ("Check {account_type} account balance ending with {account_end} .", ["account_type", "account_end", "no_end"]),
    ("Available funds in {account_type} account ending {account_end} .", ["account_type", "account_end", "no_end"]),
    ("What's the balance for my {account_type} account ending {account_end} ?", ["account_type", "account_end", "no_end"]),
    ("Display {account_type} account balance ending with {account_end} .", ["account_type", "account_end", "no_end"]),
    ("Amount in {account_type} account that ends with {account_end} .", ["account_type", "account_end", "no_end"]),
    ("Balance inquiry for {account_type} account ending {account_end} .", ["account_type", "account_end", "no_end"]),
    ("How much is in my {account_type} account ending {account_end} ?", ["account_type", "account_end", "no_end"]),
    ("Check my {account_type} account balance for account ending {account_end} .", ["account_type", "account_end", "no_end"]),
    ("How much money is in my {account_type} account ending {account_end} ?", ["account_type", "account_end", "no_end"]),
    ("Give me the current balance of my {account_type} account that ends with {account_end} .", ["account_type", "account_end", "no_end"]),
    ("Retrieve balance details for my {account_type} account ending {account_end} .", ["account_type", "account_end", "no_end"]),
    ("Can you show the balance for my {account_type} account ending with {account_end} ?", ["account_type", "account_end", "no_end"]),
    ("I need the latest balance for my {account_type} account that ends with {account_end} .", ["account_type", "account_end", "no_end"]),
    ("Tell me how much money is in my {account_type} account ending {account_end} .", ["account_type", "account_end", "no_end"]),
    ("Available funds in my {account_type} account ending {account_end} .", ["account_type", "account_end", "no_end"]),
    ("Check the amount in my {account_type} account that ends with {account_end} .", ["account_type", "account_end", "no_end"]),
    ("What’s my {account_type} account balance for the one that ends with {account_end} ?", ["account_type", "account_end", "no_end"]),
    ("Pull up the latest balance for my {account_type} account ending {account_end} .", ["account_type", "account_end", "no_end"]),
    ("Can you fetch the balance of my {account_type} account that ends with {account_end} ?", ["account_type", "account_end", "no_end"]),
    ("Give me a report on my {account_type} account balance for the one ending {account_end} .", ["account_type", "account_end", "no_end"]),
    ("I need to check my {account_type} account balance for the one that ends with {account_end} .", ["account_type", "account_end", "no_end"]),
    ("Please tell me the current balance in my {account_type} account that ends with {account_end} .", ["account_type", "account_end", "no_end"]),
    ("Fetch my {account_type} account balance where the account ends with {account_end} .", ["account_type", "account_end", "no_end"]),
    ("Check available funds in my {account_type} account ending with {account_end} .", ["account_type", "account_end", "no_end"]),
    ("Tell me how much is available in my {account_type} account that ends with {account_end} .", ["account_type", "account_end", "no_end"]),
    ("I want to see the balance in my {account_type} account that ends with {account_end} .", ["account_type", "account_end", "no_end"]),
    ("How much can I withdraw from my {account_type} account that ends with {account_end} ?", ["account_type", "account_end", "no_end"]),
    ("What’s the available balance in my {account_type} account that ends with {account_end} ?", ["account_type", "account_end", "no_end"]),
    ("How much money is in my {account_type} account that ends with {account_end} at the moment ?", ["account_type", "account_end", "no_end"]),
    ("Tell me my available balance in my {account_type} account that ends with {account_end} .", ["account_type", "account_end", "no_end"]),
    ("Check my {account_type} account balance where the account ends with {account_end} .", ["account_type", "account_end", "no_end"]),
    ("Look up my current balance for my {account_type} account that ends with {account_end} .", ["account_type", "account_end", "no_end"]),
    ("I need to confirm the balance in my {account_type} account that ends with {account_end} .", ["account_type", "account_end", "no_end"]),
    ("Tell me the latest balance for my {account_type} account ending {account_end} .", ["account_type", "account_end", "no_end"]),
    ("What’s the total amount in my {account_type} account that ends with {account_end} ?", ["account_type", "account_end", "no_end"]),
    ("How much money is available in my {account_type} account ending {account_end} ?", ["account_type", "account_end", "no_end"]),
    ("Check my account funds for my {account_type} account that ends with {account_end} .", ["account_type", "account_end", "no_end"]),
    ("How much do I currently have in my {account_type} account that ends with {account_end} ?", ["account_type", "account_end", "no_end"]),
    ("Get me the available funds in my {account_type} account that ends with {account_end} .", ["account_type", "account_end", "no_end"]),
    ("Tell me my account balance for my {account_type} account ending {account_end} .", ["account_type", "account_end", "no_end"]),
    ("Fetch the balance for my {account_type} account that ends with {account_end} .", ["account_type", "account_end", "no_end"]),
    ("I need a balance inquiry for my {account_type} account that ends with {account_end} .", ["account_type", "account_end", "no_end"]),
    ("Can you provide the latest balance for my {account_type} account ending {account_end} ?", ["account_type", "account_end", "no_end"]),
    ("Tell me my remaining balance in my {account_type} account that ends with {account_end} .", ["account_type", "account_end", "no_end"]),
    ("Display the latest balance for my {account_type} account ending {account_end} .", ["account_type", "account_end", "no_end"]),
    ("I want to check my available balance in my {account_type} account that ends with {account_end} .", ["account_type", "account_end", "no_end"])
    ],
    "type_start_end_combinations": [
        ("Balance for {account_type} account starting {account_start} and ending {account_end} .", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("Show funds in {account_type} account beginning {account_start} and closing {account_end} .", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("Current balance for {account_type} account starting {account_start} ending {account_end} .", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("Check {account_type} account balance starting {account_start} and ending {account_end} .", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("Available amount in {account_type} account that starts with {account_start} and ends with {account_end} .", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("What's the balance for my {account_type} account starting {account_start} and ending {account_end} ?", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("Display {account_type} account funds starting {account_start} and concluding {account_end} .", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("Balance inquiry for {account_type} account beginning {account_start} and ending {account_end} .", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("How much is in the {account_type} account starting {account_start} and closing {account_end} ?", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("Total funds in {account_type} account starting {account_start} and ending {account_end} .", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("Show the available balance for my {account_type} account starting with {account_start} and ending {account_end} .", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("I need to check my {account_type} account balance that starts with {account_start} and ends with {account_end} .", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("Fetch the balance for my {account_type} account with starting digits {account_start} and ending {account_end} .", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("Tell me the amount in my {account_type} account that starts with {account_start} and ends with {account_end} .", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("How much money is in my {account_type} account that starts with {account_start} and closes with {account_end} ?", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("Give me the latest balance for my {account_type} account that begins with {account_start} and ends with {account_end} .", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("Can you show me the balance of my {account_type} account that starts with {account_start} and ends with {account_end} ?", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("Check the balance of my {account_type} account that has starting digits {account_start} and ends with {account_end} .", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("Retrieve my balance for {account_type} account beginning with {account_start} and ending {account_end} .", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("What's my current balance for my {account_type} account that starts with {account_start} and ends with {account_end} ?", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("Pull up the latest balance for my {account_type} account that begins with {account_start} and closes with {account_end} .", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("Please display the funds available in my {account_type} account that starts with {account_start} and ends with {account_end} .", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("How much do I have in my {account_type} account starting with {account_start} and ending with {account_end} ?", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("Show me my {account_type} account balance that starts with {account_start} and ends with {account_end} .", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("Tell me the remaining balance in my {account_type} account that starts with {account_start} and ends with {account_end} .", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("Can you fetch the amount in my {account_type} account that begins with {account_start} and closes with {account_end} ?", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("I need a quick balance inquiry for my {account_type} account that starts with {account_start} and ends with {account_end} .", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("How much money is left in my {account_type} account that starts with {account_start} and ends with {account_end} ?", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("Give me the balance details for my {account_type} account beginning with {account_start} and ending {account_end} .", ["account_type", "account_start", "no_start", "account_end", "no_end"]),
    ("Check the available funds in my {account_type} account that starts with {account_start} and ends with {account_end} .", ["account_type", "account_start", "no_start", "account_end", "no_end"])
    ]
}

account_types = ["savings", "current", "checking", "business", "student"]
account_numbers = [f"{random.randint(10**15, 10**16-1)}" for _ in range(10000)]

START_INDICATORS = {"starting", "start","starts", "begins", "beginning", "begin", "initial"}
END_INDICATORS = {"ending", "end", "ends", "last", "final", "closing","concluding"}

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
                      "get_account_balance()",  # Changed from get_account_info()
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

with open("entity_get_account_balance_dataset.csv", "w", newline="", encoding="utf-8") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(["Sentence_ID", "Intent", "Word", "Label"])
    writer.writerows(dataset)

print("\nDataset generation complete!")
print(f"Total sentences generated: {dataset[-1][0] if dataset else 0}")
print(f"Total word entries: {len(dataset)}")
print("\nLabel distribution:")
for label, count in label_counts.most_common():
    print(f"{label}: {count}")
print(f"\nDataset saved to 'entity_get_account_balance_dataset.csv'")