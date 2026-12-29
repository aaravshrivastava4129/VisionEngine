import numpy as np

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

    def get_neighbours(self, x, y, edge_mask):

        height, width = edge_mask.shape

        offsets = [-1, 0, 1]
        neighbours = []

        for i in offsets:
            for j in offsets:
                if i == 0 and j == 0:
                    continue
                Nx = x + i
                Ny = y + j

                if 0 <= Nx < width and 0 <= Ny < height:
                    if edge_mask[Ny, Nx]:
                        neighbours.append((Nx, Ny))

        return neighbours


    def dfs(self, edge_mask, min_edge_size=20):
        points = np.argwhere(edge_mask)
        visited = np.zeros_like(edge_mask, dtype=bool)
        filtered_mask = np.zeros_like(edge_mask, dtype=bool)
        

        for y, x in points:
            
            if visited[y, x]:
                continue
        
            stack = [(x, y)]
            component = []

            visited[y, x] = True

            while stack:
                cx, cy = stack.pop()
                component.append((cx, cy))
                
                neighbours = self.get_neighbours(cx, cy, edge_mask)

                for Nx, Ny in neighbours:
                    if not visited[Ny, Nx]:
                        visited[Ny, Nx] = True
                        stack.append((Nx, Ny))


            if len(component) >= min_edge_size:
                for cx, cy in component:
                    filtered_mask[cy, cx] = True

        return filtered_mask