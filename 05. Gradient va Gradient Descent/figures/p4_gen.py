import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401

BLUE, ORANGE, GREEN, GRAY = '#0173B2', '#DE8F05', '#029E73', '#777777'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10})
rng = np.random.default_rng(7)

# 1. One dataset, four successive regression lines.
x = np.array([1, 2, 3, 4, 5, 6.])
y = np.array([2.0, 3.8, 5.9, 8.2, 9.8, 12.1])
epochs = [(0.15, 0.0, 'epoch 0'), (1.10, 0.35, 'epoch 5'),
          (1.72, 0.38, 'epoch 20'), (2.00, 0.02, 'epoch 80')]
xx = np.linspace(.6, 6.4, 120)
# A wide canvas keeps the four panels legible on 16:9 slides without making
# the enclosing Beamer frame too tall.
fig, axes = plt.subplots(2, 2, figsize=(7.4, 3.3), sharex=True, sharey=True)
for ax, (w, b, label) in zip(axes.flat, epochs):
    ax.scatter(x, y, s=34, color=BLUE, zorder=3, label='dữ liệu')
    ax.plot(xx, w*xx+b, color=ORANGE, lw=2.5, label='dự đoán')
    ax.set_title(label, fontsize=12)
    ax.set_xlim(.5, 6.5); ax.set_ylim(0, 13.2); ax.grid(alpha=.22)
    ax.set_xlabel('x', fontsize=11)
    ax.tick_params(labelsize=10)
axes[0, 0].set_ylabel('y', fontsize=11)
axes[1, 0].set_ylabel('y', fontsize=11)
axes[0, 0].legend(frameon=False, fontsize=9, loc='upper left')
fig.tight_layout()
fig.savefig('figures/p4_regression_epochs.png', dpi=200, bbox_inches='tight')
plt.close(fig)

# 2. Residuals.
w, b = 1.72, .38
yp = w*x+b
fig, ax = plt.subplots(figsize=(5.2, 3.15))
ax.scatter(x, y, color=BLUE, s=36, zorder=3, label='quan sát $y_i$')
ax.scatter(x, yp, color=ORANGE, s=34, marker='s', zorder=3, label='dự đoán $\\hat y_i$')
for xi, yi, pi in zip(x, y, yp):
    ax.vlines(xi, min(yi, pi), max(yi, pi), color=GREEN, lw=2)
ax.plot(xx, w*xx+b, color=ORANGE, lw=1.5, alpha=.8)
ax.annotate('residual $y_i-\\hat y_i$', xy=(4, 8.2), xytext=(4.35, 6.5),
            arrowprops={'arrowstyle': '->', 'color': GREEN}, color=GREEN, fontsize=9)
ax.set(xlabel='x', ylabel='y', xlim=(.5, 6.5), ylim=(0, 13.2))
ax.grid(alpha=.22); ax.legend(frameon=False, fontsize=8, loc='upper left')
fig.tight_layout()
fig.savefig('figures/p4_residuals.png', dpi=200, bbox_inches='tight')
plt.close(fig)

# 3. MSE landscape and same GD trajectory, with a 3D and contour view.
xs = np.array([1., 2.]); ys = np.array([2., 4.])
def loss(W, B):
    return np.mean((W[..., None]*xs + B[..., None] - ys)**2, axis=-1)
wg = np.linspace(-.2, 2.8, 90); bg = np.linspace(-.4, 2.5, 90)
W, B = np.meshgrid(wg, bg); Z = loss(W, B)
path = [(0., 0.)]
w0, b0 = 0., 0.
for _ in range(9):
    err = w0*xs+b0-ys
    w0 -= .12 * 2*np.mean(err*xs); b0 -= .12 * 2*np.mean(err)
    path.append((w0, b0))
