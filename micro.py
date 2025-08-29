#Import the required dependencies
import requests
from credentials import api_key


#Ask user to input currencies for conversion and the amount
def get_user_input():
    curr_from = input('Please enter the currency from which you would like to convert: ').upper()
    curr_to = input('Please enter the currency to which you would like to convert: ').upper()
    amount = int(input('Please the amount you would like to convert: '))
    return curr_from, curr_to, amount


#Get converted amount
def get_converted_amount(curr_from, curr_to, amount):
    #Create a URL for pair converstion
    url = f'https://v6.exchangerate-api.com/v6/{api_key}/pair/{curr_from}/{curr_to}/{amount}'
    #Parse the result as JSON
    data = requests.get(url).json()
    #Extract the converted amount
    converted_amount = data['conversion_result']
    
    return converted_amount


if __name__ == '__main__':
    curr_from, curr_to, amount =  get_user_input()
    converted_amount = get_converted_amount(curr_from, curr_to, amount)
    print(f'{amount} {curr_from} = {converted_amount} {curr_to}')

