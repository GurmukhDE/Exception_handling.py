#!/usr/bin/env python
# coding: utf-8

# In[1]:


a =10
a/0
print('use this code') #this is an example of exception handling


# In[3]:


a = 10
b = int(input()) 
a/b  #here u can see the error = 10/int(gurmukh) also this type cast is not possible


# In[5]:


a =10
b = int(input()) #here u can see the type cast easily following the code hence there is no error
a/b


# In[6]:


try:
    a=10
    b = int(input())
    c =a/b
    


# In[8]:


try:
    a=10
    b = int(input())
    c =a/b
except:
        pass


# In[ ]:


try:
    a =10
    b= int(input())
    a/b
except: #except block is used to pass the body /: or you can say Except block is responsible to handle the exceptions.
    pass


# In[1]:


try:
    a = 10
    b = int(input())
except Exception as e:
    print(e)


# In[3]:


try:
    a = 10
    b = int(input())
    c = a/b
    print(c)
except Exception as e:
    print('you have entered an incorrect block')
    print(e)


# In[ ]:


# lets try (try else block)


# In[4]:


try:
    a = input()
    b = int(a)
    print(b)
except Exception:
    print(Exception)
else:
    print('this will be executed once try will be able to finish itself otherwise it will not executed')


# In[4]:


try:
    a = input()
    b = int(a)
    print(b)
except Exception:
    print("code will come to this block once there will be an issue with try")
    print(Exception)
else:
    print('this will be executed once try will be able to finish itself otherwise it will not executed')


# In[5]:


try:
    a = input()
    b = int(a)
    print(b)
except Exception:
    print("code will come to this block once there will be an issue with try")
    print(Exception)
else:
    print('this will be executed once try will be able to finish itself otherwise it will not executed')


# In[13]:


try:
    a = int(input())
    b = int(input())
    c = a+b
except Exception as e:
    print('in case of failure it will come to this block')
    print(e)
finally:
    print('it will exectuted itseld in all the situation')


# In[14]:


try:
    a = int(input())
    b = int(input())
    c = a+b
except Exception as e:
    print('in case of failure it will come to this block')
    print(e) #it will return the error code of try statement (Like: invalid literal for int() with base 10: 'gur')
finally:
    print('it will exectuted itseld in all the situation')


# In[ ]:


#note : else and finally block are not mandatory 
#but try and except block are mandatory


# In[16]:


try:
    a = int(input())
    b = int(input())
    c = a +b 
except IOError as e: #This is not the correct subclass of error
    print('in case of failure it will come to this block')
    print(e) #it will return the error code of try statement (Like: invalid literal for int() with base 10: 'gur')
finally:
    print('it will exectuted itseld in all the situation')


# In[18]:


try:
    a = int(input())
    b = int(input())
    c = a +b 
except ArithmeticError as e: #This is the correct subclass of error
    print('in case of failure it will come to this block')
    print(e) #it will return the error code of try statement (Like: invalid literal for int() with base 10: 'gur')
finally:
    print('it will exectuted itseld in all the situation')


# In[20]:


try:
    a =int(input())
    b = int(input())
    c = a+b
except IOError as e:
    print('In case of failure it will come to this block')
    print(e)
except ArithmeticError as e:
    print(e)
except FileNotFoundError as e:
    print(e)
except ValueError as e:
    print(e)

else:
    print ('this will be executted once try will be able to finish itself otherwise it will not executed')
finally:
    print('it will be executing itself in all situations')


# In[21]:


try:
    a =int(input())
    b = int(input())
    c = a+b
except IOError as e:#checkin whether it is a IOError or not then go for next except
    print('In case of failure it will come to this block')
    print(e)
except ArithmeticError as e:
    print(e)
except FileNotFoundError as e:
    print(e)
except ValueError as e:
    print(e)

else:
    print ('this will be executted once try will be able to finish itself otherwise it will not executed')
finally:
    print('it will be executing itself in all situations')


# In[ ]:


#lets check each of them one by one


# In[25]:


try:
    a =int(input())
    b = int(input())
    c = a+b
except IOError as e:#checkin whether it is a IOError or not then go for next except
    print('In case of failure it will come to this block')
    print(e)
    print("this is inside the IOerror block")
except ArithmeticError as e:
    print(e)
    print("this is inside the Arithemeticerror block")
except FileNotFoundError as e:
    print(e)
    print("this is inside the FileNotFoundError block")

except ValueError as e:
    print(e)
    print("this is inside the ValueError block")
except Exception as e: #SEE THIS IS THE SUPER CLASS BLOCK OR PARENT CLASS EXCEPTION
    print(e)

