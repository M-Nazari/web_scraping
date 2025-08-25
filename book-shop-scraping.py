# -*- coding: utf-8 -*-
"""
Created on Fri Aug 22 21:23:28 2025

@author: P.Andise
"""

import requests
from bs4 import BeautifulSoup
import re

url = "https://www.iranketab.ir/"


r=requests.get(url)

data=r.text 

books_title=[]
books_image = []


if r.status_code==200:    #request is don
    
   sup= BeautifulSoup(data, "html.parser")
   print(sup.select("title"))
    
   books = sup.find_all("h5", class_= "text-sm text-default-800 font-bold truncate pt-2")
    
   for book in books :
       books_title.append(book.text)
       
  
   image = sup.find_all("img")   
   
   for img in image :
       
       books_image.append(img.get("src"))
       
           
    
   print(books_title)
        
   print(books_image)
   
else :
    print("Error in connection" , r.status_code)
        
    

