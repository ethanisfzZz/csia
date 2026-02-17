#Citations:
#- Technical analysis indicator calculation: https://www.investopedia.com/terms/t/technicalindicator.asp
#- Time series data processing: https://pandas.pydata.org/docs/user_guide/timeseries.html
# - Data pipeline patterns: https://realpython.com/python-data-structures/


from file_manager import get_historical_data, append_to_csv
from technical_indicators import calculate_technical_indicators



#market data entry and works on pre-calc'd indicators

def create_market_data_with_indicators(raw_data, indicator_window): #forces using historical data for indicaitor

    if raw_data is None:
        return None
    
    # get historical data needed for indicator calculation
    historical_data = get_historical_data()
    
    # makes temporary dataset that includes current data point for calculation,  ensures indicators are calculated with the most recent price included
    temp_historical_data = historical_data.copy()
    current_data_point = {
        'datetime': raw_data['datetime'],
        'price': raw_data['price'],
        'volume': raw_data['volume'],
        'rsi': None,  # USE HISTORICAL CONTEXT
        'macd': None, # USE HISTORICAL CONTEXT
        'signal_line': None  # USE HISTORICAL CONTEXT
    }
    temp_historical_data.append(current_data_point)
    
    #calc  indicators using historical data + current point for accuracy
    rsi, macd, signal_line = calculate_technical_indicators(temp_historical_data, indicator_window)
    
    # create complete market data entry with all indicators populated
    market_data = {
        'datetime': raw_data['datetime'],
        'price': raw_data['price'],
        'volume': raw_data['volume'],
        'rsi': rsi,
        'macd': macd,
        'signal_line': signal_line
    }
    
    return market_data




#saving complete markmet data to CSV database
def save_market_data(market_data): 

    if market_data is None:
        return False
    
    try:
        # persist data to CSV file for historical analysis
        append_to_csv(market_data)
        
        #  human-readable indicators info for logging
        indicators_info = ""
        if market_data['rsi'] is not None:
            indicators_info += f" | RSI: {market_data['rsi']:.2f}"  # 2 decimal places for readability
        if market_data['macd'] is not None:
            indicators_info += f" | MACD: {market_data['macd']:.6f}"  # 6 decimal places for precision
        if market_data['signal_line'] is not None:
            indicators_info += f" | Signal: {market_data['signal_line']:.6f}"  # 6 decimal places for precision
        
        # log successful save with price, volume, and indicator values
        print("Market data saved: Price=" + str(market_data['price']) + ", Volume=" + str(market_data['volume']) + indicators_info)
        return True
        
    except Exception as e: #erro rhandling 
        print("error saving  market data: " + str(e))
        return False