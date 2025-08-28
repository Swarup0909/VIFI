import random
import csv
from collections import Counter
from datetime import datetime

# Template categories for transaction history
template_categories = {
    "basic_account": [
    ("Show transactions for account {account_no} .", ["account_no"]),
    ("Display transaction history of {account_no} .", ["account_no"]),
    ("List all transactions for my account {account_no} .", ["account_no"]),
    ("Fetch transactions for account {account_no} .", ["account_no"]),
    ("Account {account_no} transaction history .", ["account_no"]),
    ("Get payment history for account {account_no} .", ["account_no"]),
    ("Transaction records for account {account_no} .", ["account_no"]),
    ("Show me all transactions from account number {account_no} .", ["account_no"]),
    ("View activity in account {account_no} .", ["account_no"]),
    ("Export transactions for {account_no} .", ["account_no"]),
    ("I need the transaction history for account {account_no} .", ["account_no"]),
    ("Can you show me all transactions for {account_no} ?", ["account_no"]),
    ("Retrieve transaction details for account {account_no} .", ["account_no"]),
    ("Please list the transactions from my account {account_no} .", ["account_no"]),
    ("I want to see the past transactions for {account_no} .", ["account_no"]),
    ("Give me a summary of transactions for {account_no} .", ["account_no"]),
    ("Show recent transactions for account {account_no} .", ["account_no"]),
    ("What are the latest transactions for {account_no} ?", ["account_no"]),
    ("Pull up transaction records for my account {account_no} .", ["account_no"]),
    ("Check the payment history of account {account_no} .", ["account_no"]),
    ("I need to review my transaction logs for {account_no} .", ["account_no"]),
    ("Show my account statement for {account_no} .", ["account_no"]),
    ("Can you list all debits and credits for account {account_no} ?", ["account_no"]),
    ("Retrieve my banking history for account {account_no} .", ["account_no"]),
    ("Provide a list of recent activities for account {account_no} .", ["account_no"]),
    ("Download transaction history for account {account_no} .", ["account_no"]),
    ("Check all transfers made from account {account_no} .", ["account_no"]),
    ("Show all deposits and withdrawals for account {account_no} .", ["account_no"]),
    ("I need a breakdown of transactions for {account_no} .", ["account_no"]),
    ("View all past payments from account {account_no} .", ["account_no"]),
    ("Give me an overview of transactions for {account_no} .", ["account_no"]),
    ("Show me all my banking activity for {account_no} .", ["account_no"]),
    ("How can I access my account {account_no} transaction log ?", ["account_no"]),
    ("I want to see my latest spending from {account_no} .", ["account_no"]),
    ("Show all outgoing payments from account {account_no} .", ["account_no"]),
    ("Display my full banking statement for account {account_no} .", ["account_no"]),
    ("Fetch all expenses and income for {account_no} .", ["account_no"]),
    ("Check the list of debits from account {account_no} .", ["account_no"]),
    ("View all money transfers from my account {account_no} .", ["account_no"]),
    ("What transactions have been made on account {account_no} ?", ["account_no"]),
    ("Fetch a report of my transactions from account number {account_no} .", ["account_no"]),
    ("Provide a history of all transactions from account number {account_no} .", ["account_no"]),
    ("I need my spending summary for account number {account_no} .", ["account_no"]),
    ("Look up all my purchases from account {account_no} .", ["account_no"]),
    ("How can I check my transaction logs for account {account_no} ?", ["account_no"]),
    ("Show the full banking statement for account {account_no} .", ["account_no"]),
    ("Tell me all the recent transactions from account {account_no} .", ["account_no"]),
    ("Give me a detailed log of transactions for {account_no} .", ["account_no"]),
    ("List all financial activities for account {account_no} .", ["account_no"]),
    ("Show every debit and credit for account {account_no} .", ["account_no"]),
    ("Retrieve transaction history up to today for account {account_no} .", ["account_no"])
    ],
    "time_bound": [
    ("Show transactions for account {account_no} .", ["account_no"]),
    ("Display transaction history of {account_no} .", ["account_no"]),
    ("List all transactions for my account {account_no} .", ["account_no"]),
    ("Fetch transactions for account {account_no} .", ["account_no"]),
    ("Account {account_no} transaction history .", ["account_no"]),
    ("Get payment history for account {account_no} .", ["account_no"]),
    ("Transaction records for account {account_no} .", ["account_no"]),
    ("Show me all transactions from account number {account_no} .", ["account_no"]),
    ("View activity in account {account_no} .", ["account_no"]),
    ("Export transactions for {account_no} .", ["account_no"]),
    ("I need the transaction history for account {account_no} .", ["account_no"]),
    ("Can you show me all transactions for {account_no} ?", ["account_no"]),
    ("Retrieve transaction details for account {account_no} .", ["account_no"]),
    ("Please list the transactions from my account {account_no} .", ["account_no"]),
    ("I want to see the past transactions for {account_no} .", ["account_no"]),
    ("Give me a summary of transactions for {account_no} .", ["account_no"]),
    ("Show recent transactions for account {account_no} .", ["account_no"]),
    ("What are the latest transactions for {account_no} ?", ["account_no"]),
    ("Pull up transaction records for my account {account_no} .", ["account_no"]),
    ("Check the payment history of account {account_no} .", ["account_no"]),
    ("I need to review my transaction logs for {account_no} .", ["account_no"]),
    ("Show my account statement for {account_no} .", ["account_no"]),
    ("Can you list all debits and credits for account {account_no} ?", ["account_no"]),
    ("Retrieve my banking history for account {account_no} .", ["account_no"]),
    ("Provide a list of recent activities for account {account_no} .", ["account_no"]),
    ("Download transaction history for account {account_no} .", ["account_no"]),
    ("Check all transfers made from account {account_no} .", ["account_no"]),
    ("Show all deposits and withdrawals for account {account_no} .", ["account_no"]),
    ("I need a breakdown of transactions for {account_no} .", ["account_no"]),
    ("View all past payments from account {account_no} .", ["account_no"]),
    ("Give me an overview of transactions for {account_no} .", ["account_no"]),
    ("Show me all my banking activity for {account_no} .", ["account_no"]),
    ("How can I access my account {account_no} transaction log?", ["account_no"]),
    ("I want to see my latest spending from {account_no} .", ["account_no"]),
    ("Show all outgoing payments from account {account_no} .", ["account_no"]),
    ("Display my full banking statement for account {account_no} .", ["account_no"]),
    ("Fetch all expenses and income for {account_no} .", ["account_no"]),
    ("Check the list of debits from account {account_no} .", ["account_no"]),
    ("View all money transfers from my account {account_no} .", ["account_no"]),
    ("What transactions have been made on account {account_no} ?", ["account_no"]),
    ("Fetch a report of my transactions from account number {account_no} .", ["account_no"]),
    ("Provide a history of all transactions from account number {account_no} .", ["account_no"]),
    ("I need my spending summary for account number {account_no} .", ["account_no"]),
    ("Look up all my purchases from account {account_no} .", ["account_no"]),
    ("How can I check my transaction logs for account {account_no} ?", ["account_no"]),
    ("Show the full banking statement for account {account_no} .", ["account_no"]),
    ("Tell me all the recent transactions from account {account_no} .", ["account_no"]),
    ("Give me a detailed log of transactions for {account_no} .", ["account_no"]),
    ("List all financial activities for account {account_no} .", ["account_no"]),
    ("Show every debit and credit for account {account_no} .", ["account_no"]),
    ("Retrieve transaction history up to today for account {account_no} .", ["account_no"]),
    ("Transactions from my {account_type} account {duration} .", ["account_type", "duration"]),
    ("Show {duration} transactions for {account_type} account .", ["duration", "account_type"]),
    ("List all {duration} transactions from my {account_type} account .", ["duration", "account_type"]),
    ("Display {duration} transaction history for my {account_type} account .", ["duration", "account_type"]),
    ("Fetch transactions from my {account_type} account for {duration} .", ["account_type", "duration"]),
    ("Retrieve {duration} payment records from my {account_type} account .", ["duration", "account_type"]),
    ("How much did I spend from my {account_type} account in {duration} ?", ["account_type", "duration"]),
    ("Check {duration} transaction details of my {account_type} account .", ["duration", "account_type"]),
    ("I need a breakdown of my {duration} transactions for {account_type} account .", ["duration", "account_type"]),
    ("Export all transactions for {account_type} account in the {duration} .", ["account_type", "duration"]),
    ("Show my recent {duration} transactions from my {account_type} account .", ["duration", "account_type"]),
    ("What are my transactions in {account_type} account for the past {duration} ?", ["account_type", "duration"]),
    ("Get the transaction history of my {account_type} account for {duration} .", ["account_type", "duration"]),
    ("List all transactions from my {account_type} account that occurred {duration} .", ["account_type", "duration"]),
    ("Check spending history of my {account_type} account for {duration} .", ["account_type", "duration"]),
    ("Show only debits from my {account_type} account in {duration} .", ["account_type", "duration"]),
    ("I need a report of credits in my {account_type} account for {duration} .", ["account_type", "duration"]),
    ("How much did I deposit in my {account_type} account in {duration} ?", ["account_type", "duration"]),
    ("Review transactions for my {account_type} account over the {duration} .", ["account_type", "duration"]),
    ("How much did I withdraw from my {account_type} account in {duration} ?", ["account_type", "duration"]),
    ("Pull up my spending report for {account_type} account from {duration} .", ["account_type", "duration"]),
    ("List all outgoing transactions for {account_type} account in {duration} .", ["account_type", "duration"]),
    ("Can you show me all incoming payments in my {account_type} account for {duration} ?", ["account_type", "duration"]),
    ("Check how much I transferred from my {account_type} account during {duration} .", ["account_type", "duration"]),
    ("Summarize all deposits made in my {account_type} account for {duration} .", ["account_type", "duration"]),
    ("I need a complete statement for my {account_type} account for {duration} .", ["account_type", "duration"]),
    ("Fetch all transactions from my {account_type} account in the {duration} .", ["account_type", "duration"]),
    ("Give me a detailed breakdown of all transactions for my {account_type} account in {duration} .", ["account_type", "duration"])
],
    "count_based": [
        ("{count} transactions from {account_type} account .", ["count", "account_type"]),
        ("Show recent {count} transactions for account {account_no} .", ["count", "account_no"]),
        ("Get {count} transactions from my {account_type} account .", ["count", "account_type"]),
        ("Recent {count} transactions of account {account_no} .", ["count", "account_no"]),
        ("Display {count} transactions from my {account_type} account .", ["count", "account_type"]),
        ("List {count} payments from account {account_no} .", ["count", "account_no"]),
        ("Fetch {count} transaction records for {account_type} account .", ["count", "account_type"]),
        ("Export {count} transactions from account {account_no} .", ["count", "account_no"]),
        ("{count} transactions in my {account_type} account .", ["count", "account_type"]),
        ("Show me the most recent {count} transactions from account {account_no} .", ["count", "account_no"]),
        ("Retrieve {count} latest payments from {account_type} account .", ["count", "account_type"]),
        ("Give me my {count} transactions from account {account_no} .", ["count", "account_no"]),
        ("I need the most recent {count} transactions for my {account_type} account .", ["count", "account_type"]),
        ("Pull up {count} most recent transactions for account {account_no} .", ["count", "account_no"]),
        ("Get details of the {count} transactions in my {account_type} account .", ["count", "account_type"]),
        ("How much did I spend in my {count} transactions from {account_no}?", ["count", "account_no"]),
        ("Summarize my {count} most recent transactions from {account_type} account .", ["count", "account_type"]),
        ("Can you list my {count} transactions for account {account_no}?", ["count", "account_no"]),
        ("Show {count} latest debits and credits from my {account_type} account .", ["count", "account_type"]),
        ("What are my {count} transactions?", ["count"]),
        ("List my {count} account transactions .", ["count"]),
        ("Fetch details of my {count} transactions .", ["count"]),
        ("Get my {count} latest transaction records .", ["count"]),
        ("Show me my {count} most recent banking transactions .", ["count"]),
        ("Display {count} transactions from any of my accounts .", ["count"]),
        ("How much did I withdraw in my {count} transactions?", ["count"]),
        ("Summarize my past {count} transactions in a report .", ["count"]),
        ("List {count} most recent payments .", ["count"]),
        ("Can you pull up my {count} account transactions?", ["count"]),
        ("Give me a report of my {count} most recent financial transactions .", ["count"]),
        ("Show {count} transactions for any of my accounts .", ["count"]),
        ("Find my {count} transactions for my {account_type} account .", ["count", "account_type"]),
        ("List my {count} most recent transactions for {account_no} .", ["count", "account_no"]),
        ("What were my {count} withdrawals in {account_type} account?", ["count", "account_type"]),
        ("Retrieve details for my {count} transfers in {account_no} .", ["count", "account_no"]),
        ("Can I see the {count} most recent transactions in {account_type} account?", ["count", "account_type"]),
        ("I need a list of the {count} transactions made from my {account_no} .", ["count", "account_no"]),
        ("Show all {count} recent transactions from my {account_type} account .", ["count", "account_type"]),
        ("Pull {count} latest payments from account {account_no} .", ["count", "account_no"]),
        ("I need my {count} transactions from any account .", ["count"]),
        ("Summarize the {count} deposits into {account_type} account .", ["count", "account_type"]),
        ("Fetch a list of my {count} transactions for {account_no} .", ["count", "account_no"]),
        ("Check my {count} transactions from my {account_type} account .", ["count", "account_type"]),
        ("How much did I deposit in my {count} transactions for {account_no}?", ["count", "account_no"]),
        ("Give me a report of my {count} withdrawals from {account_type} account .", ["count", "account_type"]),
        ("Retrieve a summary of my {count} financial activities .", ["count"]),
        ("Check my recent {count} transactions across all accounts .", ["count"]),
        ("I need a detailed list of my {count} transactions .", ["count"]),
        ("Export the {count} transactions for my records .", ["count"])
    ],
    "type_filtered": [
        ("Show {transaction_type} transactions .", ["transaction_type"]),
        ("List transactions for account {account_no} .", ["account_no"]),
        ("Get {transaction_type} records from {time_range} .", ["transaction_type", "time_range"]),
        ("Show transactions for {account_type} account .", ["account_type"]),
        ("Get {count} transactions .", ["count"]),
        ("Fetch transactions from {time_range} .", ["time_range"]),
        ("Export {transaction_type} history .", ["transaction_type"]),
        ("How many {transaction_type} transactions in the {duration}?", ["transaction_type", "duration"]),
        ("Get all transactions between {time_range} .", ["time_range"]),
        ("Show me my most recent {count} transactions .", ["count"]),
        ("Show {transaction_type} transactions from account {account_no} .", ["transaction_type", "account_no"]),
        ("List all transactions in {account_type} account .", ["account_type", "transaction_type"]),
        ("Get {transaction_type} records for {duration} .", ["transaction_type", "duration"]),
        ("Show {count} transactions from {account_no} .", ["count", "account_no"]),
        ("Retrieve {transaction_type} transactions from {time_range} .", ["transaction_type", "time_range"]),
        ("List {count} transactions in {account_type} account .", ["count", "account_type"]),
        ("Show all transactions for account {account_no} during {duration} .", ["account_no", "duration"]),
        ("Get {transaction_type} transactions between {time_range} .", ["transaction_type", "time_range"]),
        ("Fetch {count} transactions for the past {duration} .", ["count", "duration"]),
        ("Export {transaction_type} transactions from my {account_type} account .", ["transaction_type", "account_type"]),
        ("List all {transaction_type} transactions from {account_type} account {time_range} .", ["transaction_type", "account_type", "time_range"]),
        ("Show {count} {transaction_type} transactions for {account_no} .", ["transaction_type", "count", "account_no"]),
        ("Export {count} {transaction_type} transactions from {account_type} account .", ["transaction_type", "count", "account_type"]),
        ("Retrieve {transaction_type} transactions from {time_range} in {account_no} .", ["transaction_type", "time_range", "account_no"]),
        ("Get {transaction_type} transactions for {count} transactions from {account_no} .", ["transaction_type", "count", "account_no"]),
        ("Show only {transaction_type} transactions from {account_no} for the {duration} .", ["transaction_type", "account_no", "duration"]),
        ("List {transaction_type} transactions between {time_range} for account {account_no} .", ["transaction_type", "time_range", "account_no"]),
        ("Summarize {transaction_type} transactions for {account_no} during {duration} .", ["transaction_type", "account_no", "duration"]),
        ("Find {count} {transaction_type} transactions for {account_type} account from {time_range} .", ["transaction_type", "count", "account_type","time_range"]),
        ("Retrieve my {count} {transaction_type} transactions from account {account_no} .", ["transaction_type", "count", "account_no"]),
        ("Filter {transaction_type} transactions between {time_range} for {account_no} and {account_type} .", ["transaction_type", "time_range", "account_no", "account_type"]),
        ("Show my {count} {transaction_type} transactions from {account_no} within {duration} .", ["transaction_type", "count", "account_no", "duration"]),
        ("Export {transaction_type} transactions from {account_type} account within {time_range} for {duration} .", ["transaction_type", "account_type", "time_range", "duration"]),
        ("Retrieve {transaction_type} transactions for account starting with {account_start} and ending with {account_end} .", ["transaction_type", "account_start", "no_start", "account_end", "no_end"]),
        ("Fetch my {transaction_type} transactions for the past {duration} from {account_no} and {account_type} .", ["transaction_type", "duration", "account_no", "account_type"]),
        ("Summarize {transaction_type} transactions between {time_range} for {count} transactions from {account_no} .", ["transaction_type", "time_range", "count", "account_no"]),
        ("List all {transaction_type} transactions for account ending with {account_end} from {time_range} .", ["transaction_type", "account_end", "no_end", "time_range"]),
        ("Give me a summary of my {transaction_type} transactions from {account_no}, {account_type}, and from {time_range} .", ["transaction_type", "account_no", "account_type", "time_range"]),
        ("Find {count} {transaction_type} transactions between {time_range} for my {account_type} account .", ["transaction_type", "count", "time_range", "account_type"]),
        ("Show transactions for {account_type} account {account_no} from {time_range} for {count} .", ["transaction_type", "account_type", "account_no", "time_range", "count"])
    ],
    "complex_combinations": [
        ("Show {transaction_type} transactions .", ["transaction_type"]),
        ("List transactions for account {account_no} .", ["account_no"]),
        ("Get {transaction_type} records from {time_range} .", ["transaction_type", "time_range"]),
        ("Show transactions for {account_type} account .", ["account_type"]),
        ("Get {count} transactions .", ["count"]),
        ("Fetch transactions from {time_range} .", ["time_range"]),
        ("Export {transaction_type} history .", ["transaction_type"]),
        ("How many {transaction_type} transactions in the {duration}?", ["transaction_type", "duration"]),
        ("Get all transactions between {time_range} .", ["time_range"]),
        ("Show me my most recent {count} transactions .", ["count"]),
        ("Show {transaction_type} transactions from account {account_no} .", ["transaction_type", "account_no"]),
        ("List all transactions in {account_type} account .", ["account_type", "transaction_type"]),
        ("Get {transaction_type} records for {duration} .", ["transaction_type", "duration"]),
        ("Show {count} transactions from {account_no} .", ["count", "account_no"]),
        ("Retrieve {transaction_type} transactions from {time_range} .", ["transaction_type", "time_range"]),
        ("List {count} transactions in {account_type} account .", ["count", "account_type"]),
        ("Show all transactions for account {account_no} during {duration} .", ["account_no", "duration"]),
        ("Get {transaction_type} transactions between {time_range} .", ["transaction_type", "time_range"]),
        ("Fetch {count} transactions for the past {duration} .", ["count", "duration"]),
        ("Export {transaction_type} transactions from my {account_type} account .", ["transaction_type", "account_type"]),
        ("List all {transaction_type} transactions from {account_type} account from {time_range} .", ["transaction_type", "account_type", "time_range"]),
        ("Show {count} {transaction_type} transactions for {account_no} .", ["transaction_type", "count", "account_no"]),
        ("Export {count} {transaction_type} transactions from {account_type} account .", ["transaction_type", "count", "account_type"]),
        ("Retrieve {transaction_type} transactions from {time_range} in {account_no} .", ["transaction_type", "time_range", "account_no"]),
        ("Get {transaction_type} transactions for {count} transactions from {account_no} .", ["transaction_type", "count", "account_no"]),
        ("Show only {transaction_type} transactions from {account_no} for the {duration} .", ["transaction_type", "account_no", "duration"]),
        ("List {transaction_type} transactions between {time_range} for account {account_no} .", ["transaction_type", "time_range", "account_no"]),
        ("Summarize {transaction_type} transactions for {account_no} during {duration} .", ["transaction_type", "account_no", "duration"]),
        ("Find {count} {transaction_type} transactions for {account_type} account from {time_range} .", ["transaction_type", "count", "account_type"]),
        ("Retrieve my {count} {transaction_type} transactions from account {account_no} .", ["transaction_type", "count", "account_no"]),
        ("Filter {transaction_type} transactions between {time_range} for {account_no} and {account_type} .", ["transaction_type", "time_range", "account_no", "account_type"]),
        ("Show my {count} {transaction_type} transactions from {account_no} within {duration} .", ["transaction_type", "count", "account_no", "duration"]),
        ("Export {transaction_type} transactions from {account_type} account within {time_range} for {duration} .", ["transaction_type", "account_type", "time_range", "duration"]),
        ("Retrieve {transaction_type} transactions for account starting with {account_start} and ending with {account_end} .", ["transaction_type", "account_start", "no_start", "account_end", "no_end"]),
        ("Fetch my {transaction_type} transactions for the past {duration} from {account_no} and {account_type} .", ["transaction_type", "duration", "account_no", "account_type"]),
        ("Summarize {transaction_type} transactions between {time_range} for {count} transactions from {account_no} .", ["transaction_type", "time_range", "count", "account_no"]),
        ("List all {transaction_type} transactions for account ending with {account_end} from {time_range} .", ["transaction_type", "account_end", "no_end", "time_range"]),
        ("Find {count} {transaction_type} transactions between {time_range} for my {account_type} account .", ["transaction_type", "count", "time_range", "account_type"]),
        ("Show transactions for {account_type} account number {account_no} from the date {time_range} for the {count} .", ["transaction_type", "account_type", "account_no", "time_range", "count"]),
        ("Get {transaction_type} history for account {account_no} from {time_range} .", ["transaction_type", "account_no", "time_range"]),
        ("Export {count} {transaction_type} transactions for {duration} .", ["count", "transaction_type", "duration"]),
        ("Fetch transactions from {account_start}****{account_end} between {time_range} .", ["account_start", "no_start", "account_end", "no_end", "time_range"]),
        ("Retrieve {transaction_type} records from my {account_type} account for {duration} .", ["transaction_type", "account_type", "duration"]),
        ("Show me the most recent {count} transactions from {account_no} .", ["count", "account_no"]),
        ("List all {transaction_type} transactions from my {account_start}****{account_end} .", ["transaction_type", "account_start", "no_start", "account_end", "no_end"]),
        ("Get only {transaction_type} transactions from {account_no} in the past {duration} .", ["transaction_type", "account_no", "duration"]),
        ("Retrieve {transaction_type} transactions for the {count} transactions .", ["transaction_type", "count"]),
        ("Show only {transaction_type} transactions from my {account_type} account between {time_range} .", ["transaction_type", "account_type", "time_range"]),
        ("Summarize my {transaction_type} transactions from {account_no}, {count}, and {duration} .", ["transaction_type", "account_no", "count", "duration"])
    ]
}

