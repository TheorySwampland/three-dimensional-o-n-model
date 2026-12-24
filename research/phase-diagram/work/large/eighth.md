# 候选相界的八分之三次幂窗口

研究推导，待复核。沿用[三分之一次幂窗口](third.md)的记号与模型，$G_0=U(0)$，$b_N=NG_0-\sigma$，$\sigma>0$ 由[修正核的积分](shift.md#结论)给出。写 $d=b_N-\beta$，$z=\beta m_*^2$，$T=(4\pi d_+/N)^2$。对充分大的 $N$，
$$
 \boxed{\quad
         |\beta_*-b_N|+\sup_{\lambda\in\partial\{m_*>0\}}
                        |\lambda-b_N|\lesssim_* N^{-3/8}.
 \quad}                                                             \tag{1}
$$
若 $\beta\ge\beta_*$ 后仍有可和点，则
$$
                    \chi\gtrsim_*N^{11/4},\qquad
                    \tau\lesssim_*N^{-11/8}.                       \tag{2}
$$
对每个固定 $|\beta-NG_0|\le C_0$，有
$$
 \boxed{\begin{aligned}
   |z-(-d)_+|+\sup_x|\beta(g(x)-m_*^2)-N U_T(x)+J(x)|
                &\lesssim_* N^{-3/8}+N^{-1/4}(-d)_+^{1/3},\\
   |N\tau-4\pi d_+|+|N/\sqrt{G_0\chi}-4\pi d_+|
                &\lesssim_* N^{-3/8}.
 \end{aligned}}                                                      \tag{3}
$$
这里及下文的 $\lesssim_*$ 允许固定的 $\log(2N)$ 幂，常数允许依赖 $C_0$。空间二点及磁化率取周期极限，$\tau$ 为轴向指数衰减率。结论不假定有序集或发散集为区间。仍未排除固定分量数在这个窗口内发生重入。

## 逆格点 Laplace 算子

取
$$
 H=N^{7/8},\quad a_0=\lceil 2H\rceil e_1,\quad
 \mu=-\beta\mathcal L g(a_0)/g(a_0),\qquad
 \epsilon=C\log^C(2N)N^{-7/4} .
$$
由[扩大半径的远端比较 (1)](extend.md#在八分之七次幂半径比较两个远端)，[共同远端方程 (4)](bulk.md#同一个远端方程)对上述 $H,\mu,\epsilon$ 成立。对非零点取 $n=\min(N,|x|_\infty^{8/7})$，光滑平均取 $n=N$。仍有 $-\epsilon\le\mu\lesssim_*1/N$，有序点 $|\mu|\le\epsilon$。

先设 $m_*=0$，取 $t=(\mu+2\epsilon)/\beta,\ s_\pm=(\mu\pm\epsilon)/\beta$。在 $R=\sqrt N$ 的盒内用[局部修正 (1)](local.md)，
$$
     |\beta(\mathcal L+t)g(x)-N\mathbf1_{x=0}-F(x)|
                                  \lesssim_*1/(N\langle x\rangle).
$$
外面仍用共同远端方程。故按[原来的分区](width.md#收回零频)，有
$$
 \begin{aligned}
 \|\beta g-N U_t+J\|_\infty
 &\lesssim_* R/N+R^{-1}+\epsilon/\sqrt t+N^{-14}/t+\sqrt t
                                       \lesssim_* N^{-3/8},\\
                   |N\sqrt t-4\pi d|&\lesssim_* N^{-3/8}.
 \end{aligned}
$$
第二式由第一式取原点，因 $U(0)-U_t(0)=\sqrt t/(4\pi)+O(t)$。因此可以将 $U_t$ 换成 $U_T$。且对非负的 $s_\pm$，$N\sqrt{s_\pm}$ 与 $N\sqrt t$ 相差至多 $O_*(\sqrt{N\epsilon})$。

## 两侧都作相同平均

在外区最大值比较中取 $\gamma=p_l*g$，$l=\lfloor H/100\rfloor$，但现在同时把比较函数改成
$$
               B_s=p_l*U_s=U_s+s(\xi_l U)*U_s
                                \quad(|x|_\infty\ge2H).
$$
这里 $p_l=\mathbf1_0-\mathcal L(\xi_l U)$，截断取非负。因而 $B_s$ 在外区为正，满足 $(\mathcal L+s)B_s=0$，沿轴与 $U_s$ 有相同指数率。最后一项只需在每个固定 $N$ 比较有限次平移，格林核一步相对值夹在 $(6+s)^{\pm1}$ 之间。$s=0$ 时直接用 $U$。由[光滑源的可比性](offset.md#可用的半径)，$\gamma$ 也和 $g$ 在外区可比。

对 $s=s_\pm\ge0$，写 $b=\beta/N$。上述空间估计给全格上
$$
           |\gamma-B_s/b|
                \lesssim_* N^{-1}\left(N^{-3/8}+|p_l*J|\right).
$$
在半径 $3H$ 的比较环带，$B_s\ge U_s\gtrsim 1/H$，而 $p_l*J=O_*(1/H)$，故这里相对误差 $O_*(N^{-1/2})$。在内盒不丢掉比较项，将两侧相减再作绝对和，得到
$$
                 \sum_{Q_{3H}}|\gamma-B_s/b|
                      \lesssim_* N^{-1}(H^3 N^{-3/8}+H^2).
$$
这里 $J$ 的一次倒数见[修正核衰减](outer.md#远点和修正核)。两侧作相同平均避免了 $O_*(tH^2)$ 的相对误差，内盒差的绝对和相对 $N^2$ 也只有 $O_*(N^{-3/4})$。

沿用[外区比较](width.md#远区及体积和)，从半径 $3H$ 处向外得
$$
     (1-O_*(N^{-1/2}))B_{s_+}/b\le\gamma,\qquad
       \gamma\le(1+O_*(N^{-1/2}))B_{s_-}/b\quad(s_->0).
$$
当 $s_+=0$ 时比较可先在大有限盒作，远边上加趋零的常数误差。两边的卷积都保持总和，$s>0$ 时 $\sum B_s=1/s$。结合内盒估计，得到 (3) 第二行。具体地，$N\tau$ 和 $N/\sqrt{G_0\chi}$ 皆在 $N\sqrt{(s_-)_+}$ 与 $N\sqrt{s_+}$ 之间，允许加 $O_*(N^{-1/2})$，因为 $b=G_0+O(N^{-1})$，且 $U_s$ 的轴向率为 $\operatorname{arcosh}(1+s/2)$。$s_-\le0$ 时只用零作下界即可。

## 相界及有序部分

$\beta_*$ 和所有相界都在本页温区内且零磁化、不可和，见[前一窗口](third.md)及[已有边界信息](../../input/README.md#哪些温度必须分清)。这证明 (1)。结合有序集开且含充分大的全部逆温度，任一 $\beta\ge\beta_*$ 的可和点都有 $|d|\lesssim_*N^{-3/8}$，得到 (2)。有序点则有 $d_+\lesssim_*N^{-3/8}$，也给出 (3) 第二行。

有序时令
$$
            y=N^{-3/8}+(z N^{-3/4})^{1/3},\qquad t=(y/N)^2.
$$
用[保留零频原子](bulk.md#留下零频原子)的计算，内区仍取 $R=\sqrt N$。$\epsilon/\sqrt t\lesssim_*N^{-3/4}/y$，$\epsilon m_*^2/t\lesssim_* z N^{-3/4}/y^2$，均为 $O_*(y)$。故 $|z+d|\lesssim_*y$，吸收 $z^{1/3}$ 即有 $z\lesssim_* (-d)_++N^{-3/8}$，再代回得 (3) 第一行。
