import turtle
from temp_preprocess import set_up

days,aveMinMonthly,aveMinYearly,aveMin,dims = set_up()
screen = turtle.Screen()
screen.title('Temperature Visualization')
screen.setup(1000, 1000)
llx, lly, urx, ury = dims
screen.setworldcoordinates(llx, lly, urx, ury)
turtle.speed(0)
turtle.hideturtle() 


turtle.color("sky blue")
turtle.pensize(1)
month = 1
while month <= len(aveMinMonthly):
    monthlyTemp = aveMinMonthly[month-1]

    # YOUR CODE GOES IN HERE
    # in here, you are supposed to have your turtle graph
    # the next point of monthly data
    #
    # the turtle's name is turtle, its pen is down,
    # its color is set to sky blue, and its pensize is 1
    #
    # the turtle's starting location will always be at the
    # data point for the previous month, except for month 1, 
    # where the turtle starts at the origin (0,0)
    #
    # the month number is in the variable month and it counts
    # from 1 so that month 1 is the first month in the data
    #
    # remember, a month for our purposes is 30 days
    #
    # the temperature in Fahrenheit is in the variable monthlyTemp
    
    x = month * 30
    y = monthlyTemp
    
    if month == 1:
        turtle.penup()
        turtle.goto(x, y)
        turtle.pendown()
    else:
        turtle.goto(x, y)
    
    month = month + 1


turtle.teleport(0, 0)
turtle.color("blue")
turtle.pensize(2)

year = 1
while year <= len(aveMinYearly):
    yearlyTemp = aveMinYearly[year-1]

    # YOUR CODE GOES IN HERE
   
    # in here, you are supposed to have your turtle graph 
    # the next point of yearly data
    #
    # the turtle's name is turtle, its pen is down,
    # its color is set to blue, and its pensize is 2
    #
    # the turtle's starting location will always be at the
    # data point for the previous year, except for year 1, 
    # where the turtle starts at the origin (0,0)
    #
    # the year number is in the variable year and it counts 
    # from 1 so that year 1 is the first year in the data
    #
    # remember, a year for our purposes is 365 days
    #
    # the temperature in Fahrenheit is in the variable yearlyTemp
    #
    # YOUR CODE GOES ABOVE HERE
    xyear = year * 365
    yyear  = yearlyTemp
    
    if year == 1:
        turtle.penup()
        turtle.goto(xyear, yyear)
        turtle.pendown()
    else:
        turtle.goto(xyear, yyear)

    if yyear >= aveMin + 0.5 :
        turtle.dot(7, "red")


    year = year + 1
        


# YOUR CODE GOES IN HERE
#
# in here, you are supposed to have your turtle graph 
# the century data, as well as put in some code to keep the 
# screen open
#
# the turtle's name is turtle, but everything about 
# its starting location and pen has been left as it was 
# for the last data point in the yearly data
#
# the total number of days is in the variable days
#
# the average temperature in Fahrenheit is in the variable aveMin
#
# YOUR CODE GOES ABOVE HERE
turtle.penup()
turtle.color("navy")
turtle.pensize(3)


turtle.goto(0, aveMin)
turtle.pendown()

turtle.goto(days, aveMin)

turtle.hideturtle()
turtle.mainloop()