Potato Tare Estimation from RGB Images
Overview

This repository contains a Python-based image analysis workflow for estimating potato tare from RGB images.

The method uses manually annotated images as reference data and exploits differences in RGB colour between potatoes and surrounding soil. Potatoes are generally lighter and more yellow than soil and soil clods. The workflow therefore uses the average RGB characteristics of pixels annotated as potatoes to classify pixels within the relevant image area.

The approach was developed for the analysis of potato samples/images obtained during agricultural research and can be adapted to other datasets with similar image characteristics.

Workflow

The analysis consists of the following main steps:

Load manually annotated reference images.
Load the corresponding original RGB images.
Extract pixel counts from the annotation masks.
Identify pixels annotated as potatoes.
Calculate the mean and standard deviation of the RGB values of the annotated potato pixels.
Use the RGB characteristics of the annotated potatoes to classify pixels within the annotated region.
Classify pixels as:
Potato – light/yellow pixels
Soil – darker pixels
Calculate the number of pixels assigned to each class.
Generate visual comparison images showing the original image and the resulting classification.

The resulting pixel counts can subsequently be used to estimate the proportion of soil or other non-potato material in a potato sample.

Method
Reference annotations

The method requires manually annotated images corresponding to the original RGB images.

The annotation images are used to define the areas of interest and provide reference information for potato pixels.

The current implementation uses specific pixel values in the annotation images:

Annotation value	Interpretation
20	Annotation class 1
25	Annotation class 2
32	Annotation class 3
126	Potato reference pixels

The value 126 is specifically used to identify pixels classified as potatoes for calculating the reference RGB characteristics.

Potato colour characteristics

For each image, the mean RGB values of the annotated potato pixels are calculated:

Mean R = average red value of annotated potato pixels
Mean G = average green value of annotated potato pixels
Mean B = average blue value of annotated potato pixels

The current classification uses the sum of the red and green channels:

R + G > mean(R_potato) + mean(G_potato) + 40

Pixels satisfying this condition are classified as potato.

Pixels not satisfying the threshold are classified as soil.

This approach is based on the assumption that potatoes are generally lighter and more yellow than the surrounding soil.

Output

For each analysed image, the script produces a PNG file containing two panels:

Left: original RGB image
Right: pixel classification

The classification is visualized as:

Yellow: pixels classified as potato
Red: pixels classified as soil

Output files are saved using the following naming convention:

lichtdonker_aard0.png
lichtdonker_aard1.png
lichtdonker_aard2.png
...

The script also stores the number of pixels assigned to each classification in the matrixSCP_N matrix.

Requirements

The code requires Python 3 and the following packages:

NumPy
OpenCV
scikit-image
SciPy
pandas
Matplotlib
Pillow
scikit-learn

Install the required packages using:

pip install numpy opencv-python scikit-image scipy pandas matplotlib pillow scikit-learn
Input Data

The workflow requires two directories:

Photos - raw/
Photos - AVR annotated/
Raw images

The Photos - raw/ directory contains the original RGB images.

Annotated images

The Photos - AVR annotated/ directory contains the corresponding manually annotated images.

The raw and annotated images must correspond to each other and be stored in the same order, as the current implementation matches them based on their position in the file lists.

For a more robust implementation, it is recommended to match images based on their filenames rather than their directory order.

Configuration

The input and output directories are defined at the beginning of the script:

image_mask_path = "C:/path/to/Photos - AVR annotated/"
image_path = "C:/path/to/Photos - raw/"
pathout = "C:/path/to/python_output/"

These paths should be changed according to the local dataset.

Selecting Images

The script can be configured to analyse only a subset of the images.

For example:

images = os.listdir(image_path)[4:9]
images_mask = os.listdir(image_mask_path)[4:9]

This analyses images 5–9 in the directory listing.

The selected image range must be identical for the raw images and corresponding annotation masks.

Example Classification

