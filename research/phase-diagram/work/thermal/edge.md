# 全温区的二次球谐与零磁化端点

沿用[开链分部估计](visit.md)的三维模型、$3\le N<\infty$ 和任意正紧区间 $J$。记 $M_\beta(h)$ 为正场 $hX$ 下体磁化，$m_\beta=M_\beta(0+)$，$Y$ 为任一横向坐标，$a_\beta(h)=\nu_{\beta,h}(X_0^2-Y_0^2)=1-N\nu_{\beta,h}Y_0^2$。$h=0$ 时取沿 $X$ 撤场的纯态。研究证明待复核。

## 结论

令 $b_\beta(h)=a_\beta(h)^{7/8}$。对 $0\le h,h'\le1$、$\beta,\beta'\in J$，

$$
   \boxed{\quad
       |b_{\beta'}(h')-b_\beta(h)|
             \le C_{N,J} (|\beta'-\beta|+|h'-h|)^{1/46}.
     \quad}                                                         \tag{1}
$$

特别地，在每个 $m_\beta=0$ 的逆温度处，

$$
   \boxed{\quad
      M_{\beta'}(h)\le C_{N,J}(|\beta'-\beta|+h)^{1/161}.
    \quad}                                                          \tag{2}
$$

这里 $M_{\beta'}(0)=m_{\beta'}$。此处从开链平均同时控制弱场和变温。原单元[横向平方和 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/bubble.md#结论)已给出零磁化点更强的弱场指数 $1/125$ 和变温指数 $3/314$。这里保留开链证明，因为它能控制[整张半径表的非局部测试](radius.md#一次输运)。

## 先在有限周期图作幂变换

下标 $L$ 表偶周期立方体上的量，体积 $V$，略去 $\beta$。设 $0<h\le1$。由[二次谐波下界 (4)](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/modulus.md#二两枚腿都能到达场)及[横向协方差支配](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)，

$$
                        0<M_L^4\le a_L\le M_L^2.
$$

事实上 $a_L\ge M_L^4$ 是固定其余坐标后对圆周用整数荷下界及 Jensen，上界来自 $\operatorname{Var}(X_0)\le\mu Y_0^2$。令 $T_\Sigma=\sum_i X_i$、$U=\sum_{i\sim j}s_i\cdot s_j$，无向边计一次。由纵横比较和[能量协方差 (4)](../../../ising-to-o-n/work/os/vector/energy.md#热力学支撑函数)及[三分量的版本](../../../ising-to-o-n/work/os/vector/qubit.md#结论)，

$$
         V^{-1}(\operatorname{Var}T_\Sigma+\operatorname{Var}U)
                                                    \le C M_L/h .
$$

对 $v=h,\beta$ 分别用场或真实键能的协方差求导。平移不变性及 Cauchy 给出

$$
   |\partial_v b_L|
        \le C a_L^{-1/8}\sqrt{M_L}\,h^{-1}
               \left(\frac hV\operatorname{Var}\sum_i Y_i^2\right)^{1/2}.
$$

前面的 $a_L^{-1/8}\sqrt{M_L}$ 至多一。故按[访问分段 (1)](visit.md#结论)，

$$
      \limsup_{L\to\infty}|\partial_v b_L|\le C h^{-1+1/46}.
$$

在固定正场紧区间可对积分用反向 Fatou，因为上式括号有统一常数界，由[隐一平面的方差 (1)](../../../ising-to-o-n/work/center-kernel/projection.md#一模型和结论)即可。因而对 $0<h_1\le h_2\le1$，

$$
 \begin{aligned}
    |b_\beta(h_2)-b_\beta(h_1)|&\le C(h_2^{1/46}-h_1^{1/46}),\\
    |b_{\beta'}(h_2)-b_\beta(h_2)|&\le C|\beta'-\beta| h_2^{-1+1/46}.
 \end{aligned}
$$

首式按[正场选态](../../../ising-to-o-n/work/continuity/face.md)延至 $h_1=0$。当 $|\beta'-\beta|\le1$，两侧先调到 $\max(h,h',|\beta'-\beta|)$ 再变温即可得 (1)，差更大时由有界性即可。若 $m_\beta=0$，则 $a_\beta(0)=0$。应用 (1) 和 $M_{\beta'}(h)^{7/2}\le b_{\beta'}(h)$ 即得 (2)。

## 如果有有限有序右端

设 $r$ 是有序分支的有限右端。则 $m_r=0$，(2) 直接给出 $m_\beta\le C(r-\beta)^{1/161}$ 于该分支靠近 $r$ 的一侧。对[开链继续和终止 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/confinement.md#一个点的温度积分)的温度积分，固定较小的有序点 $s<r$，记 $D_\beta=3\beta\nu_{\beta,0}(X_0X_{\mathbf e_1}-Y_0Y_{\mathbf e_1})$、$\alpha_\beta=m_\beta/(2D_\beta)$。则因 $2D_\beta\le6\beta m_\beta^2$，该积分的极限至少为

$$
                  \log(\alpha_\beta/\alpha_s)
                      \ge \frac1{161}\log\frac1{r-\beta}-C_{s,J}
                        \qquad(\beta\uparrow r).
$$

该必要下界用原单元的变温结果可直接把系数 $1/161$ 换成 $3/314$。未得排除该端点所需的反向上界。