# Entity configurations
account_types = ["savings", "current", "checking", "business", "student"]
account_numbers = [f"{random.randint(10**15, 10**16-1)}" for _ in range(10000)]
transaction_types = ["debit", "credit", "withdrawal", "deposit", "transfer"]
START_INDICATORS = {"starting", "start", "starts", "begins", "beginning", "begin", "initial"}
END_INDICATORS = {"ending", "end", "ends", "last", "final", "closing"}

# Time-related generators
duration_phrases = [
    "last week", "last month", "last 15 days", "last 3 months",
    "past 7 days", "previous month", "last quarter", "last year",
    "past 24 hours", "last 30 days"
]

count_phrases = [
    "last 10", "recent 50", "previous 20", "latest 100", "past 15",
    "most recent 25", "last 5", "previous 30", "latest 200", "past 7"
]

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

def generate_time_range():
    start_month = random.choice(months)
    end_month = random.choice(months)
    start_day = random.randint(1, 28)
    end_day = random.randint(1, 28) if start_month == end_month else random.randint(1, 28)
    year = random.choice(["2023", "2024"])
    return f"{start_day} {start_month} to {end_day} {end_month} {year}"

def format_account(number):
    formatted = f"{number[:4]} {number[4:8]} {number[8:12]} {number[12:]}"
    return formatted, formatted.split()

