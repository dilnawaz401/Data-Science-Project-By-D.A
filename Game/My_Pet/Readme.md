# Interactive Pet Animation Using Python Tkinter

## Project Description

The **Interactive Pet Animation** is a Python-based graphical application developed using the Tkinter library. The main objective of this project is to create an animated virtual pet that can display different facial expressions based on user interactions. It provides a simple and interactive graphical user interface where users can control the pet's emotions by clicking different buttons.

The application uses Python's built-in Tkinter library to create a graphical window and Canvas widget to draw the virtual pet. The pet is designed with basic geometric shapes, including ovals, lines, and arcs, to represent its body, feet, eyes, pupils, eyebrows, and mouth. Different colors and shapes are used to make the character visually attractive and expressive.

The main feature of this project is its ability to display multiple facial expressions, such as Normal, Smile, Sad, Worried, Angry, Sleepy, Surprised, and Wink. Each expression is implemented through separate Python functions that modify the coordinates and properties of the Canvas objects. When a user clicks an expression button, the corresponding function updates the pet's facial features dynamically without restarting the application.

For example, the Smile function changes the mouth position to create a smiling expression, while the Sadness function adjusts the eyebrows and mouth to represent sadness. Similarly, the Angry and Surprised functions modify the facial features to display different emotions.

The application also includes an Exit button that allows users to close the program easily. The interface is designed with a black background and a golden-colored pet character to provide a simple and attractive visual appearance.

This project demonstrates the practical implementation of Python programming concepts, including functions, event handling, GUI development, object manipulation, and interactive user interfaces. It also provides an understanding of how graphical objects can be dynamically modified using the Tkinter Canvas widget.

## Key Features

1. **Interactive Virtual Pet:** Displays a graphical pet character with different facial expressions.
2. **Multiple Emotions:** Supports eight expressions: Normal, Smile, Sad, Worried, Angry, Sleepy, Surprised, and Wink.
3. **Dynamic Facial Changes:** Updates the eyes, eyebrows, pupils, and mouth according to the selected emotion.
4. **Button-Based Interaction:** Allows users to change expressions by clicking buttons.
5. **Canvas-Based Drawing:** Uses geometric shapes such as ovals, lines, and arcs to create the pet.
6. **User-Friendly Interface:** Provides a simple graphical interface with clearly labelled buttons.
7. **Exit Functionality:** Allows users to close the application using the Exit button.

## Technologies Used

- **Programming Language:** Python
- **GUI Library:** Tkinter
- **Graphics:** Canvas Widget
- **GUI Components:** Button, Frame
- **Drawing Elements:** Oval, Line, Arc

## Working Methodology

1. Initialize the Tkinter application window.
2. Create a Canvas widget with a black background.
3. Draw the pet's body and feet using oval shapes.
4. Create eyes and pupils using additional oval shapes.
5. Draw eyebrows using line elements.
6. Create the mouth using an arc shape.
7. Define separate functions for different facial expressions.
8. Modify the coordinates and configurations of Canvas objects whenever an expression is selected.
9. Connect each expression function to its corresponding button using event handling.
10. Run the application using the Tkinter main event loop.

## Project Objectives

- To develop an interactive virtual pet using Python.
- To understand graphical user interface development.
- To implement event-driven programming.
- To learn how to draw and manipulate graphical objects using Canvas.
- To demonstrate the use of functions for managing different application states.
- To create an engaging application through button-based user interaction.

## Conclusion

The Interactive Pet Animation project demonstrates how Python Tkinter can be used to develop interactive graphical applications. By combining Canvas drawing, event handling, and Python functions, the application allows users to control a virtual pet and change its facial expressions dynamically.

This project improves practical understanding of GUI development, graphical object manipulation, event-driven programming, and Python fundamentals. It provides a foundation for developing more advanced interactive applications and virtual character-based systems.