import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from Lab3.Elemental_Rotations.lab3_ex4_1 import RotX, RotZ
from Lab3.Homo_Transforms.lab3_ex4_3 import RpToTrans

def plot_frame(ax, T, label, scale=0.5):
    origin = T[:3, 3]
    colors = ['r', 'g', 'b']
    for i, color in enumerate(colors):
        direction = T[:3, i] * scale
        ax.quiver(*origin, *direction, color=color, linewidth=2)
    ax.text(origin[0], origin[1], origin[2] + 0.05, label,
            fontsize=10, fontweight='bold')

T1  = RpToTrans(RotZ(np.pi/4), np.array([1, 0, 0]))
T2  = RpToTrans(RotX(np.pi/6), np.array([0, 1, 0]))
T12 = T1 @ T2

fig = plt.figure(figsize=(9, 7))
ax  = fig.add_subplot(111, projection='3d')

plot_frame(ax, np.eye(4), '{s}')
plot_frame(ax, T1,        '{b}')
plot_frame(ax, T12,       '{c}')

ax.set_xlim([-0.5, 2.5])
ax.set_ylim([-0.5, 2.5])
ax.set_zlim([-0.5, 1.5])
ax.set_xlabel('X'); ax.set_ylabel('Y'); ax.set_zlabel('Z')
ax.set_title('Lab 3 — Frame Visualization\nRed=X  Green=Y  Blue=Z')

from matplotlib.lines import Line2D
ax.legend(handles=[
    Line2D([0],[0], color='r', lw=2, label='X-axis'),
    Line2D([0],[0], color='g', lw=2, label='Y-axis'),
    Line2D([0],[0], color='b', lw=2, label='Z-axis'),
], loc='upper left')

plt.tight_layout()
plt.savefig('lab3_frames.png', dpi=150, bbox_inches='tight')
print("Saved: lab3_frames.png")
plt.show()