def split_segment(segment):
    return [segment[:2], segment[2:]]

def label_sentence(sentence, entities):
    words = sentence.split()
    labels = ["O"] * len(words)
    cleaned_words = [word.strip(".,?!").lower() for word in words]

    # Account number labeling
    if "account_no" in entities:
        acc_parts = [part.lower() for part in entities["account_no_parts"]]
        current_idx = 0
        part_indices = []
        for part in acc_parts:
            try:
                found_idx = cleaned_words.index(part, current_idx)
                part_indices.append(found_idx)
                current_idx = found_idx + 1
            except ValueError:
                break
        if len(part_indices) == len(acc_parts):
            for i, idx in enumerate(part_indices):
                labels[idx] = "B-account_no" if i == 0 else "I-account_no"

    # Account start labeling
    if "account_start" in entities:
        start_parts = [p.lower() for p in entities["account_start_parts"]]
        for i in range(len(words) - len(start_parts) + 1):
            if cleaned_words[i:i+len(start_parts)] == start_parts:
                labels[i] = "B-account_start"
                for j in range(1, len(start_parts)):
                    labels[i+j] = "I-account_start"
                break

    # Account end labeling
    if "account_end" in entities:
        end_parts = [p.lower() for p in entities["account_end_parts"]]
        for i in range(len(words) - len(end_parts) + 1):
            if cleaned_words[i:i+len(end_parts)] == end_parts:
                labels[i] = "B-account_end"
                for j in range(1, len(end_parts)):
                    labels[i+j] = "I-account_end"
                break

    # Account type labeling
    if "account_type" in entities:
        acc_type = entities["account_type"].lower()
        for i, word in enumerate(cleaned_words):
            if word == acc_type and labels[i] == "O":
                labels[i] = "B-account_type"
                break

    # Duration labeling with new BIO tags
    if "duration" in entities:
        duration_parts = entities["duration"].lower().split()
        for i in range(len(words) - len(duration_parts) + 1):
            if cleaned_words[i:i+len(duration_parts)] == duration_parts:
                if len(duration_parts) == 2:  # e.g., "last week"
                    labels[i] = "B-Modifier"
                    labels[i+1] = "B-Period"
                elif len(duration_parts) == 3:  # e.g., "last 15 days"
                    labels[i] = "B-Modifier"
                    labels[i+1] = "B-Count"
                    labels[i+2] = "B-Period"
                break

    # Count labeling with new BIO tags
    if "count" in entities:
        count_parts = entities["count"].lower().split()
        for i in range(len(words) - len(count_parts) + 1):
            if cleaned_words[i:i+len(count_parts)] == count_parts:
                if len(count_parts) == 2:  # e.g., "last 10"
                    labels[i] = "B-Modifier"
                    labels[i+1] = "B-Count"
                elif len(count_parts) == 3:  # e.g., "most recent 25"
                    labels[i] = "B-Modifier"
                    labels[i+1] = "I-Modifier"
                    labels[i+2] = "B-Count"
                break

    # Time range labeling (includes months)
    if "time_range" in entities:
        time_parts = entities["time_range"].lower().split()
        current_idx = 0
        time_indices = []
        for part in time_parts:
            try:
                found_idx = cleaned_words.index(part, current_idx)
                time_indices.append(found_idx)
                current_idx = found_idx + 1
            except ValueError:
                break
        if len(time_indices) == len(time_parts):
            labels[time_indices[0]] = "B-time_range"
            for idx in time_indices[1:]:
                if cleaned_words[idx] in months:
                    labels[idx] = "B-Month"
                else:
                    labels[idx] = "I-time_range"

    # Transaction type labeling
    if "transaction_type" in entities:
        t_type = entities["transaction_type"].lower()
        for i, word in enumerate(cleaned_words):
            if word == t_type and labels[i] == "O":
                labels[i] = "B-transaction_type"
                break

    # Start/end indicators
    for i, word in enumerate(cleaned_words):
        if word in START_INDICATORS and labels[i] == "O":
            labels[i] = "B-no_start"
        elif word in END_INDICATORS and labels[i] == "O":
            labels[i] = "B-no_end"

    return words, labels

