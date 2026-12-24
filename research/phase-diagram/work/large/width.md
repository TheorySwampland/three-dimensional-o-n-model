# 候选边界的 $3/20$ 次幂窗口

研究推导，待复核。沿用[临界平移](shift.md)的三维单位球面模型、$\sigma>0$、$b_N=N G_0-\sigma$、修正核 $J$。下文 $\lesssim_*$ 允许乘 $C\log^C(2N)$。本页用[双窗口](weak.md)及[远端先反射](reflect.md)改进[可和侧估计](scale.md)。所有结论中 $N$ 充分大。

## 结论

令 $\mathcal O_N=\{\beta:m_*(\beta)>0\}$。则
$$
 \boxed{\quad
    |\beta_*-b_N|+\sup_{\lambda\in\partial\mathcal O_N}|\lambda-b_N|
                                      \lesssim_* N^{-3/20}.
 \quad}                                                              \tag{1}
$$
特别包括 $\beta_c$。对任何 $\beta\ge\beta_*$ 且 $m_*=0$，有
$$
      \chi=\sum_xg(x)\ \gtrsim_*\ N^{23/10},\qquad
      \tau=\lim_{n\to\infty}\frac{-\log g(ne_1)}n
                                   \ \lesssim_*\ N^{-23/20} .         \tag{2}
$$
允许 $\chi=\infty$。因此若 $\beta_*$ 之后存在可和岛，其磁化率也有上述下界。

更一般地，设 $|\beta-NG_0|\le C_0,\ m_*=0$，写 $d=b_N-\beta$，$d_+=\max(0,d)$。则
$$
 \boxed{\begin{aligned}
        (-d)_+ &\lesssim_* N^{-3/20},\\
 \sup_x\left|\beta g(x)-N U_{(4\pi d_+/N)^2}(x)+J(x)\right|
               &\lesssim_* N^{-3/20},\\
 \left|N\tau-4\pi d_+\right|
       +\left|N/\sqrt{G_0\chi}-4\pi d_+\right|
               &\lesssim_* N^{-3/20}.
 \end{aligned}}                                                       \tag{3}
$$
$U_t=(\mathcal L+t)^{-1}$。固定 $N$ 的重合和无重入仍待证，尤其在 $d$ 比误差小时 (3) 不给 $\tau$ 的符号。

## 从点源到相对误差

