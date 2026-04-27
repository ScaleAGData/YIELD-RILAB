# -*- coding: utf-8 -*-
"""
Created on Mon Jan 13 12:53:23 2025

@author: slandsch
"""

import cv2
import numpy as np
import os
import skimage as ski
from skimage import io, color, morphology
import matplotlib.pyplot as plt
import numpy as np
from skimage import morphology
import scipy
from scipy import ndimage
import cv2
import pandas as pd
import matplotlib.pyplot as plt
import skimage.morphology, skimage.data
from skimage.morphology import reconstruction
from PIL import Image
from sklearn.cluster import KMeans

########################################
#avr annotated images
image_mask_path="C:/Users/Public/OneDrive - UGent/VITO/Data 2025/Photos - AVR annotated/"
images_mask=os.listdir(image_mask_path)

#original
image_path="C:/Users/Public/OneDrive - UGent/VITO/Data 2025/Photos - raw/"
images=os.listdir(image_path)

pathout="C:/Users/Public/OneDrive - UGent/VITO/Data 2025/python_output/"

matrixSCP_mask=np.zeros((len(images),3))
for i in range(0,(len(images))): 
   image_mask=cv2.imread(image_mask_path+images_mask[i])
   matrixSCP_mask[i,2]=np.sum(image_mask[:,:,1]==20) 
   matrixSCP_mask[i,1]=np.sum(image_mask[:,:,1]==32) 
   matrixSCP_mask[i,0]=np.sum(image_mask[:,:,1]==25) 
   
image=cv2.imread(image_path+images[0])
image=cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
plt.figure()
plt.imshow(image)

im2=image_mask.copy()
im2[image_mask[:,:,1]==20,:]=[255,255,0]
im2[image_mask[:,:,1]==25,:]=[250,0,0]
im2[image_mask[:,:,1]==32,:]=[0,0,255]

#om enkel de beelden van veld 1 te analyseren moet aangepast worden afhankelijk van hoeveel masks er van veld 1 zijn
#images=os.listdir(image_path)[0:4]
#images_mask=os.listdir(image_mask_path)[0:4]

#dit inschakelen en lijn 37 38 uitzetten om enkel de beelden van veld2 te analyseren
images=os.listdir(image_path)[4:9]
images_mask=os.listdir(image_mask_path)[4:9]

#############ik dacht nog aan iets anders#############
#aardappels zijn normaal bleker dan de aarde errond
#bereken de gemiddelde kleur van wat door AVR als aardappel geclasseerd is
#som van R + G  is hoog => bleker geler van kleur
matrixSCP_N=np.zeros((len(images),3))

for k in range(0,(len(images))): 
   image=cv2.imread(image_path+images[k])
   image=cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
   
   imagea=cv2.imread(image_mask_path+images_mask[k])
   #imagec=cv2.imread(image_pathc+imagesc[k])
   
   aardappel=imagea[:,:,0]==126
   gemr=np.mean(image[aardappel,0])
   gemg=np.mean(image[aardappel,1])
   gemb=np.mean(image[aardappel,2])
   
   rsd=np.std(image[aardappel,0])
   gsd=np.std(image[aardappel,1])
  # Classify each pixel met lus of alle pixels gaan en zelf een kleur geven aan wat als aardappel soil clumb and aarde op aardappel geklassificeerd werd
   output_image = image.copy()
   for i in range(image.shape[0]):
      for j in range(image.shape[1]):
         pixel1 = imagea[i,j,0]
         #pixel2 = imagec[i,j,2]
         #enkel in de zone  de geel gekleurd is pixles classiferen als aardappel of soil on potatoe
         if (pixel1 !=0):
            pixel = image[i, j,0:2]
            if np.sum(pixel)>(gemr+gemg+40):
               #classification == "potato"
               output_image[i, j] = [255,255,0]  # yellow for potato
            else:
             #classification == "soil"
             output_image[i, j] = [250, 0, 0]  # Red for soil
            
         #if (pixel2 !=0):
            # classification ="clumb"
            # output_image[i, j] = [0, 0, 255]  # Blue for clumb
   
   matrixSCP_N[k,0]=np.sum(output_image[:,:,0]==250) 
   matrixSCP_N[k,2]=np.sum(output_image[:,:,0]==255) 
   matrixSCP_N[k,1]=np.sum(output_image[:,:,2]==255) 
    
   
    # Create a figure
   plt.figure(figsize=(10, 5))

   # Display the first image
   plt.subplot(1, 2, 1)  # 1 row, 2 columns, first subplot
   plt.imshow(image)
   plt.axis('off')  # Hide axes for the first image

   # Display the second image
   plt.subplot(1, 2, 2)  # 1 row, 2 columns, second subplot
   plt.imshow(output_image)
   plt.axis('off')  # Hide axes for the second image

# Save the plot to a file
   naam=pathout+"lichtdonker_aard"+str(k)+".png"
   plt.savefig(naam, bbox_inches='tight') 


      
                                                 
     
 