def generate_full_dataset(samples_per_category=2700):
    full_dataset = []
    label_counter = Counter()
    sentence_id = 1

    for category, templates in template_categories.items():
        print(f"Processing category: {category}")
        if category == "time_bound":
            samples_per_category = round((samples_per_category/100)*70)
        if category == "basic_account":
            samples_per_category = round((samples_per_category/100)*20)
        if category == "complex_combinations":
            samples_per_category = round((samples_per_category/100)*20)
        if category == "count_based":
            samples_per_category = round((samples_per_category/100)*380)
        for _ in range(samples_per_category):
            template, required_entities = random.choice(templates)
            base_account = random.choice(account_numbers)

            # Generate all entities
            entities = {
                "account_type": random.choice(account_types),
                "account_no": format_account(base_account)[0],
                "account_no_parts": format_account(base_account)[1],
                "account_start": " ".join(split_segment(base_account[:4])),
                "account_start_parts": split_segment(base_account[:4]),
                "account_end": " ".join(split_segment(base_account[-4:])),
                "account_end_parts": split_segment(base_account[-4:]),
                "duration": random.choice(duration_phrases),
                "count": random.choice(count_phrases),  # Already a string like "last 10"
                "time_range": generate_time_range(),
                "transaction_type": random.choice(transaction_types)
            }

            try:
                sentence = template.format(**{
                    k: v for k, v in entities.items()
                    if k in required_entities
                })
                words, labels = label_sentence(sentence, entities)
                label_counter.update(labels)

                for word, label in zip(words, labels):
                    full_dataset.append([
                        sentence_id,
                        "fetch_transaction_history()",
                        word,
                        label
                    ])

                sentence_id += 1

            except KeyError as e:
                print(f"Skipping template due to missing key: {e}")
                continue

    return full_dataset, label_counter

# Generate and save dataset
dataset, label_counts = generate_full_dataset()

# Save to CSV
with open("entity_transaction_history_dataset.csv", "w", newline="", encoding="utf-8") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(["Sentence_ID", "Intent", "Word", "Label"])
    writer.writerows(dataset)

print("\nDataset generation complete!")
print(f"Total sentences generated: {dataset[-1][0] if dataset else 0}")
print(f"Total word entries: {len(dataset)}")
print("\nLabel distribution:")
for label, count in label_counts.most_common():
    print(f"{label}: {count}")
print(f"\nDataset saved to 'entity_transaction_history_dataset.csv'")