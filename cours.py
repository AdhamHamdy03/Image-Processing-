#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat Oct 11 17:07:53 2025

@author: adham
"""

from PIL import Image
img = Image.open("image_ex/Lena.jpg")
(r,v,b) = img.getpixel((9,12))
print("r : ", r, "v : ", v, "b : ", b)