# 候选相界的三分之一次幂窗口

研究推导，待复核。沿用[共同窗口](bulk.md)的 $G_0=U(0)$、$b_N=NG_0-\sigma$、$d=b_N-\beta$、$z=\beta m_*^2$、$T=(4\pi d_+/N)^2$、$J$、$\chi$、$\tau$。其中 $\sigma>0$ 由[动量积分](shift.md#结论)给出。常数允许依赖 $C_0$，$\lesssim_*$ 省略固定的 $\log(2N)$ 幂。对充分大的 $N$，
$$
 \boxed{\quad
       |\beta_*-b_N|+\sup_{\alpha\in\partial\{m_*>0\}}|\alpha-b_N|
                                                 \lesssim_* N^{-1/3}.
 \quad}                                                              \tag{1}
$$
在 $\beta\ge\beta_*$ 的任何可和点有
$$
                  \chi\gtrsim_*N^{8/3},\qquad
                  \tau\lesssim_*N^{-4/3}.                           \tag{2}
$$
更一般地，固定 $|\beta-NG_0|\le C_0$，有
$$
 \boxed{\begin{aligned}
   |z-(-d)_+|+\sup_x|\beta(g(x)-m_*^2)-N U_T(x)+J(x)|
                &\lesssim_* N^{-1/3}+N^{-2/9}(-d)_+^{1/3},\\
   |N\tau-4\pi d_+|+|N/\sqrt{G_0\chi}-4\pi d_+|
                &\lesssim_* N^{-1/3}.
 \end{aligned}}                                                      \tag{3}
$$
这里 $\chi=\infty$ 时取倒数为零。没有预设发散集或有序集是区间。(1) 仍没有排除任一固定 $N$ 的阈值间隙和重入。

## 证明

在[同一个远端方程](bulk.md#同一个远端方程)中改用
$$
 H=N^{5/6},\quad a_0=\lceil 2H\rceil e_1,\quad
 \mu=-\beta\mathcal Lg(a_0)/g(a_0),\qquad
 \epsilon=C\log^C(2N)N^{-5/3}.
$$
[中间半径 (5)](radius.md#两窗结果)给出该文 (4)，因为对点 $x\ne0$ 取 $n=\min(N,|x|_\infty^{6/5})$，对外区光滑源则取 $n=N$。在 $z=0$ 的对角读数处，各源单独反射不改变其值。光滑源与原二点的一致可比性见[适用范围](star.md#适用范围)。从而 $-\epsilon\le\mu\lesssim_* N^{-1}$，在有序点 $|\mu|\le\epsilon$。

零磁化时取 $t=(\mu+2\epsilon)/\beta$、$s_\pm=(\mu\pm\epsilon)/\beta$。由[局部修正 (1)](site.md#结论)和[无零频原子的计算](bulk.md#无零频原子)，以 $R=N^{1/3}$ 分区，得
$$
 \|\beta g-N U_t+J\|_\infty
  \lesssim_* R^2/N+R^{-1}+\epsilon/\sqrt t+N^{-14}/t+\sqrt t
  \lesssim_*N^{-1/3}.
$$
这里 $\epsilon/\sqrt t\le\sqrt{\beta\epsilon}$。取原点得 $|N\sqrt t-4\pi d|\lesssim_* N^{-1/3}$，故可把 $U_t$ 换成 $U_T$。在半径 $3H$ 的比较环带上，对每个非负的 $s_\pm$，光滑平均 $\gamma$ 满足
$$
       \gamma=\big(1+O_*(N^{-1/3})\big)\,U_{s_\pm}/b,\qquad b=\beta/N.
$$
的确 $U_t$ 本身为 $1/H$ 阶；平均 $U_t$ 的相对误差 $O_*(tH^2)$、内盒体积和相对 $N^2$ 的比值 $O(H^2/N^2)$ 都至多为 $O_*(N^{-1/3})$。上式之前的空间绝对误差及 $U_t$ 换核产生的相对误差均为 $O_*(HN^{-4/3})$。修正项 $J$ 产生的相对误差为 $O_*(1/N)$。故仍可用[外区比较](width.md#远区及体积和)读 $\chi$ 及 $\tau$，误差为 $O_*(N^{-1/3})$。不可和时 $s_->0$ 将由外区上界导出可和，故 $s_-\le0$，相反一侧只需 $s_+$ 的比较。和[共同窗口](bulk.md#无零频原子)一样，将零磁化结论用于所有相界，得 (1)、(2)，有序点也有 $d_+\lesssim_* N^{-1/3}$。

有序时令
$$
          y=N^{-1/3}+(z N^{-2/3})^{1/3},\qquad t=(y/N)^2 .
$$
在[留下零频原子](bulk.md#留下零频原子)的估计中，$\epsilon/\sqrt t\lesssim_*N^{-2/3}/y$，
$\epsilon m_*^2/t\lesssim_* z N^{-2/3}/y^2$，两者都至多 $O_*(y)$。其余项由同一分区及红外界也是 $O_*(y)$。于是 $|z+d|\lesssim_*y$，吸收 $z^{1/3}$ 后得到 (3)。
