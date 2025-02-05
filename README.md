[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/iMAI3Sxq)
# Digital Image Processing 
## Assignment - 0 ##

Due Date: Thursday, **Feb. 6th**


**1. Color to Grey Conversion (6 points):**

Write code to convert a color image to a grayscale image. The inputs to your function are: (i) image: the color image to be converted.

  - image_op/operations.py: Edit the function to_greyimage
    - Define a new image and populate pixels with grey values
    - For each pixel, calculate the average of the red, green, and blue values. Use this average as the new value for all three color channels (red, green, and blue) in the output image.
    - The grey image is shown below. Note that this image still has three channels.
    
|         Input         |               Output               |
|:-------------------------:|:---------------------------------------------------------------------------------------------------------------:|
| ![input](lenna.png) | ![output](greyimage.jpg) |

    
**2. Partial Color to Gray Conversion with Circle (8 points):**

Write code to partially convert a color image to grayscale, using a circle to define the area that remains in color. The function should take three inputs: (i) the color image to be converted, (ii) the center coordinates (i, j) of the circle, (iii) the radius of the circle.

  - image_op/operations.py: Edit the function to_grey_with_circle
    - Define a new image and populate pixels with grey values conditionally
    - Convert pixels to grayscale if they fall outside the circle.
    - Pixels inside the circle remain in color.
    
|         Input         |               Output               |
|:----------------------:|:---------------------------------------------------------------------------------------------------------------:|
| ![input](pencils.jpg) | ![output](with_circle.jpg) |
    

**3. Partial Color to Gray Conversion with Rectangle (8 points):**

Write code to partially convert a color image to grayscale, using a rectangle to define the area that remains in color. The function should take four inputs: (i) the color image to be converted, (ii) the center coordinates (i, j) of the rectangle, (iii) the height of the rectangle, (iv) the width of the rectangle.

  - image_op/operations.py: Edit the function to_grey_with_rectangle
    - Define a new image and populate pixels with grey values conditionally
    - Convert pixels to grayscale if they fall outside the rectangle.
    - Pixels inside the rectangle remain in color.
    

|        Input        |               Output               |
|:-------------------:|:------------------------:|
| ![input](lenna.png) | ![output](with_rect.jpg) | 
    
**4. Partial Color to Gray Conversion with Parallel Lines (8 points):**

Write code to partially convert a color image to grayscale, using two parallel lines to define the area that remains in color. The function should take three inputs: (i) the color image to be converted, (ii) the parameters of line 1, and (iii) the parameters of line 2. These parameters will define the two parallel lines given by the equations ai + bj + c1 = 0 and ai + bj + c2 = 0, where (i,j) are co-ordinates, and a,b,c are the parameters of the lines.

- image_op/operations.py: Edit the function to_grey_with_parallel_lines
    - Define a new image and populate pixels with grey values conditionally
    - Convert pixels to grayscale if they fall outside the parallel.
    - Pixels between the parallel lines remain in color.
    

|         Input         |               Output               |
|:---------------------:|:----------------------------------:|
| ![input](peacock.jpg) | ![output](with_parallel_lines.jpg) | 
      
**Note:**
We are **restricted from importing cv2, numpy, stats and other third party libraries,** 
with the only exception of math, importing math library is allowed (import math).

While you can import it for testing purposes, the final submission should not contain the following statements.
- import cv2
- import numpy
- import numpy as np
- import stats
- etc...

The essential functions for the assignment are available in the dip module one can import using the following statement
```
import dip
from dip import *
```
The following functions are available

```commandline
from cv2 import namedWindow, imshow, waitKey, imwrite, imread, putText
from cv2 import FONT_HERSHEY_SIMPLEX, LINE_AA
from cv2 import ellipse, rectangle, circle


from random import *
from numpy import zeros, ones, array, shape, arange
from numpy import random
from numpy import min, max
from numpy import uint8
from numpy import inf
from numpy.fft import fft2, fftshift, ifftshift, ifft2

import matplotlib
import matplotlib.pyplot as plt
```

*Assigments that contain any files that import these libraries will not be graded.* 
*Assigments that modify the dip.py file will not be graded.*
   
  - Please do not change the code structure
  - Usage Examples:
   
      - python dip_hw0.py 
    
  - Please make sure the code runs when you run the above command from the prompt/terminal
  - All the output images and files are saved to the "output/" folder

Two images are provided for testing: blackwhite_image.png and color_image.png
  
PS. Please do not change dip.py, dip_hw0.py, requirements.txt, and Jenkinsfile. 

    
| No. | Description                    | Pts         |
|-----|--------------------------------|-------------|
| 1.  | Grey image                     | 6 Pts.      |
| 2.  | Grey image with circle         | 8 Pts.      |
| 3.  | Grey image with rect           | 8 Pts.      |
| 4.  | Grey image with parallel lines | 8 Pts.      |
|     | **Total**                      | **30 Pts.** |

-----------------------

<sub><sup>
License: Property of Quantitative Imaging Laboratory (QIL), Department of Computer Science, University of Houston. This software is property of the QIL, and should not be distributed, reproduced, or shared online, without the permission of the author This software is intended to be used by students of the digital image processing course offered at the University of Houston. The contents are not to be reproduced and shared with anyone without the permission of the author. The contents are not to be posted on any online public hosting websites without the permission of the author. The software is cloned and is available to the students for the duration of the course. At the end of the semester, the GitHub organization is reset, and hence all the existing repositories are reset/deleted, to accommodate the next batch of students.
</sub></sup>


