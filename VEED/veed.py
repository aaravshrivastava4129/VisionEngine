import numpy as np
from numba import njit

class VEED:

    def calculate_gradient(self, frame):
        frame = frame.astype(np.float32)

        gx = frame[1:-1, 2:] - frame[1:-1, :-2]
        gy = frame[2:, 1:-1] - frame[:-2, 1:-1]

        return gx, gy

    def calculate_gradient_products(self, gx, gy):

        ix2 = gx * gx
        iy2 = gy * gy
        ixy = gx * gy

        return ix2, iy2, ixy  


    def calculate_harris_response(self, ix2, iy2, ixy):
        k = 0.04
    
        determinant = ix2 * iy2 - ixy**2
        trace = ix2 + iy2
    
        return determinant - k * (trace * trace)

    def threshold_edges(self, response, threshold_ratio=0.0001):
        threshold = np.min(response) * threshold_ratio
        edge_mask = response < threshold

        return edge_mask

    def extract_coordinates(self, filtered_mask):
        y, x = np.where(filtered_mask)
        coordinates = np.column_stack((x + 1, y + 1))
        
        return coordinates

    def dfs(self, edge_mask, min_edge_size=20):
        return optimized_dfs(edge_mask, min_edge_size)


@njit(cache=True)
def optimized_dfs(edge_mask, min_edge_size):
    height, width = edge_mask.shape

    visited = np.zeros_like(edge_mask)
    filtered_mask = np.zeros_like(edge_mask)

    for y in range(height):
        for x in range(width):

            if not edge_mask[y, x] or visited[y, x]:
                continue

            stack = [(x, y)]
            component = []

            visited[y, x] = True

            while stack:

                cx, cy = stack.pop()
                component.append((cx, cy))

                for i in range(-1, 2):
                    for j in range(-1, 2):

                        if i == 0 and j == 0:
                            continue

                        nx = cx + i
                        ny = cy + j

                        if 0 <= nx < width and 0 <= ny < height:

                            if edge_mask[ny, nx] and not visited[ny, nx]:

                                visited[ny, nx] = True
                                stack.append((nx, ny))

            if len(component) >= min_edge_size:
                for cx, cy in component:
                    filtered_mask[cy, cx] = True

    return filtered_mask