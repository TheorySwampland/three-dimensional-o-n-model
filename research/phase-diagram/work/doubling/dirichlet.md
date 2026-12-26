# 单槽删除的球内表示与高阶尾

研究推导，待复核。取[单槽读数](vacancy.md)、[任意本点方差](jump.md#任意本点方差)的完整单位球面模型，$N\ge2$，$\alpha=N/2$，$h=2\sqrt y$。把真实边强度简记成 $J_{ij}$，令 $d\ge0$ 是指定点 $i$ 的辅助对角元。除去辅助高斯带来的常数后记配分为 $Z$。写
$$
 H_i=h e+\sum_j J_{ij}s_j,\qquad
 U(r)=e^{-2d(1-r^2)}\left\langle e^{(r-1)H_i\cdot s_i}\right\rangle ,
 \qquad
 B(r)=e^{-2d(1-r^2)}
        \left\langle X_i e^{(r-1)H_i\cdot s_i}\right\rangle .
$$
$X_i=e\cdot s_i$。$U$ 中的配分比只将该点的自旋半径变为 $r$，$B$ 中的插入仍是单位自旋的坐标。下文 $b$ 只编该点的二次因子。

## 球内本征函数

取 $\varphi_b(r)=\Phi(-v_b r^2)$，$\gamma_b=-\varphi_b'(1)$，
$w_b(r)=-r^{N-1}\varphi_b'(r)/\gamma_b$。则
$$
 \boxed{\begin{aligned}
   q_b&=\int_0^1 w_b'(r) U(r)\,dr ,
       &1-q_b&=\int_0^1 w_b(r) U'(r)\,dr ,\\
   l_b&=\frac2{\sqrt y}\int_0^1 w_b(r) B(r)\,dr ,
       &w_b'(r)&=\frac{4v_b}{\gamma_b}r^{N-1}\varphi_b(r).
 \end{aligned}}                                                    \tag{1}
$$
特别，删去第一槽后的配分等价于给单点取球内半径，先验正比于 $e^{2d r^2}r^{N-1}\varphi_1(r)\,dr$，角度仍为均匀先验。因为 $\varphi_1$ 在 $[0,1)$ 正，$\gamma_1>0$，$w_1$ 也非负。后继槽的 $w_b'$ 改变符号。

证明用单位球上的 Dirichlet 本征方程 $-\Delta\varphi_b=4v_b\varphi_b$ 和 $\varphi_b(1)=0$。与 $e^{2W\cdot u}$ 作 Green 公式，按边界总面积归一，
$$
 \frac{\Phi(z)}{z+v_b}
        =\frac4{\gamma_b}\int_0^1 r^{N-1}\varphi_b(r)\Phi(r^2 z)\,dr ,
                          \qquad z=W\cdot W .
$$
乘 $W\cdot e$ 时把指数对 $u$ 沿 $e$ 求导再除二并分部，边界项为零。在 $W=H_i/2+\sqrt d\,\mathcal N$ 上取标准高斯 $\mathcal N$ 的期望，恢复其余格点的权重，即得 (1)。此处 $w_b(0)=0,\ w_b(1)=1$。公式可先乘 $Z$ 再解析延拓。

## 与真实半度数对照

写 $p_{b,n}=\int_0^1 w_b'(r)r^{2n}\,dr$。则
$$
 \begin{aligned}
    p_{b,n}
       &=\frac{[z^n]\big(\Phi(z)/(1+z/v_b)\big)}{[z^n]\Phi(z)},\\
    p_{b,0}&=1,\qquad
    p_{b,n+1}=1-\frac{(n+1)(\alpha+n)}{v_b}p_{b,n},\\
    2\int_0^1 w_b(r)r^{2n+1}\,dr
       &=\frac{1-p_{b,n+1}}{n+1}=\frac{\alpha+n}{v_b}p_{b,n}.
 \end{aligned}                                                     \tag{2}
$$
第一行取自 Green 公式，第二行乘回因子，第三行分部。按乘积权 $\prod_{a\in S}v_a^{-1}$ 在大小为 $n$ 的有限子集上抽样时，$p_{b,n}$ 恰是没抽到 $b$ 的概率。它随 $n$ 不增，由其它槽上的初等对称函数列对数凹即得，先截断再取极限。且 $\sum_b(1-p_{b,n})=n$。

在实正场下写 $U(r)=\sum_{n\ge0} u_n r^{2n}$，$B(r)=\sum_{n\ge0} b_n r^{2n+1}$。两列均非负，从把点积按颜色展开并逐点球面积分即知。$u$ 是概率分布，等于原点 $i$ 的半度数分布（边及场插入均计入）卷积一份均值 $2d$ 的 Poisson 律。于是
$$
       q_b=\sum_n u_n p_{b,n},\qquad
       l_b=\sum_n \frac{b_n}{\sqrt y}\,\frac{\alpha+n}{v_b}p_{b,n}.
$$
所以后续槽虽然没有 (1) 中的正先验，对这两类局部次数都有正核。

## 无辅助方差的尾项

以下取 $d=0$。直接用 $W=H_i/2$，$u=H_i\cdot H_i/4$，得到
$$
        q_b=\left\langle\frac{v_b}{v_b+u}\right\rangle,\qquad
        l_b=\frac1{2\sqrt y}\left\langle\frac{H_i\cdot e}{v_b+u}\right\rangle .
                                                                    \tag{3}
$$
若在复场碰到积分奇点，先积 $s_i$，由 $\Phi(u)$ 消去。真实图取度数有界，边强在正紧区间。记 $-s$ 为齐次场的任一根，$0<s\le S$。设
$$
   \theta_j=\frac{\partial_{x_j}Z}{\sum_k\partial_{x_k}Z}
       \quad(x_k=2\sqrt s,\ \text{作用中场为 }\mathrm i x_k X_k),
   \qquad \mathcal R(f)=\operatorname{Res}_{y=-s}\langle f\rangle .
$$
由[单根与同号导数](../../../ising-to-o-n/work/phase-diagram/simple.md)，$\theta_j>0$ 且总和为一。由[连通窗 (1)](pin.md)，$\theta_j\asymp\theta_i$ 于 $i$ 的邻点，任意支撑在闭星上的有界插入满足
$$
       |\mathcal R(f)|\le C\sqrt s\,\theta_i\|f\|_\infty ,
            \qquad \mathcal R(X_j)=\mathrm i\sqrt s\,\theta_j .
$$
这是因为 $dy/dx=-\sqrt s$，插入在根处的值即可计算留数。$v_b$ 充分大时，记 $\mu_b,c_b$ 为 $l_b,q_b$ 的留数，有
$$
 \boxed{\begin{aligned}
      \mu_b &=\frac{\sum_j J_{ij}\theta_j}{2v_b}
                                      +O(\theta_i/v_b^2),\\
      c_b&=\frac1{v_b}\left(
             s\sum_j J_{ij}\theta_j
            -\frac14\sum_{j,k}J_{ij}J_{ik}\mathcal R(s_j\cdot s_k)
                         \right)+O(\sqrt s\,\theta_i/v_b^2).
 \end{aligned}}                                                     \tag{4}
$$
确实 $\sqrt y=\mathrm i\sqrt s$，$u$ 在根处一致有界。将 (3) 在 $1/v_b=0$ 展开，取留数，常数插入的留数为零。余项直接用闭星界，故两式亦可任意固定阶继续展开。特别在非单点图上，高阶 $\mu_b\asymp\theta_i/v_b$，而
$$
      |c_b|\le C\sqrt s\,\theta_i/v_b\qquad (b\ge1).
$$
有限多个低阶指标可用[逐根矩阵](vacancy.md#多一根辅助轴)及 $\sum_b\mu_b=\theta_i$。这给出了可和的逐槽界。首项的非平凡点积全在两步邻点之间，包含三维最近邻格上的直向与斜向两类。尚无把这项及其余阶的总和从下界到 $-Cs\theta_i$ 的符号论证。