else:
    print ('this will be executted once try will be able to finish itself otherwise it will not executed')
finally:
    print('it will be executing itself in all situations')


# In[26]:


try:
    a =int(input())
    b = int(input())
    c = a+b
except IOError as e:#checkin whether it is a IOError or not then go for next except
    print('In case of failure it will come to this block')
    print(e)
    print("this is inside the IOerror block")
except ArithmeticError as e:
    print(e)
    print("this is inside the Arithemeticerror block")
except FileNotFoundError as e:
    print(e)
    print("this is inside the FileNotFoundError block")

except ValueError as e:
    print(e)
    print("this is inside the ValueError block")
except Exception as e: #SEE THIS IS THE SUPER CLASS BLOCK OR PARENT CLASS EXCEPTION
    print(e)
else:
    print ('this will be executted once try will be able to finish itself otherwise it will not executed')
finally:
    print('it will be executing itself in all situations')
    


# In[ ]:


#lets switch the place of SUPERCLASS EXCEPTION


# In[27]:


try:
    a =int(input())
    b = int(input())
    c = a+b
except Exception as e: #SEE THIS IS THE SUPER CLASS BLOCK OR PARENT CLASS EXCEPTION
    print(e)    
except IOError as e:#checkin whether it is a IOError or not then go for next except
    print('In case of failure it will come to this block')
    print(e)
    print("this is inside the IOerror block")
except ArithmeticError as e:
    print(e)
    print("this is inside the Arithemeticerror block")
except FileNotFoundError as e:
    print(e)
    print("this is inside the FileNotFoundError block")

except ValueError as e:
    print(e)
    print("this is inside the ValueError block")

else:
    print ('this will be executted once try will be able to finish itself otherwise it will not executed')
finally:
    print('it will be executing itself in all situations')


# In[ ]:


# did you notice the magic of place of super exception


# In[ ]:


#hence it is advisable not the write the super exception block in the initial stage code, 
#otherwise it will not exceuting the rest of sub class expetion such as "IOError or filenotfound erro"


# In[ ]:


#lets work on fuctions with exceptions


# In[34]:


def test1():
    a= int(input("enter an integer "))
    return a


# In[35]:


test1()


# In[ ]:


#lets handle it


# In[36]:


def test1():
    try:
        a= int(input("enter an integer "))
        return a
    except:
        print("ask to an user to enter a value again")
     


# In[37]:


test1()


# In[38]:


test1()


# In[40]:


def test1():
    try:
        a= int(input("enter an integer "))
        return a
    except:
        print("ask to an user to enter a value again")
        try:
            a  = int(input("enter an integer"))
        except:
            print("this is the second time use has made a mistake")


# In[41]:


test1()


# In[ ]:


#lest use try with loops


# In[1]:


def test2():
    while True:
        try:
            a = int(input('enter the integer '))
        except Exception as e:
            print('this is an issue', e)


# In[ ]:


test2()


# In[1]:


def test2():
    while True:
        try:
            a = int(input('enter the integer '))
        except Exception as e:
            print('this is an issue', e)
            continue
        else:
            print('it will be executing try with success')
            print(a)
            break


# In[2]:


test2()


# In[ ]:


#lest create some custom exceptions


# In[3]:


a =10
b =5 # see here I don't want to user define or enter 5 here instead of that user can enter anything except 5
c =a/b


# In[4]:


c


# In[13]:


def cust_exception(a):
    if a <5:
        raise Exception(a)


# In[16]:


cust_exception(3)


# In[17]:


try:
    a= int(input())
    b = cust_exception(a)
    print(b)
except Exception as e:
    print(e)


# In[11]:


#from flask import Flask, render_template, request, jsonify

def math_operation_via_postman():
    #if (request.method == 'POST'):
        #operation = request.json['operation']
       # num1 =int(request.json['num1'])
       # num2 =int(request.json['operation'])
        operation = 'add'
        num1 =6
        num2 = 5
        if (operation == 'add'):
            r = num1+ num2
            result = 'the sum of '+str(num1)+' and '+str(num2)+' is '+str(r)
        if (operation == 'substract'):
            r = num1 - num2
            result = 'the difference of ' + str(num1) + ' and ' + str(num2) + ' is ' + str(r)
        if (operation == 'multiply'):
            r = num1 * num2
            result = 'the product of ' + str(num1) + ' and ' + str(num2) + ' is ' + str(r)
        if (operation == 'divide'):
            r = num1 / num2
            result = 'the quotient of ' + str(num1) + ' is divided by ' + str(num2) + ' is ' + str(r)
        #return jsonify(result)
        return (result)  


# In[12]:


math_operation_via_postman()


# In[ ]:




