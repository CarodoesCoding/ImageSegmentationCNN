# ImageSegmentationCNN
Using a self-built CNN to segment hand drawings from children.

## Files
**BlackWhite.py** -> File for creating Segmentation Masks out of already cut out images (Needed for training the CNN and comparing the results)

**LoadCNN.ipynb** -> Jupyter Notebook that allows the image segmentation with pretrained model, for example modelv1.keras

**TrainCNN.ipynb** -> In this file the model is created and trained from scratch

## Training Set
As I unfortunately do not have the rights to the training set I used, I am not able to realease it to the public. With another training set the results may vary.

## Info on Training Process
As the data set I had used only contained around 100 usable Pictures, I had to rely heavily on image augmentation to achieve any result. Unfortunately, because of this, the results are not perfect. In a scenario with a significantly larger data set, I believe the results could have been a lot better. I would also recommend to then use less image augmentation.

## Paper
This CNN was part of my bachelor thesis. A shorter summary of my thesis has been published as a paper under the following DOI: 10.18420/AKWI2025_12
