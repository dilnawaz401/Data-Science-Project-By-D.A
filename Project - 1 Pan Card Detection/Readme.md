# PAN Card Tampering Detection System

## Project Description

The **PAN Card Tampering Detection System** is a Python-based image processing application developed to identify possible modifications, alterations, or visual inconsistencies in PAN card images. The main objective of this project is to compare an uploaded PAN card image with an original reference image and detect differences that may indicate potential tampering.

The system uses advanced image processing techniques and computer vision libraries such as **OpenCV, NumPy, and Scikit-image** to perform image comparison and analysis. It uses the **Structural Similarity Index Measure (SSIM)** algorithm to calculate the similarity between the original reference image and the uploaded image. Based on the comparison, the system generates a similarity score that represents how visually similar the two images are.

When a user uploads a PAN card image in JPG, JPEG, or PNG format, the application processes the image by resizing it to a standard dimension and converting it into grayscale. Both images are then compared using the SSIM algorithm to identify differences in their visual structures. A difference map is generated to represent the variations between the images, while thresholding techniques are applied to identify areas that appear significantly different.

The detected difference regions are highlighted with red bounding boxes on the uploaded image, making it easier for users to identify potentially modified areas. The application also displays the original reference image, uploaded image, difference map, and threshold map together for better visual understanding and analysis.

The project provides an interactive and user-friendly interface developed using **Streamlit**, allowing users to upload images and view comparison results without requiring technical knowledge of image processing.

This project demonstrates the practical implementation of computer vision, digital image processing, image similarity measurement, and automated visual comparison techniques. It helps users understand how image processing algorithms can be applied to document comparison and preliminary tampering analysis.

## Key Features

1. **Image Upload:** Allows users to upload PAN card images in JPG, JPEG, and PNG formats.
2. **Reference Image Comparison:** Compares the uploaded image with a predefined original reference image.
3. **Image Similarity Calculation:** Uses the SSIM algorithm to calculate the visual similarity percentage between two images.
4. **Difference Detection:** Identifies visual differences between the uploaded image and the reference image.
5. **Tampered Region Highlighting:** Uses red bounding boxes to highlight areas where differences are detected.
6. **Difference Map Generation:** Generates a visual representation of differences between both images.
7. **Threshold Analysis:** Applies image thresholding to identify regions with significant visual variations.
8. **Interactive Dashboard:** Provides an easy-to-use Streamlit interface for uploading images and viewing results.

## Technologies and Libraries Used

- **Python:** Main programming language used to develop the application.
- **OpenCV:** Used for image reading, resizing, grayscale conversion, thresholding, and image processing.
- **NumPy:** Used for numerical operations and image array manipulation.
- **Scikit-image:** Used to calculate image similarity through the Structural Similarity Index (SSIM).
- **Streamlit:** Used to develop the interactive user interface.
- **Pillow:** Included as an image-handling dependency.

## Working Methodology

The application follows a systematic image comparison process:

1. Load the original reference PAN card image.
2. Allow the user to upload a PAN card image.
3. Read and resize both images to identical dimensions.
4. Convert both images into grayscale.
5. Apply the SSIM algorithm to calculate the similarity score and generate a difference map.
6. Convert the difference map into an appropriate image format.
7. Apply Otsu thresholding to identify different regions.
8. Detect contours around the identified regions.
9. Draw red bounding boxes around the detected differences.
10. Display the similarity percentage and visual comparison results on the Streamlit dashboard.

## Project Objective

The primary objective of this project is to develop an image-based document comparison system that can identify visual inconsistencies in PAN card images. It aims to demonstrate how computer vision and image processing techniques can assist in preliminary document tampering analysis through automated image comparison.

## Conclusion

The PAN Card Tampering Detection System demonstrates how Python and computer vision technologies can be used to compare digital document images and identify possible visual alterations. By combining OpenCV, SSIM, NumPy, and Streamlit, the application provides a simple platform for image comparison, similarity measurement, and visualization of detected differences.

**Note:** This application performs visual comparison against a predefined reference image. It does not independently verify PAN card authenticity, validate PAN information, or conclusively establish whether a document is forged.