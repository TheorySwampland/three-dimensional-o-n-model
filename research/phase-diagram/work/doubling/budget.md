# 第一荷的变温与二次球谐的差额

研究推导，待复核。沿用[第一荷的模长](pulse.md)的有序点、真空层链、$B=L^2$。只取自旋层，记
$$
     \ell=e^{-E_1},\qquad b=1-\ell,\qquad \ell_2=e^{-E_2},\qquad
     \Delta=\frac1N+\frac{N-1}N\ell_2-\ell^2,\qquad
     C=\partial_\beta^2\log\lambda .
$$
$\lambda$ 是原单步转移的真空首值。$C$ 为每时间层的比热读数，没有除以 $B$。写 $s,t$ 为相邻两层，$F(s)$ 为第一荷归一协变向量，$G=|F|^2$，置
$$
     X=F(s)\cdot F(t),\quad
     K_*=\mathbb E[G(s)G(t)-X^2],\quad w=(N-1)\ell/\beta .
$$

## 结论

对固定有序点，所有充分大偶宽均有
$$
          \boxed{\qquad |\ell'|^2\le C\Delta .\qquad}                \tag{1}
$$
还可以从两边扣出一份符号确定的角响应。令
$$
      S=(N-2+\beta B)K_*+(N-1)\mathbb E X^2 .
$$
则
$$
      \boxed{\quad
        \left|\ell'-\frac{K_* w}{S}\right|^2
                \le\left(\Delta-\frac{K_*^2}{S}\right)
                       \left(C-\frac{w^2}{S}\right),
      \qquad K_*\sim2b,\qquad S\to(N-1)(1+\beta/\rho).
      \quad}                                                         \tag{2}
$$
右边两个括号均非负。特别
$$
       \liminf_L\frac{\Delta}{b^2}
                 \ge\frac4{(N-1)(1+\beta/\rho)} .                    \tag{3}
$$
在 $\ell'=-\ell E_1'$ 中，第一项 $K_* w/S$ 对应 $-E_1'/E_1$ 的正量，除以 $\ell E_1$ 后趋于 $2\rho/[\beta(\rho+\beta)]$。这与[另一种正项](pulse.md#结论)不相加。此处的未知误差由第二荷能量和真空比热等控制。$\int_I C/B\,d\beta\le6$ 对任意温度区间 $I$ 成立，但单有 $\Delta=o(b)$ 尚不足以在乘 $1/E_1$ 后给出过端点的积分界。

## 单步热涨落与层内涨落

令
$$
         U(s,t)=\tfrac12(H(s)+H(t))+\sum_i s_i\cdot t_i,\qquad
         W=U-\mathbb E U,\qquad h(s)=\mathbb E(W\mid s).
$$
$H$ 为层内水平键和。对 $K$ 的首特征值作两次微分，或在平稳链上对相邻步求和，得到
$$
                C=\mathbb E W^2+2\langle h,(1-P)^{-1}h\rangle .
                                                                       \tag{4}
$$
逆取在常数正交补上。确实 $\mathbb E W(s_0,s_1)W(s_j,s_{j+1})=\langle h,P^{j-1}h\rangle$ 对 $j\ge1$ 成立，有限宽度下谱隙正。若用特征值微分，$K''$ 给同一步二阶矩，$K'$ 作用于正首函数再去掉投影，对应 $h$。这也说明 $C\ge0$，而 $|\partial_\beta\log\lambda|\le3B$。第一荷顶部在该荷子空间单重，按协变向量的各坐标平均，得
$$
             \ell'=\mathbb E X W
                   =\langle G-1,h\rangle-\mathbb E (u-b)W,\qquad
                    u=|F(s)-F(t)|^2/2 .                              \tag{5}
$$
于是
$$
        |\ell'|^2\le C\left[\operatorname{Var}u+
                                 \tfrac12\mathcal D(G)\right],
        \qquad \mathcal D(G)=\langle G,(1-P)G\rangle .
$$

