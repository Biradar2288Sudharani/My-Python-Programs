# finding only min value


a=[1,2,3,4,5]
b=min(a)
print(b)


# OnlyMinEx.py
def findmin(lst):
    minv=lst[0]
    for val in lst:
        if (minv>val):
            minv=val
        else:
            return minv
# Main Program
lst=[10,20,30,40,50]
minv=findmin(lst)
print("Min Of This Set ({}) = {}".format(lst,minv))







