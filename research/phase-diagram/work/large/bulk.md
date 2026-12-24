# 共同窗口及两侧的空间二点

研究推导，待复核。三维最近邻单位球面，$g$ 为零场偶周期极限的点积二点，$G_0=U(0)$，$\mathcal O_N=\{\beta:m_*(\beta)>0\}$。用[临界平移](shift.md)的格林核 $U_t$、动量积分给出的 $\sigma>0$ 及空间修正 $J$，并置
$$
        b_N=NG_0-\sigma,\qquad d=b_N-\beta,\quad z=\beta m_*^2,\quad
        \chi=\sum_xg(x),\quad
        \tau=\lim_{j\to\infty}-j^{-1}\log g(je_1).
$$
$\lesssim_*$ 允许乘 $C\log^C(2N)$，$\chi=\infty$ 时取其倒数为零。$N$ 充分大。

## 结论

不要求发散集为区间，有
$$
 \boxed{\quad
    |\beta_*-b_N|+
           \sup_{\alpha\in\partial\mathcal O_N}|\alpha-b_N|
                                        \lesssim_* N^{-3/10}.
 \quad}                                                               \tag{1}
$$
对 $\beta\ge\beta_*$ 上任意可能的可和点有
$$
                    \chi\gtrsim_*N^{13/5},\qquad
                    \tau\lesssim_*N^{-13/10}.                       \tag{2}
$$
特别地，首个发散点和任一可能重入的相界之间相差至多 $O_*(N^{-3/10})$。

在任意固定 $|\beta-NG_0|\le C_0$ 中，令
$$
        T=(4\pi d_+/N)^2,\qquad
        \eta=N^{-3/10}+N^{-1/5}(-d)_+^{1/3}.
$$
则
$$
 \boxed{\begin{aligned}
    |z-(-d)_+|+
    \sup_x|\beta(g(x)-m_*^2)-N U_T(x)+J(x)|
                                      &\lesssim_* \eta,\\
       |N\tau-4\pi d_+|+
       |N/\sqrt{G_0\chi}-4\pi d_+|
                                      &\lesssim_* N^{-3/10}.
 \end{aligned}}                                                       \tag{3}
$$
因此对固定 $\alpha>0$ 及 $N^{-3/10+\alpha}\le t\le C$，在 $b_N+t$ 有 $\beta m_*^2\sim t$，在 $b_N-t$ 有 $\chi\sim N^2/[G_0(4\pi t)^2]$ 和 $\tau\sim4\pi t/N$。这里比较的是随 $N$ 变化的点。对每个固定 $N$，包括每个充分大的有限 $N$，(1) 尚未排除窗口内多个边界。

## 同一个远端方程

置 $H=N^{4/5}$，$a_0=\lceil 2H\rceil e_1$，取
$$
 \mu=-\beta\mathcal Lg(a_0)/g(a_0),\qquad
       \epsilon=C\log^C(2N)N^{-8/5}
