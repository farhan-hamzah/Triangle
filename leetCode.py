class Solution:
    def minimumTotal(self, triangle: List[List[int]]) -> int:
        # Mulai dari baris kedua terakhir sampai atas
        for row in range(len(triangle) - 2, -1, -1):
            for col in range(len(triangle[row])):
                # Update setiap elemen dengan nilai minimum dari dua anak di bawahnya
                triangle[row][col] += min(triangle[row + 1][col], triangle[row + 1][col + 1])
        
        # Nilai minimum total akan berada di puncak
        return triangle[0][0]
