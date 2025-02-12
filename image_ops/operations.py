import math
from dip import *
"""
Do not import cv2, numpy and other third party libs
"""


class Operation:

    def __init__(self):
        pass

    def to_greyimage(self, image):

        #dimensions height and width
        height = len(image)
        width = len(image[0])

        output_image = image.copy()
        for i in range(height):
            for j in range(width):
                b, g, r = image[i][j]

                #changing the values into integers
                b, g, r = int(b), int(g), int(r)

                #average
                grey = (b + g + r) //3
                output_image[i][j]=(grey, grey, grey)
                #solved

        """
          Converts a color image to a grey image. All pixels are converted into grey value.

          image: the input color image
          return: output_image
          """

        return output_image # Currently the input image is returned, replace this with the correct output

    def to_grey_with_circle(self, image, center, radius):

        height = len(image)
        width = len(image[0])
        center_x, center_y = center

        output_image = image.copy()
        for i in range(height):
            for j in range(width):
                b, g, r = image[i][j]
                # changing the values into integers
                b, g, r = int(b), int(g), int(r)
                distance = math.sqrt((i-center_x)**2 + (j-center_y)**2)
                if distance > radius:
                    grey = (b + g + r) // 3
                    output_image[i][j] = (grey, grey, grey)
                else:
                    output_image[i][j] = (b, g, r)

        """
          Convert a color image partially in to a grey image.
          All pixels are converted to grey values, with the exception of pixels that falls with a predefined circle

          image: the input color image
          center: center of the circle
          radius: radius of the circle

          return: output_image
        """

        return  output_image

    def to_grey_with_rectangle(self, image, center, height, width):


        #center_x, center_y = center

        #image_height, image_width = image.shape
        center_x = center[0]
        center_y = center[1]
       # top = max(0,center_x - height//2)
        #bottom = min(height-1, center_x + height //2)
        #left = max(0,center_y - width//2)
        #right = min(width-1,center_y + width//2)

        output_image = image.copy()
        for i in range(image.shape[0]):
            for j in range(image.shape[1]):
                b, g, r = image[i][j]
                # changing the values into integers
                b, g, r = int(b), int(g), int(r)

                if not ((center_x - width // 2) <= i <= (center_x + width // 2) and (center_y - height // 2) <= j <= (
                        center_y + height // 2)):
                    grey = (b + g + r) // 3
                    output_image[i][j] = (grey, grey, grey)

                else:
                    output_image[i][j] = (b, g, r)

        """
          Convert a color image partially in to a grey image.
          All pixels are converted to grey values, with the exception of pixels that falls within a predefined rectangle

          image: the input color image
          center: center of the rectangle
          height: height of the rectangle
          width: width of the rectangle

          return: output_image
        """

        return output_image

    def to_grey_with_parallel_lines(self, image, line_1, line_2):
        height, width, _ = shape(image)
        output_image = image.copy()



        # Unpack the parameters of the lines
        a1, b1, c1 = line_1
        a2, b2, c2 = line_2

        # Iterate through each pixel in the image
        for i in range(height):
            for j in range(width):

                line1_value = a1 * i + b1 * j + c1

                line2_value = a2 * i + b2 * j + c2


                if line1_value == 0 or line2_value == 0:
                    b, g, r = image[i][j]
                    # changing the values into integers
                    b, g, r = int(b), int(g), int(r)
                    grey = (b + g + r) // 3

                    output_image[i, j] = [grey, grey, grey]
                else:
                    # Keep the original color
                    output_image[i, j] = image[i, j]


        """
          Convert a color image partially in to a grey image.
          All pixels are converted to grey values, with the exception of pixels that falls between two parallel lines

          image: the input color image
          line_1: parameters of line (ax+by+c), the parameters are defined as a dict {'a': <a>, 'b': <b>, 'c': <c>}
          line_2: parameters of line (ax+by+c), the parameters are defined as a dict {'a': <a>, 'b': <b>, 'c': <c>}

          return: output_image
        """

        return output_image

   