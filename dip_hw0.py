"""dip_hw0.py: Starter file to run homework 0"""
__author__ = "Pranav Mantini"

__version__ = "1.0.1"

from dip import *
from image_ops import operations


def display_image(window_name, image):
    """A function to display image"""
    namedWindow(window_name)
    imshow(window_name, image)
    waitKey(0)

def main():
    # Load images
    lenna = imread("lenna.png")
    pencils = imread("pencils.jpg")
    peacock = imread("peacock.jpg")

    outputDir = 'output/'
    operation_obj = operations.Operation()

    # Convert to grey images
    greyimage = operation_obj.to_greyimage(lenna)
    output_image_name = outputDir + 'greyimage.jpg'
    imwrite(output_image_name, greyimage)

    # Convert to grey images with circle
    # parameters
    center = (185, 295)
    radius = 100
    greyimage = operation_obj.to_grey_with_circle(pencils, center, radius)
    output_image_name = outputDir + 'greyimage_with_circle.jpg'
    imwrite(output_image_name, greyimage)

    # Convert to grey images with rectangle
    # parameters
    center = (256, 256)
    width, height = 100, 150
    greyimage = operation_obj.to_grey_with_rectangle(lenna, center, width, height)
    output_image_name = outputDir + 'greyimage_with_rect.jpg'
    imwrite(output_image_name, greyimage)

    # Convert to grey images with parallel lines
    # parameters
    line_1 = {"a": -1.5, "b": -1, "c": 420}
    line_2 = {"a": -1.5, "b": -1, "c": 770}

    greyimage = operation_obj.to_grey_with_parallel_lines(peacock, line_1, line_2)
    output_image_name = outputDir + 'greyimage_with_parallel_lines.jpg'
    imwrite(output_image_name, greyimage)


if __name__ == "__main__":
    main()