path = np.array(path); pz = loss(path[:, 0], path[:, 1])
fig = plt.figure(figsize=(9.4, 4.25))
ax = fig.add_subplot(1, 2, 1, projection='3d')
ax.plot_surface(W, B, Z, cmap='viridis', alpha=.88, linewidth=0, rcount=70, ccount=70)
ax.plot(path[:, 0], path[:, 1], pz+.12, color=ORANGE, marker='o', ms=3, lw=2)
ax.set_xlabel('$w$', labelpad=9); ax.set_ylabel('$b$', labelpad=10); ax.set_zlabel('MSE', labelpad=8)
ax.view_init(elev=28, azim=-132)
ax.tick_params(labelsize=8, pad=1)
ax.set_title('Bề mặt loss', fontsize=13)
ax = fig.add_subplot(1, 2, 2)
cs = ax.contour(W, B, Z, levels=[.08,.35,1.2,4,12], cmap='viridis')
ax.clabel(cs, levels=[.35,4], inline=True, fontsize=8, fmt='%.2g')
ax.plot(path[:, 0], path[:, 1], color=ORANGE, marker='o', ms=5, lw=2.4, label='các bước GD')
ax.scatter([2], [0], s=50, color=GREEN, zorder=4, label='nghiệm tốt nhất')
ax.set(xlabel='$w$', ylabel='$b$', xlim=(-.2, 2.8), ylim=(-.4, 2.5))
ax.tick_params(labelsize=10)
ax.set_title('Đường đồng mức', fontsize=13)
handles, labels = ax.get_legend_handles_labels()
fig.legend(handles, labels, loc='lower center', ncol=2, frameon=False, fontsize=10,
           bbox_to_anchor=(.74, .01))
fig.subplots_adjust(left=.04, right=.99, top=.90, bottom=.20, wspace=.16)
fig.savefig('figures/p4_loss_landscape.png', dpi=200, bbox_inches='tight')
plt.close(fig)

# 4. Polynomial fits: deliberately different degrees on noisy samples.
x = np.linspace(-1, 1, 14); y = np.cos(2.5*x) + .12*rng.normal(size=x.size)
xx = np.linspace(-1.05, 1.05, 400)
fig, axes = plt.subplots(1, 3, figsize=(6.2, 3.45), sharey=True)
for ax, degree, title, color in zip(axes, [1, 4, 12], ['Underfit: bậc 1', 'Phù hợp: bậc 4', 'Overfit: bậc 12'], [ORANGE, GREEN, '#CC79A7']):
    coef = np.polyfit(x, y, degree)
    ax.scatter(x, y, color=BLUE, s=30, zorder=3)
    ax.plot(xx, np.polyval(coef, xx), color=color, lw=2.5)
    ax.plot(xx, np.cos(2.5*xx), color=GRAY, ls='--', lw=1, label='quy luật thật' if degree == 1 else None)
    ax.set_title(title, fontsize=12); ax.set(xlabel='$x$', xlim=(-1.08, 1.08), ylim=(-1.65, 1.55)); ax.grid(alpha=.2)
    ax.tick_params(labelsize=9)
axes[0].set_ylabel('$y$', fontsize=11); axes[0].legend(frameon=False, fontsize=8, loc='lower left')
fig.tight_layout()
fig.savefig('figures/p4_polynomial_fit.png', dpi=200, bbox_inches='tight')
plt.close(fig)

# 5. Coefficient shrinkage, illustrative regularisation paths.
lam = np.linspace(0, 5, 200)
base = np.array([2.2, -1.45, .9, -.45])
fig, axes = plt.subplots(1, 2, figsize=(8.4, 3.1), sharey=True)
for j, c in enumerate(base):
    axes[0].plot(lam, c/(1+.7*lam), lw=2, label=f'$w_{j+1}$')
    axes[1].plot(lam, np.sign(c)*np.maximum(abs(c)-.42*lam, 0), lw=2, label=f'$w_{j+1}$')
for ax, title in zip(axes, ['Ridge (L2): co dần', 'Lasso (L1): có thể về 0']):
    ax.axhline(0, color='black', lw=.8); ax.set(title=title, xlabel='$\\lambda$', xlim=(0,5), ylabel='hệ số' if ax is axes[0] else '')
    ax.tick_params(labelsize=10); ax.title.set_fontsize(12)
    ax.grid(alpha=.22); ax.legend(frameon=False, fontsize=9)
fig.tight_layout()
fig.savefig('figures/p4_ridge_lasso.png', dpi=200, bbox_inches='tight')
plt.close(fig)
