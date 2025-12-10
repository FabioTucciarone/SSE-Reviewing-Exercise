# AI generated Heat Equation solver

An extremely simple heat equation solver that is configurable using a `.yaml` file and outputs the result as a `.png`.

Uses AI: RAI (https://rai.uni-stuttgart.de/) to implement the entirety of this code.

## Prompts given to the AI

```
Generate a small Python code that solves the 2D heat equation with customizable homogenous dirichlet boundary conditions on a quadratic grid of variable size.
Plot the result using matplotlib.pyplot.imshow.
Initialize the temperature field with a radius 5 non-zero circle at the center.
```

```
Can you make the program read the boundary conditions, grid size, resolution, time steps and radius of the initial circle form a yaml configuration file?
```

```
Can you make the program output a png file of the result?
```