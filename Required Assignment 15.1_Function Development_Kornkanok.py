#import modules
import warnings
warnings.filterwarnings("ignore")
from datetime import datetime


def user_input():

    word = '''
Welcome to Stock Master!

Please select a function to continue:

(1) Search for a stock code by keyword
(2) View stock trend by code

(sample input 1 or 2)
'''

    next_step = '1'
    while next_step == '1':
        function = str(input(word))

        if function == '1':
            check_code()        # TODO 1

        else:
            view_trend()        # TODO 2

        next_step = next_request()  # TODO 3


def check_code():

    # ask user to input keyword
    input_keyword = input('Please input keyword for the stock searching for: ')

    # get source data
    try:
        import requests, pandas as pd, io
        print("Fetching NASDAQ symbol list, please wait...")
        url = 'https://www.nasdaqtrader.com/dynamic/SymDir/nasdaqlisted.txt'
        response = requests.get(url, timeout=30)
        all_ticker = pd.read_csv(io.StringIO(response.text), sep='|')
        #all_ticker = data.get_nasdaq_symbols(retry_count=3, timeout=30, pause=None)
        # all_ticker = all_ticker.drop(columns=['Nasdaq Traded', 'Listing Exchange',
        #     'Market Category', 'ETF', 'Round Lot Size', 'Test Issue',
        #     'Financial Status', 'CQS Symbol', 'NASDAQ Symbol', 'NextShares'])
        # all_ticker = all_ticker.reset_index()
        # all_ticker = all_ticker.set_index('Security Name')
        # code_dic = all_ticker.to_dict()
        # code_dic = code_dic.get('Symbol')
        code_dic = all_ticker.columns.tolist()
        all_ticker = all_ticker[:-1]
        print(type(all_ticker))
        
        # เอาแค่ 2 column ที่ต้องการ
        all_ticker = all_ticker[['Symbol', 'Security Name']]
        # แปลงเป็น dictionary  {ชื่อหุ้น: symbol}
        code_dic = all_ticker.set_index('Security Name')['Symbol'].to_dict()

        # name_col   = [c for c in code_dic if 'name'   in c.lower()][0]
        # symbol_col = [c for c in code_dic if 'symbol' in c.lower()][0]
        # all_ticker = all_ticker[[name_col, symbol_col]]


        # filter out tickers containing user's keyword
        selected_dic = {}
        search_keyword = input_keyword.lower()



        for item in code_dic:
            if search_keyword in item.lower():
                selected_dic[item] = code_dic[item]

        print('\nBelow are code for security name containing: ' + input_keyword + '\n')

        if selected_dic:
            for key, value in selected_dic.items():
                print(str(key + ' ---- ' + value))
        else:
            print('No matching stocks found.')

    except Exception as e:
        print(f'Error fetching data: {e}')


def view_trend():

    # ask user to input stock code
    code = str(input('Please input the code of the stock requested:\n'))

    # TODO 4: loop until correct input received
    while True:
        # TODO 5: exception handling for bad date format
        try:
            input_start = str(input('please enter start date (eg. 2019-1-1): '))
            input_end   = str(input('please enter end date (eg. 2019-1-1): '))

            # TODO 6: convert str to datetime
            start = input_to_date(input_start)
            end   = input_to_date(input_end)

            break  # exit loop if no exception

        except (ValueError, IndexError):
            print('\nInvalid date format. Please use YYYY-M-D (eg. 2019-1-1) and try again.\n')

    # TODO 7: print start and end for checking
    print(f'\nStart date : {start}')
    print(f'End date   : {end}\n')

    # get source data (code provided)
    # df = ... (data fetching would go here)

    # ask for graph choice
    graph_choice = str(input('''
Please select type of graph.
(1) Candle Stick
(2) High
(3) Low
(4) Open
(5) Close
(6) Adj Close
(7) Moving Average
(8) Volume

You may select multiple choices, separate each choice by comma.

Sample input for candle stick + High + Volume:
1,2,8

'''))

    # manipulate choice input
    graph_choice = graph_choice.split(',')

    choice_dic = {'2': 'High',
                  '3': 'Low',
                  '4': 'Open',
                  '5': 'Close',
                  '6': 'Adj Close',
                  '7': 'MA'}

    # draw graph based on input
    if '8' in graph_choice:
        graph_choice.remove('8')

        if len(graph_choice) != 0:
            print('Allocated space for volume graph and non-volume graphs.')
            print('Volume graph plotted.')

            if '1' in graph_choice:
                print('Candle stick plotted.')
                graph_choice.remove('1')

            if '7' in graph_choice:
                ma = int(input('''
Please input the frequency for the moving average.

Sample input for 100 days moving average:
100
'''))
                print('Moving average graph with frequency ' + str(ma) + ' is plotted.')
                graph_choice.remove('7')

            for item in graph_choice:
                print(item)
            print('Other graphs plotted.')

        else:
            print('Allocated space for volume graph only.')
            print('Volume graph plotted.')

    else:
        print('Allocated space for non-volume graphs only.')

        if '1' in graph_choice:
            print('Candle stick plotted.')
            graph_choice.remove('1')

        if '7' in graph_choice:
            ma = int(input('''
Please input the frequency for the moving average.

Sample input for 100 days moving average:
100
'''))
            print('Moving average graph with frequency ' + str(ma) + ' is plotted.')
            graph_choice.remove('7')

        for item in graph_choice:
            print(item)
        print('Other graphs plotted.')


def next_request():

    next_word = '''
Would you like to
1. return to menu
2. exit program
(sample input : 1 or 2)
'''
    next_step = str(input(next_word))

    # TODO 8: return next_step
    return next_step


def input_to_date(input_date):

    # string to integer
    temp = input_date.split('-')
    year  = int(temp[0])
    month = int(temp[1])
    day   = int(temp[2])

    # integer to datetime
    result = datetime(year, month, day)

    # return
    return result


def main():
    print('-------------------------')
    print('Test functions:')
    print('-------------------------\n')

    # TODO 9: call function user_input()
    user_input()


if __name__ == "__main__":
    main()