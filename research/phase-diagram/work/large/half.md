# 任意小于二分之一的共同窗口指数

研究推导，待复核。三维最近邻零场 $O(N)$ 模型，单位自旋，采用[入口](../../ENTRY.md)的阈值。$\mathcal L$ 为每条格边计一次的正格点 Laplace 算子，$U_t=(\mathcal L+t)^{-1}$，$G_0=U_0(0)$，$\sigma>0$ 及 $J$ 由[收敛动量积分](shift.md#结论)定义。写 $b_N=NG_0-\sigma$，$d=b_N-\beta$，$z=\beta m_*^2$，$T=(4\pi d_+/N)^2$。则对任意固定 $\epsilon>0$，充分大的 $N$ 有
$$
 \boxed{\quad
     |\beta_*-b_N|+\sup_{\lambda\in\partial\{m_*>0\}}
                |\lambda-b_N|\le C_\epsilon N^{-1/2+\epsilon}.
 \quad}                                                             \tag{1}
$$
特别 $0\le\beta_c-\beta_*\le C_\epsilon N^{-1/2+\epsilon}$。假如在 $\beta\ge\beta_*$ 中仍出现零场二点可和的点，记 $\chi$ 为全格点积和，$\tau$ 为轴上指数率，则
$$
          \chi\ge c_\epsilon N^{3-\epsilon},\qquad
          \tau\le C_\epsilon N^{-3/2+\epsilon}.                       \tag{2}
$$
此外，在任意固定的 $|\beta-NG_0|\le C_0$ 内，对周期极限的二点 $g$，
$$
 \boxed{\begin{aligned}
     |z-(-d)_+|+\sup_x|\beta(g(x)-m_*^2)-N U_T(x)+J(x)|
         &\le C_{\epsilon,C_0}
           \left(N^{-1/2+\epsilon}+N^{-1/3+\epsilon}(-d)_+^{1/3}\right),\\
     |N\tau-4\pi d_+|+|N/\sqrt{G_0\chi}-4\pi d_+|
         &\le C_{\epsilon,C_0} N^{-1/2+\epsilon}.
 \end{aligned}}                                                      \tag{3}
$$
取 $1/\infty=0$。例如对任意固定 $\alpha>0$ 及 $N^{-1/2+\alpha}\le t\le C$，在 $\beta=b_N+t$ 有 $\beta m_*^2\sim t$，在 $\beta=b_N-t$ 有 $\chi\sim N^2/[G_0(4\pi t)^2],\ \tau\sim4\pi t/N$。

## 证明

固定 $7/8\le\lambda<1$，取 $H=N^\lambda,\ P=H^2/N,\ w=P^{-1/2}$。令
$$
      a_0=\lceil 2H\rceil e_1,\quad \mu=-\beta\mathcal Lg(a_0)/g(a_0),
      \qquad e=C\log^C(2N)H^{-2}.
$$
由[半径归纳](propagate.md)的 $\mathcal A(\lambda)$，对点源 $x\ne0$ 取 $n=\min(N,|x|_\infty^{1/\lambda})$，在点 $a_0$ 及远区的光滑源取 $n=N$，得到
$$
 \begin{aligned}
  |(\beta\mathcal L+\mu)g(x)|
       &\le (C\log^C(2N)\langle x\rangle^{-2}+e)g(x)+C N^{-14}
                                                         &&(x\ne0),\\
  |(\beta\mathcal L+\mu)\gamma(x)|
       &\le e\gamma(x)                          &&(|x|_\infty\ge2H).
 \end{aligned}
$$
其中 $\gamma=p_l*g,\ l=\lfloor H/100\rfloor$。理由与[共同方程](bulk.md#同一个远端方程)相同。$g(x)<N^{-14}$ 处使用 $|\beta\mathcal Lg(x)|\le C g(x)$。仍有 $-e\le\mu\lesssim_* N^{-1}$，在有序点 $|\mu|\le e$。

按[八分之三窗口](eighth.md#逆格点-laplace-算子)的逆算子计算，内半径仍取 $\sqrt N$，用[局部修正的空间衰减](local.md)。在零磁化点令 $t=(\mu+2e)/\beta,\ s_\pm=(\mu\pm e)/\beta$，得
$$
  \|\beta g-N U_t+J\|_\infty+|N\sqrt t-4\pi d|
                  \lesssim_* N^{-1/2}+\sqrt{N e}\lesssim_* w.
$$
正部可取代 $d$，$U_T$ 可以取代 $U_t$。与非负的 $s=s_\pm$ 比较时也有 $N|\sqrt s-\sqrt t|\lesssim_* w$。

对空间和与指数率采用[两侧同时作平均](eighth.md#两侧都作相同平均)。写 $B_s=p_l*U_s,\ b=\beta/N$，则外区比较环带上的相对误差及内盒差相对于 $N^2$ 的误差为
$$
 \begin{aligned}
    |\gamma-B_s/b|/(B_s/b)&\lesssim_*(H w+1)/N\lesssim_* w,\\
    N^{-2}\sum_{Q_{3H}}|\gamma-B_s/b|
                         &\lesssim_*(H^3 w+H^2)/N^3\lesssim_* w .
 \end{aligned}
$$
$\gamma$ 在外区与 $g$ 一致可比，$B_s$ 在外区严格正，$s>0$ 时总和仍为 $1/s$。故外区比较及原点温差公式给 (3) 第二行的 $O_*(w)$ 版本，包括 $s_-\le0$、$s_+=0$ 和不可和的情形。由[已知相界信息](../../input/README.md#哪些温度必须分清)及[旧窗口](eighth.md)，$\beta_*$ 及所有有序集边界点都是上述温区的零磁化不可和点，因此均有 $|d|\lesssim_*w$。有序集开且包含充分大的全部逆温度，故在 $\beta\ge\beta_*$ 后任一可和点都满足 $|d|\lesssim_* w$，有序点满足 $d_+\lesssim_* w$。

在有序点，取 $y=w+(z w^2)^{1/3}$、$t=(y/N)^2$。按[零频原子](bulk.md#留下零频原子)的计算，在半径 $\sqrt N$ 内用同一局部修正，外面用 $e/\sqrt t\lesssim_* w^2/y$ 及 $e m_*^2/t\lesssim_* z w^2/y^2$，得到
$$
   |z+d|+\sup_x|\beta(g(x)-m_*^2)-N U_0(x)+J(x)|\lesssim_* y.
$$
吸收 $z^{1/3}$ 后得到第一行的 $O_*(w+w^{2/3}(-d)_+^{1/3})$ 版本。第二行直接由 $d_+\lesssim_* w$ 得到。选 $1-\lambda<\epsilon/4$，以余量吸收固定对数幂，包括对 (2) 所需的平方，证明全部结论。

这里 $\lambda$ 在取 $N\to\infty$ 以前固定。半径迭代的步数和常数未在 $\lambda\uparrow1$ 下一致控制。上述估计没有排除任何固定有限 $N$ 在窗口内出现多个阈值。