$$
且固定充分大的常数和对数次数。由[局部输入](site.md)有 $|\mu|\lesssim_*1/N$，$g(a_0)\asymp H^{-1}$。用[移动内测试 (2)](move.md#结论)比较 $a_0$ 与任一 $g(a)\ge N^{-14}$ 的非零点，或与外区的光滑源。原点行的恒等式给出
$$
 \begin{aligned}
  |(\beta\mathcal L+\mu)g(x)|
       &\le (C\log^C(2N)\langle x\rangle^{-2}+\epsilon)g(x)
                                     +C N^{-14} &&(x\ne0),\\
  |(\beta\mathcal L+\mu)\gamma(x)|
       &\le \epsilon\gamma(x) &&(|x|_\infty\ge2H).
 \end{aligned}                                                       \tag{4}
$$
$\gamma=p_l*g$ 使用[光滑平均](quarter.md#远端的质量误差)的 $l=\lfloor H/100\rfloor$，由[整段输入](site.md#有序点)在上述外区严格正且与 $g$ 一致可比。小于 $N^{-14}$ 的点用 $|\beta\mathcal Lg|\le Cg$。外区 Dirichlet 大盒的第一特征函数给 $\mu\ge-\epsilon$。若 $m_*>0$，由红外谱密度可积及零频原子，$\gamma(x)\to m_*^2$，故此时还有 $|\mu|\le\epsilon$。

## 无零频原子

先假设 $m_*=0$，置
$$
      t=(\mu+2\epsilon)/\beta,\qquad s_\pm=(\mu\pm\epsilon)/\beta .
$$
有 $0<\epsilon/\beta\le t\lesssim_*N^{-2}$。令
$e=\beta(\mathcal L+t)g-N\mathbf1_0-F$，其中 $F$ 为[格点核 (3)](shift.md#两个格点核)。由[未归一的局部修正 (1)](site.md#结论)，$\|e\|_\infty\lesssim_* N^{-1}$。以 $U_t$ 卷积，按[前一轮的分区](width.md#收回零频)取内半径 $R=N^{1/3}$，有
$$
 \|U_t*e\|_\infty\lesssim_*
       R^2/N+R^{-1}+\epsilon/\sqrt t+N^{-14}/t
                                        \lesssim_* N^{-3/10}.        \tag{5}
$$
这里 $R<|x|\le H$ 直接用 $g(x)\lesssim1/\langle x\rangle$，更远的 $\langle x\rangle^{-2}$ 项并入 $\epsilon$。其余用 $\|U_t*g\|_\infty\lesssim1/\sqrt t$。由 $\|U_t*F+J\|_\infty\lesssim\sqrt t\log(2/t)$ 得
$$
   \|\beta g-N U_t+J\|_\infty\lesssim_*N^{-3/10},
       \qquad |N\sqrt t-4\pi d|\lesssim_*N^{-3/10} .                \tag{6}
$$
第二式取原点，使用 $U(0)-U_t(0)=\sqrt t/(4\pi)+O(t)$。故 $(-d)_+\lesssim_*N^{-3/10}$，且 $U_t$ 可换为 $U_T$。两个 $N\sqrt{(s_\pm)_+}$ 相差于 $N\sqrt t$ 至多 $C\sqrt{N\epsilon}$。

对体积和要另作边界比较，因为仅用 $g-G=O_*(1/N)$ 在 $3H$ 上的相对误差太大。在 $3H-2\le|x|_\infty\le3H+2$ 以 (6) 求平均。由[修正核衰减](outer.md#远点和修正核)，$p_l*J=O_*(1/H)$。$p_l=\mathbf1_0-\mathcal L(\xi_l U)$，$\xi_l$ 为半径 $l$ 的光滑截断。于此环带
$$
       p_l*U_t=U_t+t(\xi_l U)*U_t
                              =U_t(1+O_*(t l^2)).
$$
这是因为 $\sum|\xi_l U|\le C l^2$，$U_t$ 在稍厚环带上一致可比于 $1/H$。对于非负的 $s_\pm$，$U_t-U_{s_\pm}$ 的上确界范数至多 $C\sqrt{\epsilon/\beta}$。故
$$
               \gamma=(1+O_*(N^{-2/5})) U_{s_\pm}/b
$$
在该环带成立，$b=\beta/N$。内盒绝对和 $O(H^2)$，占最小主量的比例也是 $O_*(N^{-2/5})$。按[远区及体积和](width.md#远区及体积和)用 $U_{s_+}$ 给下界，在 $s_->0$ 时用 $U_{s_-}$ 给上界。$\gamma$ 和 $g$ 在远区一致可比，指数率相同，总和在可和时不变，不可和时外区的和均发散。所得 $N\tau$ 和 $N/\sqrt{G_0\chi}$ 均与 $4\pi d_+$ 相差至多 $O_*(N^{-3/10})$。

由[已有边界信息](../../input/README.md#哪些温度必须分清)和[临界平移](shift.md#结论)，$\beta_*$ 及有序集的每个边界都是这一段中的零磁化不可和点。对它们应用上述结论得到 (1)。有序集开且包含全部足够高的逆温度，故在 $\beta\ge\beta_*$ 的零磁化点都有 $|d|\lesssim_*N^{-3/10}$，得到 (2)。同理，在有序点总有 $d_+\lesssim_*N^{-3/10}$，故 (3) 第二行也对有序点成立。

## 留下零频原子

设 $m_*>0$。这时 (4) 第一行中可去掉 $\mu$ 并把 $\epsilon$ 放大一倍。置
$$
      y=N^{-3/10}+(z N^{-3/5})^{1/3},\qquad t=(y/N)^2 .
$$
由[局部输入 (2)](site.md#结论)知 $z\lesssim_*1$。令 $e_0=\beta\mathcal Lg-N\mathbf1_0-F$。内区估计和上面一样，外区保留原子产生的项，得到
$$
  \|U_t*e_0\|_\infty
       \lesssim_* N^{-1/3}+\epsilon/\sqrt t+
                          \epsilon m_*^2/t+ N^{-14}/t
       \lesssim_* y .
$$
这里 $\epsilon/\sqrt t\lesssim_* N^{-3/5}/y$，而 $\epsilon m_*^2/t\lesssim_* z N^{-3/5}/y^2$，正好都至多为 $O_*(y)$。使用
$$
 \beta(g-m_*^2)=N U_t+U_t*F+U_t*e_0+\beta t U_t*(g-m_*^2)
$$
及红外界，最后一项、$N\|U_t-U\|_\infty$ 和 $\|U_t*F+J\|_\infty$ 也都至多 $O_*(y)$。取原点有
$$
              |z+d|\lesssim_*N^{-3/10}+N^{-1/5}z^{1/3}.
$$
吸收右端的 $z^{1/3}$ 得 $z\lesssim_* (-d)_++N^{-3/10}$，所以 $y\lesssim_*\eta$。用有序点的 $d_+$ 界换回 $U_T$，得到 (3) 第一行。