The classification is performed within the annotated region:

if pixel1 != 0:
    pixel = image[i, j, 0:2]

    if np.sum(pixel) > (gemr + gemg + 40):
        output_image[i, j] = [255, 255, 0]
    else:
        output_image[i, j] = [250, 0, 0]

The additional threshold of 40 controls how much lighter a pixel must be compared with the average annotated potato colour.

Threshold sensitivity

The value 40 is an empirical threshold:

gemr + gemg + 40

Increasing this value makes the classification more conservative and results in fewer pixels being classified as potato.

Decreasing it makes the classification more permissive and results in more pixels being classified as potato.

This parameter should therefore be calibrated using independent reference images or manually measured potato/soil proportions.

Interpretation of the Results

The pixel counts generated by the script can be used to calculate the relative amount of potato and non-potato material within the analysed region.

For example:

Potato pixels
---------------------------- × 100
Total classified pixels

can be used as an estimate of the potato fraction.

Conversely:

Soil pixels
---------------------------- × 100
Total classified pixels

can be used as an estimate of the soil fraction.

If the objective is to estimate potato tare, the relationship between the image-derived soil fraction and an independently measured tare value should be calibrated using samples with known tare.

Important Limitations

The current implementation is a prototype and has several limitations.

Fixed colour threshold

The classification is based on a fixed threshold relative to the mean RGB values of annotated potatoes. Changes in:

illumination,
camera settings,
soil colour,
potato variety,
potato skin colour,
image background,
shadows,
moisture,

may influence the classification.

Image ordering

The script currently uses:

os.listdir()

and assumes that the raw images and annotation images are returned in the same order.

This can potentially lead to incorrect image/mask combinations.

A future version should match images using filenames or unique image identifiers.

Pixel-based classification

The current approach classifies individual pixels and does not explicitly account for potato shape or object structure.

Additional image-processing methods such as:

morphological filtering,
connected-component analysis,
object segmentation,
colour-space transformations,
machine-learning classification,

could potentially improve robustness.

Manual annotations

The method depends on manually annotated images for calibration. The quality and representativeness of these annotations therefore directly affect the classification.

Recommended Improvements

Several improvements could be implemented in future versions:

Automatic image–mask matching based on filenames.
Conversion from RGB to alternative colour spaces such as HSV or Lab.
Automatic threshold optimization.
Object-based potato segmentation.
Removal of small isolated classified regions.
Calibration against measured potato tare.
Validation using an independent test dataset.
Evaluation using classification metrics such as accuracy, precision, recall and F1-score.
Development of a machine-learning model for potato/soil classification.
Automatic generation of a dataset containing predicted potato and soil fractions.
Project Structure

A recommended project structure is:

potato-tare-estimation/
│
├── README.md
├── potato_tare.py
│
├── data/
│   ├── raw/
│   └── annotated/
│
├── output/
│
└── requirements.txt

A requirements.txt file can contain:

numpy
opencv-python
scikit-image
scipy
pandas
matplotlib
Pillow
scikit-learn

Install the dependencies with:

pip install -r requirements.txt
Reproducibility

For reproducible results, it is recommended to:

use the same camera and imaging setup;
keep illumination conditions as consistent as possible;
use standardized image acquisition distances;
maintain consistent image exposure;
use representative potato annotations;
record the threshold used for each analysis;
validate image-based estimates against physically measured tare.
Applications

The workflow can be used as a starting point for automated analysis of potato samples, particularly for investigating:

soil contamination of harvested potatoes;
potato tare;
differences between harvesting conditions;
differences between varieties;
effects of soil type;
effects of harvesting or cleaning equipment;
automated quality assessment of potato samples.
Status

Prototype / research code

This repository contains research code developed for experimental image analysis. The current implementation should be considered a prototype rather than a validated commercial potato-tare measurement system.

Author

Sofie Landschoot

Ghent University (UGent)
