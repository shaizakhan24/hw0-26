import math
from dip import *
"""
Do not import cv2, numpy and other third party libs
"""


class Operation:

    def __init__(self):
        pass

    def to_greyimage(self, image):
        """
          Converts a color image to a grey image. All pixels are converted into grey value.

          image: the input color image
          return: output_image
          """

        #Solve The assignment
        #Solve part 1

        return image # Currently the input image is returned, replace this with the correct output

    def to_grey_with_circle(self, image, center, radius):
        """
          Convert a color image partially in to a grey image.
          All pixels are converted to grey values, with the exception of pixels that falls with a predefined circle

          image: the input color image
          center: center of the circle
          radius: radius of the circle

          return: output_image
        """

        return  image

    def to_grey_with_rectangle(self, image, center, height, width):
        """
          Convert a color image partially in to a grey image.
          All pixels are converted to grey values, with the exception of pixels that falls within a predefined rectangle

          image: the input color image
          center: center of the rectangle
          height: height of the rectangle
          width: width of the rectangle

          return: output_image
        """

        return image

    def to_grey_with_parallel_lines(self, image, line_1, line_2):
        """
          Convert a color image partially in to a grey image.
          All pixels are converted to grey values, with the exception of pixels that falls between two parallel lines

          image: the input color image
          line_1: parameters of line (ax+by+c), the parameters are defined as a dict {'a': <a>, 'b': <b>, 'c': <c>}
          line_2: parameters of line (ax+by+c), the parameters are defined as a dict {'a': <a>, 'b': <b>, 'c': <c>}

          return: output_image
        """

        return image

   