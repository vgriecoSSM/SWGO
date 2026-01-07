import numpy as np

def generate_array(R_min, R_max, dr, d_ring):
    points = []
    r_values = np.arange(R_min, R_max + dr, dr)

    for r in r_values:
        circumference = 2 * np.pi * r
        num_points = max(int(np.round(circumference / d_ring)), 1)
        theta_values = np.linspace(0, 2*np.pi, num_points, endpoint=False)

        for theta in theta_values:
            x = r * np.cos(theta)
            y = r * np.sin(theta)
            points.append((x, y))

    return np.array(points)

def calculate_FF(R_min : float, R_max : float, tank_diam : float, n_tank : int):
    A_array = np.pi*(R_max**2 -R_min**2)
    A_tank = np.pi*(tank_diam/2)**2
    FF = (n_tank*A_tank)/A_array
    return FF*100

def write_array_pos_txt(file_path, x : list, y : list, r : list):
    np.savetxt(file_path, np.column_stack((x, y, r)), 
               header="x_tank[m] y_tank[m] r_tank[m]", fmt="%.2f")