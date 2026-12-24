# 候选阈值的四分之一次幂窗口

研究推导，待复核。记 $G_0=\mathcal L^{-1}(0)$，$b_N=NG_0-\sigma$，其中 $\sigma$ 及以下 $J$ 是[临界平移](shift.md#结论)的收敛积分。写 $\lesssim_*$ 表示允许乘 $C\log^C(2N)$。令 $\mathcal O_N=\{\beta:m_*(\beta)>0\}$，$\tau$ 为零场偶周期极限点积二点 $g$ 的沿轴指数率，$\chi=\sum_x g(x)$。以下取 $N$ 充分大。

## 结论

有
$$
 \boxed{\quad
    |\beta_*-b_N|+\sup_{\lambda\in\partial\mathcal O_N}|\lambda-b_N|
                                    \lesssim_* N^{-1/4}.
 \quad}                                                              \tag{1}
$$
因此 $\beta_c-\beta_*\lesssim_* N^{-1/4}$。对 $\beta\ge\beta_*$ 的任何零磁化点，
$$
           \boxed{\qquad \chi\gtrsim_*N^{5/2},\qquad
                                       \tau\lesssim_* N^{-5/4}.\qquad} \tag{2}
$$
允许 $\chi=\infty$。这些结论只限制固定 $N$ 下的候选集合，未证其中只有一点。

在 $|\beta-NG_0|\le C_0,\ m_*=0$ 的整个区域，令 $d=b_N-\beta$，$d_+=\max(d,0)$。则
$$
 \boxed{\begin{gathered}
         (-d)_+ + |N\tau-4\pi d_+|+
           \left|\frac N{\sqrt{G_0\chi}}-4\pi d_+\right|
                                    \lesssim_* N^{-1/4},\\
   \sup_x|\beta g(x)-N U_{(4\pi d_+/N)^2}(x)+J(x)|
                                    \lesssim_* N^{-1/4}.
 \end{gathered}}                                                       \tag{3}
$$
尤其若 $\beta=b_N-t_N$，$0<t_N\le C_1$，$t_N\ge N^{-1/4+\alpha}$ 且 $\alpha>0$ 固定，则 $N\tau\sim4\pi t_N$，$\chi\sim N^2/[G_0(4\pi t_N)^2]$，不需另假设无磁化。

## 远端的质量误差

记 $L=\log(2N),\ b=\beta/N,\ H_*=N^{3/4}$，$Z=\|\beta g-N U+J\|_\infty\lesssim1$。按[先前窗口](width.md#从点源到相对误差)取 $a_0=\lceil 2H_*\rceil e_1$，
$$
     \mu=-\beta\mathcal L g(a_0)/g(a_0),\qquad
     \varepsilon=C L^C(N^{-3/2}+Z N^{-5/4}).
$$
由[两圈测试 (1)](inner.md#两圈测试的内部)，取任意 $g(a)\ge N^{-14}$ 的另一端，$H=\min(|a|_\infty,H_*)$，得到
$$
 \begin{aligned}
   |(\beta\mathcal L+\mu)g(a)|
   &\le(C L^C/\langle a\rangle^2+\varepsilon)g(a)+C N^{-14}
                                     &&(a\ne0),\\
   |(\beta\mathcal L+\mu)\gamma(a)|&\le\varepsilon\gamma(a)
                                     &&(|a|_\infty\ge2H_*).
 \end{aligned}                                                       \tag{4}
$$
第一行对更小二点用 $|\beta\mathcal Lg|\le C g$。$|\mu|\lesssim_*1/N$ 由[前一轮 (4)](width.md#从点源到相对误差)得到。第二行中 $\gamma$ 取[三标签平均](average.md#结论)的卷积 $p_l*g$，$l=\lfloor H_*/100\rfloor$。这里改用总质量一但不必非负的光滑偶权 $p_l=\mathbf1_0-\mathcal L(\chi_l U)$，因为它满足
$$
                  p_l*U=U-\chi_l U,
$$
在截断以外恰好给原核。此改动适用于[远端光滑源法](smooth.md#远端带光滑权时的三个窗口)。由该文的旧相对方程，$\gamma_{\rm old}/g=1+o(1)$ 及 $|\mathcal L\gamma_{\rm old}|\lesssim_*N^{-2}\gamma_{\rm old}$，在 $|a|_\infty>2N^{7/8}$ 时用半径 $N^{7/8}$ 的内点差分即知 $g$ 在半径 $H_*/8$ 的邻域相对变化为 $o(1)$。

在 $2H_*\le |a|_\infty\le 2N^{7/8}$ 时，局部有 $g(x)=U(x)/b+O(1/N)$，故在该邻域与 $g(a)$ 一致可比；相对变化不必为小量。此时由 $p_l*U=U$ 及 $\sum|p_l|\le C$ 仍有 $\gamma(a)/g(a)=1+o(1)$。在 $|a|_\infty>2N^{7/8}$ 时，取前段的差分估计及 $\sum|p_l|\le C$ 即得。两处均有 $\gamma(a)>0$，且区间内所有需要的平移也有一致可比性。光滑源证明的其余步骤只用权的绝对值上界、差分和此正分母，故可直接使用。由外区的 Dirichlet 盒测试知 $\mu\ge-\varepsilon$。

## 在质量尺度吸收 $Z$

置
$$
         t=(\mu+2\varepsilon)/\beta,\qquad y=N\sqrt t .
$$
有 $N\varepsilon\le C y^2$，且 $y\lesssim_*1$。由[局部自能 (2)](outer.md#单次对角的局部化)，在
$e=\beta(\mathcal L+t)g-N\mathbf1_0-F$
中有 $\|e\|_\infty\lesssim_*N^{-4/5}$。用[内外两部分的估计](width.md#收回零频)取内半径 $N^{1/4}$，得
$$
 \begin{aligned}
 \|\beta g-N U_t+J\|_\infty
  &\lesssim_* N^{1/2-4/5}+N^{-1/4}
           +\frac{\varepsilon}{\sqrt t}+\frac{N^{-14}}t+\sqrt t\\
  &\lesssim_* N^{-1/4}+ N\varepsilon/y .                             \tag{5}
 \end{aligned}
$$
因 $N\varepsilon/y\le C y$，而 $N\|U-U_t\|_\infty\lesssim y$，先得
$$
               Z\lesssim_* N^{-1/4}+y,\qquad
               N\varepsilon\lesssim_* N^{-1/2}+yN^{-1/4}.
$$
若 $y\le N^{-1/4}$，(5) 已达 $O_*(N^{-1/4})$。否则用第二式除以 $y$，也达到这个界。故在原点用 $G_0-U_t(0)=\sqrt t/(4\pi)+O(t)$ 得
$$
             |y-4\pi d|\lesssim_*N^{-1/4}.
$$
这同时给出 (3) 第二行。对于 $s_\pm=(\mu\pm\varepsilon)/\beta$，
$$
        \left|N\sqrt{(s_\pm)_+}-y\right|
                  \le C N\varepsilon/y\lesssim_* N^{-1/4},
$$
用到两个平方根的和至少为 $y/N$。

## 体积和与边界

在 $3H_*-2\le|x|_\infty\le3H_*+2$ 上，$\gamma=U/b+O(1/N)$，而非负质量的 $U_{s_\pm}=U+O_*(1/N)$。故比较的相对误差为 $O_*(N^{-1/4})$。按[外区最大值比较](width.md#远区及体积和)，得
$$
      (1-\eta)U_{s_+}(x)/b\le\gamma(x),\qquad
      \gamma(x)\le(1+\eta)U_{s_-}(x)/b\quad(s_->0),
                   \qquad |x|_\infty\ge3H_* ,
$$
$\eta=C L^C N^{-1/4}$。内区绝对和至多 $C H_*^2=O(N^{3/2})$，因为 $p_l$ 绝对和有界。$\gamma/g$ 在远处一致可比，故轴上指数率相同；可和时卷积不改变总和，若不可和则两者的外部总和都无穷。与前引证明一样得到 (3) 第一行。

$\beta_*$ 和有序集的每个边界都满足 (3) 的前提，且 $\chi=\infty$，所以有 (1)。再用有序集开和高逆温必有序，(1) 及 (3) 给出 (2) 及所述可和侧渐近式。
