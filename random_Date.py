import random

import time 

def getrandomdate(startdate, enddate):
    print("Printing random date between ",startdate,"and",enddate)

    randomgenerator=random.random()

    dateFormat='%m/%d/%Y'

    starttime=time.mktime(time.strptime(startdate,dateFormat))
    endtime=time.mktime(time.strptime(enddate,dateFormat))

    randomtime=starttime + randomgenerator *(endtime - starttime)
    randomdate= time.strftime(dateFormat, time.localtime(randomtime))
    return randomdate

print("Random date =", getrandomdate("1/1/2020", "12/12/2025"))