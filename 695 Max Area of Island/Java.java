// 695 Max Area of Island
// Language: Java
// First recorded: 2025-11-28 10:56:01 UTC
// Runtime: Not recorded
// Memory: Not recorded

import java.util.*;

class Solution {
    public int maxAreaOfIsland(int[][] grid) {
        int max = 0;
        for(int x = 0; x < grid.length; x++) {
            for(int y = 0; y < grid[0].length; y++) {
                if (grid[x][y] == 1) {
                    max = Math.max(dfs(grid, x, y), max);
                }

            }
        }
        return max;
    }
    public int dfs(int[][] grid, int x, int y) {
        if(x < 0 || y < 0 || x >= grid.length || y >= grid[0].length || grid[x][y] == 0) {
            return 0;
        }
        grid[x][y] = 0;
        return 1 + dfs(grid, x-1, y) + dfs(grid, x, y-1) + dfs(grid, x+1, y) + dfs(grid, x, y+1);
    }
}