在 (3) 的假设下，[双窗口](weak.md)和[远端作差 (1)](reflect.md#远端先反射再作差)原先附加的 $\beta\in\mathcal D_N$ 可以去掉。这两页对原图只用到下列输入。

* 正紧区间中的 $b=\beta/N$，$\|g-G\|_\infty\le C/N$、$g(x)\lesssim1/\langle x\rangle$、$\delta$ 有界和 $|2-\delta-D_0^*|\lesssim_*1/N$，由[短程常数](smooth.md#短程的常数)与零磁化的红外界。也只需在 $|x|\le C N^{13/20}$ 上用一次倒数界，由前一项直接得到。
* 对 $g(a)\ge N^{-15}$ 的远端，$v=g+N^{-16}$ 在半径 $H/2$ 邻域满足 $|\mathcal L v|\le C v/H^2$。用[前一轮平滑方程 (1)](smooth.md#结论)时还多一项 $|\mu|/\beta\lesssim_*1/N^2$，仍有该界。
* 全阶累积量、反射平移及局部方程都适用于原来的零场周期极限。

令 $H_*=N^{13/20}$，$a_0=\lceil 2H_*\rceil e_1$，置
$$
       \mu=-\frac{\beta\mathcal L g(a_0)}{g(a_0)},\qquad
       \varepsilon_N=C L^C N^{-13/10},\qquad L=\log(2N).
$$
下文固定充分大的常数及对数次数。由 $\|g-G\|_\infty\le C/N$ 知 $g(a_0)\asymp 1/H_*$，由前一轮方程有 $|\mu|\lesssim_*1/N$。比较 $a$ 和 $a_0$，得
$$
    |(\beta\mathcal L+\mu)g(a)|\le
       (C L^C/\langle a\rangle^2+\varepsilon_N)g(a)+C N^{-14}
                            \qquad(a\ne0).                            \tag{4}
$$
对过小的二点用 $|\beta\mathcal Lg(a)|\le Cg(a)$。

为去掉绝对尾项，取[光滑非负对称概率权](smooth.md#远端带光滑权时的三个窗口) $f_{H_*}$，写 $\gamma=f_{H_*}*g$。则在 $|a|_\infty\ge 2H_*$ 有
$$
       |(\beta\mathcal L+\mu)\gamma(a)|
                                      \le\varepsilon_N\gamma(a).      \tag{5}
$$
先用[前一轮相对方程 (2)](smooth.md#结论)，其平滑函数 $\gamma_{\rm old}$ 与 $g$ 之比趋于一且在此处满足 $|\mathcal L\gamma_{\rm old}|\lesssim_* N^{-2}\gamma_{\rm old}$。由[局部热核与差分](cancel.md#初始界的半径)在半径 $H_*$ 读得 $g$ 在 $Q_{H_*/8}(a)$ 内与 $g(a)$ 可比。可先在一个小固定倍内用相对一阶差分，再走有界多段。故 $\gamma(a)\asymp g(a)$。

现在将[双窗口](weak.md)和[远端先反射](reflect.md)中一份远点源换成 $f_{H_*}$，另一份仍为 $a_0$。所有归一化的粗界由刚才的局部可比性成立。对称源的二阶差分及平移后的同一估计由 $f_{H_*}$ 的差分直接给出。凡需把原点再展宽一次的地方，取[整表平移的证明](smooth.md#远端带光滑权时的三个窗口)，即用尺度 $s$ 的共同平移并把 $f_{H_*}$ 在其自身尺度作 Fourier 展开，代替反射多项式插值。内测试只用指标差，故同一展开适用。$\Delta R$ 方程中将原点移至 $v$ 处时也将整个远窗平移。这样不再需要远点二点的多项式下界，原点恒等式的读数为 $\beta\mathcal L\gamma(a)/\gamma(a)$。比较误差为 $O_*(H_*^{-2})$，即得 (5)。用外区任意大 Dirichlet 盒的第一特征函数测试，得 $\mu\ge-\varepsilon_N$，如[前一轮证明](smooth.md#在较大的窗口作差)。

## 收回零频

取 $t=(\mu+2\varepsilon_N)/\beta$。由 (4)，按[临界平移的逆 Laplace 证明](shift.md#逆-laplace-与两端误差)及[无原子版本](scale.md#质量由温差给出)取内半径 $R=N^{1/6}$。具体地，令
$$
       e=\beta(\mathcal L+t)g-N\mathbf1_0-F,
         \qquad \widehat F=-\widehat U\,M
$$
用原文的动量函数 $M$。内盒有 $|e|\lesssim_* N^{-1/2}$，见[局部主项 (5)](shift.md#全格上的局部主项)，此处仅加了 $O_*(1/N)$ 的小质量。外区 $F$ 为三次倒数乘对数，(4) 中 $\langle a\rangle^{-2}g(a)$ 在与 $U_t$ 卷积后用[任意平移盒的总和界](weak.md#尺度及记号)。在 $|a|\asymp l$、$|x-a|\asymp u$ 的一层，费用至多 $C l^{-2} u^{-1}\min(l^2,u^2)$（距离均加一），两尺度求和得 $C/R$。于是
$$
    \|U_t*e\|_\infty\lesssim_*
       R^2/\sqrt N+R^{-1}+\varepsilon_N/\sqrt t+ N^{-14}/t
                       \lesssim_* N^{-3/20}.
$$
这里 $\varepsilon_N/\sqrt t\le\sqrt{\beta\varepsilon_N}$。由 $\|U_t*F+J\|_\infty\le C\sqrt t\log(2/t)$ 就有
$$
       \|\beta g-N U_t+J\|_\infty\lesssim_* N^{-3/20},
              \qquad N\sqrt t=4\pi d+O_*(N^{-3/20}).                 \tag{6}
$$
后式用 $g(0)=1$ 及 $G_0-U_t(0)=\sqrt t/(4\pi)+O(t)$。而
$\|U_t-U_s\|_\infty=|U_t(0)-U_s(0)|$，得到 (3) 前两式。

## 远区及体积和

写 $s_\pm=(\mu\pm\varepsilon_N)/\beta$。$\sqrt{s_+}$ 以及在 $s_->0$ 时的 $\sqrt{s_-}$，乘上 $N$ 后均与 $N\sqrt t$ 相差 $O_*(N^{-3/20})$。取 $B=N^{4/5}$。在 $B-2\le|x|_\infty\le B+2$，
$$
          \gamma(x)=(1+O_*(N^{-1/5}))\,U_{s_\pm}(x)/b
$$
对非负的 $s_\pm$ 成立。确实 $U_{s_\pm}-U=O_*(1/N)$，$g-G=O(1/N)$，并且 $f_{H_*}*G-G=O(H_*^2 B^{-3})$，由对称和二阶差分界。相对误差至多 $O_*(B/N+(H_*/B)^2)$。由 (5) 对 $\gamma$ 作外区最大值比较，
$$
      (1-\eta_N)U_{s_+}(x)/b\le\gamma(x),\qquad
      \gamma(x)\le(1+\eta_N)U_{s_-}(x)/b\quad(s_->0),\qquad |x|_\infty\ge B,
$$
其中 $\eta_N=C L^C N^{-1/5}$。右边需要 $\gamma$ 趋零，由零磁化时 $g$ 的可积谱密度得到。

卷积不改变总和；轴上指数率也不变，因为 $\gamma$ 在远区与 $g$ 可比。每个正 $s$ 的 $U_s$ 的轴上率为 $\operatorname{arcosh}(1+s/2)$，零质量时为零，见[轴上率](scale.md#阈值两侧)。故 $N\tau$ 满足 (3)。在体积和上两端的内盒费用都为 $O(B^2)$，比最小的主量 $N^2/L^C$ 小一个幂。由 $\sum U_s=1/s$（$s=0$ 时无限），有
$$
 \frac{1-O_*(N^{-1/5})}{b s_+}\le\chi,\qquad
 \chi\le\frac{1+O_*(N^{-1/5})}{b s_-}\quad(s_->0).
$$
若 $s_-\le0$ 则只用 $N/\sqrt\chi\ge0$，此时 $N\sqrt t\lesssim_*N^{-3/20}$。因 $b=G_0+O(1/N)$，得到 (3) 末行。

最后，$\beta_*$ 及 $\partial\mathcal O_N$ 上的各点因[原窗口](shift.md#结论)落入此处适用的范围。它们均有 $m_*=0$、$\chi=\infty$，由 (3) 得 (1)。有序集开且包含充分大的全部逆温，因此 $\beta\ge\beta_*$ 而 $m_*=0$ 的任何点都位于该窗口，代入 (3) 即得 (2)。