对[二次无迹矩阵 (4)](pulse.md#第一二荷控制模长)改用单步自旋转移。以 $\eta=2b-(N-1)(1-\ell_2)/N$ 记该式方括号，得到
$$
     \operatorname{Var}u+\tfrac12\mathcal D(G)
                    \le \Delta+\eta\operatorname{Var}G
                                      -\mathcal D(G)/N.              \tag{6}
$$
在 $G$ 上，去掉常数后[谱隙](filter.md#结论)至少为 $(2\pi-o(1))/L$，乘子用 $1-P$。又 $\eta=o(1/B)$，所以 (6) 右侧至多为 $\Delta$，即得 (1)。其实在任意宽度只要 $\eta\le \operatorname{gap}_{\mathrm{inv}}(1-P)/N$ 就足够，隙取在内部正交群不变量的常数正交补上。

## 用层间相对转动扣掉一部分

令 $T$ 遍历内部坐标平面上的单位转动生成元，$D_T$ 只共同转动第二层 $t$。写
$$
 \begin{gathered}
       j_T=\sum_i (Ts_i)\cdot t_i,\qquad
       y_T=(T F(s))\cdot F(t),\qquad
       R=\sum_T(D_T y_T-\beta j_T y_T)
                          =(N-1) X-\beta\sum_T j_T y_T .
 \end{gathered}
$$
因两层联合律中，层先验、各自真空首函数和层内作用均保持此转动，只有跨层指数的导数 $-\beta j_T$。故对任意光滑测试 $Y$，
$$
                \mathbb E R Y=-\mathbb E\sum_T y_T D_T Y .
$$
$R$ 关于两层对称，因此给定任一层均值为零。又 $D_T X=-y_T$，$\sum_T y_T^2=G(s)G(t)-X^2$，从而
$$
    \mathbb E R X=K_*,\qquad
    \mathbb E R u=-K_*,\qquad
    \mathbb E R W=\mathbb E\sum_T y_T j_T=w.
$$

这里可以直接控制 $R$ 的二阶矩。设 $J=\sum_T y_T T$，等于 $F(t)F(s)^{\mathsf T}-F(s)F(t)^{\mathsf T}$。有
$$
 \sum_T y_T D_T j_{T'}=\sum_i(T's_i)\cdot Jt_i,\qquad
 \sum_T y_T D_T y_{T'}=X y_{T'} .
$$
以 $R$ 自身作分部测试，再用 $\mathbb E R X=K_*$，有
$$
 \begin{aligned}
      \mathbb E R^2
           &=(N-1)K_*+\beta \mathbb E\sum_i (Js_i)\cdot(Jt_i)
                          +\beta\mathbb E X\sum_T j_T y_T\\
           &=(N-2)K_*+(N-1)\mathbb E X^2+
                                  \beta \mathbb E\sum_i (Js_i)\cdot(Jt_i)
             \le S .
 \end{aligned}
$$
最后用 $\|J\|_{\rm op}^2=\sum_T y_T^2$。在 (5) 的两份向量上同时作一次正交投影。具体取直和空间中
$$
        v=\left((1-P)^{1/2}(G-1)/\sqrt2,\; b-u\right),\qquad
        v'=\left(\sqrt2(1-P)^{-1/2}h,\; W\right).
$$
内积为 $\ell'$，平方范数分别至多 $\Delta$ 和等于 $C$。它们与 $(0,R)$ 的内积分别为 $K_*,w$。若有必要，为 $(0,R)$ 补一个与两向量正交的坐标使其平方范数恰为 $S$。扣去此方向再用 Cauchy，得到 (2) 的不等式。

最后，由同一无迹矩阵估计 $\mathcal D(G)+\mathbb E u^2=o(b)$、$\mathbb E G^2\to1$。按 $X=(G(s)+G(t))/2-u$ 展开，
$$
        K_*=2b\mathbb E G^2-\tfrac32\mathcal D(G)-\mathbb E u^2
                       \sim2b,\qquad \mathbb E X^2\to1 .
$$
由于 $2Bb\to(N-1)/\rho$，得到 $S$ 的极限和 (3)。这里未对 (3) 的极限余项作温度微分。
