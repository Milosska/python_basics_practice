from functools import wraps

def input_error(func):
        @wraps(func)
        def inner(*args, **kwargs):
            try:
                return func(*args, **kwargs)
    
            except (ValueError, IndexError, KeyError) as error:
                if error.__class__ == IndexError:
                    return 'Please, enter required arguments for the command'
                
                if error.__class__ == KeyError:
                    return 'Contact not found.'
                
                return str(error)
    
        return inner