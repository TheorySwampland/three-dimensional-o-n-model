# 各荷首能量的逐温度响应

研究推导，待复核。三维最近邻零场球面，$2\le N<\infty$ 固定，$\beta$ 在任意给定有序紧区间 $J$。截面为正方周期图，$L$ 取全部偶数，$B=L^2$，$c_q=q(q+N-2)$。先取无限时间，$E_q$ 为第 $q$ 荷的首能量相对于真空的差，$D=\partial_\beta$。

## 结论

存在 $b>0$，对每个固定 $k\ge0$、$0<\delta<1/2$，
$$
 \boxed{\quad
    \sup_{1\le q\le L^{1/2-\delta}}
          \left|D^k\left(\frac{B E_q}{c_q}-\frac1{2\rho}\right)\right|
                                      \le C_{J,k,\delta} L^{-b}.
       \quad}                                                       \tag{1}
$$
$D$ 固定宽度及整数荷。特别地，$K_q$ 为每层施加总荷 $q$ 时全图的平均每层普通边副本数，$K_0$ 取零荷。由[净通量变温](../../../ising-to-o-n/work/phase-diagram/flux.md#二顶部凸性与下界)，
$$
       \boxed{\qquad
         \frac{K_q-K_0}{\beta E_q}
                    =-D\log E_q=\rho'/\rho+O_{J,\delta}(L^{-b}).
       \qquad}                                                      \tag{2}
$$
这一恒等式允许先在固定有序点取极限，不必先对温度积分。若有序分支有有限右端，任意固定正荷上 $\lim_L (K_0-K_q)/(\beta E_q)$ 的正部在临近该端点时积分必发散。还缺跨端点可积的单侧界。

另由[第一荷模长 (1)–(2)](pulse.md#结论)，用该文记号，
$$
       \frac{\rho'}\rho\ \ge\
            \limsup_L\frac{\operatorname{Cov}_{\pi_s}(G_s,H)
                              +\operatorname{Cov}_{\pi_z}(G_z,U)}
                             {E_1}
          +\frac{m^2}{2\rho}
          +\frac{2(\rho-\beta m^2)^2}
                     {\rho[N\beta+2\beta^2(1+a-2m^2)]}.             \tag{3}
$$
这里将两份标量模长的重权与真实变温对应到同一固定温度。

## 时间长度的有限个取值

使用[球面本征值的解析插值](symbol.md#结论)和[缓慢增长时间的压强微分](scale.md#结论)。记
$$
        D^k\Xi_L(u)=\sum_{j\ge1} D^k b_{j,L}\,u^j,\qquad
        f(\beta)=1/(2\rho),\qquad d=(N-1)/2.
$$
该解析插值的系数满足 $|D^k b_{j,L}|\le C_k C_1^j L^{12k}$。固定本轮的 $k,\delta$。取 $0<\theta<\min(\delta,1/4)$ 足够小，使以下固定倍数的时间长宽比都在[压强式 (1)](scale.md#结论)的适用范围内，具体取 $\theta<\min_{0\le i\le k}\theta_i/2$。置
$$
           r=\lceil L^\theta\rceil,\qquad
           l_a=a r L,\qquad Q=\lfloor L^{1/2-\theta/4}\rfloor ,
                     \qquad x_q=r c_q/L .
$$
$a$ 稍后只取固定有限个正整数。设 $h_q$ 为 $q$ 次球谐维数，定义
$$
        R_a=\sum_{0\le q\le Q} h_q e^{-l_a E_q},\qquad
        R_a^*=\sum_{0\le q\le Q} h_q e^{-a f x_q},
$$
以及相应概率 $w_a,w_a^*$。所有温度导数中 $l_a,Q,x_q$ 不变。

对任何固定正数 $D_0$，在 $0\le i\le k$，
$$
             D^i(\log\operatorname{Tr}P^{l_a}-\log R_a)
                            =O_{a,i,D_0}(L^{-D_0}).                 \tag{4}
$$
零阶的迹差中，非首副本有[一致隙下界](cap.md#只需补空间的谱隙下界)，首副本中 $q>Q$ 的能量由[虚角下界](../../../ising-to-o-n/work/phase-diagram/flux.md#二顶部凸性与下界)至少为 $c Q^2/B$。保留 $L$ 步取迹，其余步取范数，给 $O(L^d e^{-c L^{\theta/2}})$。两份迹都至少为一。作导数时在稍大有序紧区间上先取该零阶界。任意固定阶的两份对数导数都有粗多项式界。第一份用 $\log Z_{L,ar}-l_a\log\lambda$，有限周期的能量累积量由体积幂控制，首值用[真空隙给的复温度邻域](symbol.md#复温度与解析插值)。第二份由有限和、每个保留的 $E_q$ 的解析插值及 $R_a\ge1$ 得到。高阶差商即给 (4)。此法不用对可能混合的补空间谱投影求导。

以 $y=q\sqrt{r/L}$ 作 Riemann 和，$x_q=y^2+(N-2)y\sqrt{r/L}$。对每个固定 $a,i$ 有
$$
 \begin{aligned}
     D^i\!\left(\log R_a^*
         -d\log(\rho L/(a r))+\log c_N\right)
                       &=O_{a,i}(\sqrt{r/L}),\\
     \sum_q w_a^*(q) x_q^j
         &=(2\rho/a)^j\Gamma(d+j)/\Gamma(d)+O_{a,j}(\sqrt{r/L}).
 \end{aligned}                                                       \tag{5}
$$
用 $h_q=2q^{N-2}/(N-2)!+O_N((1+q)^{N-3})$ 于 $N\ge3$，圆周正阶恰为二。误差由高斯乘多项式及一阶导数可积得到。截断处的 $y$ 至少为 $c L^{\theta/4}$。由[小荷系数 (1)](cap.md#结论)在 $\delta=\theta/4$ 时的零阶结论，$w_a$ 的每个固定 $x_q$ 矩也一致趋于 (5) 的主项。这一步只需定性趋近。

由 (4)、(5)、[只加倍时间的压强式](scale.md#结论)，取固定
$0<b<\min(1/4,\text{压强式的误差指数})$，有
$$
         D^k\left[\log(R_a/R_a^*)-
                          \tfrac12\log(R_{2a}/R_{2a}^*)\right]
                                      =O_{a,k}(L^{-b}).               \tag{6}
$$
确实 $l_a\log\lambda$ 和体压强都精确消去，$B_{ar}=O(e^{-2\pi a r})$ 只在零阶出现。$b$ 不依赖本轮的 $k,\delta,\theta$。

## 放大第一项以外的系数

选取固定整数 $s$ 足够大，使 $s\theta/2>12k+5$。对 $1\le j\le s$ 记
$$
            Y_j=r^{1-j}D^k(b_{j,L}-\mathbf1_{j=1} f).
$$
在 $0\le q\le Q$，$u_q=c_q/L=O(L^{-\theta/2})$，所以
$$
             D^k(l_a E_q-a f x_q)
                       =a\sum_{j=1}^s Y_j x_q^j + O_a(L^{-3}).
                                                                      \tag{7}
$$
这是把[解析插值 (1)](symbol.md#结论)用于 $l_a E_q=a r \Xi_L(u_q)$，尾至多 $C_{a,k,s}r L^{12k}(C_1 u_q)^{s+1}$。系数 $Y_j$ 可能先只有粗多项式界。

证明全部 $Y_j=O(L^{-b})$。先取 $k=0$，对指数 $a f x_q$ 与 $l_a E_q$ 之间作线性插值，记中间概率为 $w_{a,t}$，$0\le t\le1$，定义 $\mu_{j,a}=\int_0^1\sum_q w_{a,t}(q)x_q^j\,dt$。其极限仍是 (5) 的主项，因为两端指数在 $q>0$ 上的比一致趋一。对数配分沿插值作一次积分，代入 (6)、(7) 得
$$
                   \sum_{j=1}^s a(\mu_{j,a}-\mu_{j,2a})Y_j
                                    =O_{a,k,s}(L^{-b}).              \tag{8}
$$
取 $a=1,\ldots,s$。矩阵极限为
$$
               a^{1-j}\,(1-2^{-j})(2\rho)^j
                                  \frac{\Gamma(d+j)}{\Gamma(d)} .
$$
它是节点 $1/a$ 的 Vandermonde 矩阵乘非奇异对角阵，逆范数在 $J$ 上有统一界。故得 $Y_j=O_{J,k,\delta}(L^{-b})$，不需要把矩阵极限的误差乘上初始的 $Y_j$ 粗界。

在 $1\le q\le L^{1/2-\delta}$ 时有 $x_q=O(L^{\theta-2\delta})$，因而
$$
          D^k\left(\frac{B E_q}{c_q}-f\right)
              =\sum_{j=1}^s Y_j x_q^{j-1}+O(L^{-3}).
$$
最后一项直接以 $C_{k,s}L^{12k}u_q^s$ 估计。由此已证 (1) 的零阶，重要的是此时误差指数不随 $\delta$ 改变。

## 实际温度微分

按 $k$ 归纳，假定 (1) 对所有低阶及每个固定正 $\delta$ 已成立，指数都是上述 $b$。本轮按 $k,\delta$ 重新选 $\theta,s$。在全部 $q\le Q$ 上，低阶的 (1) 取 $\delta'=\theta/4$，有
$$
        D^i(l_a E_q)=a (D^i f)x_q+O_{a,k}(L^{-b} x_q)
                                     \qquad(0\le i<k).
$$
特别地，$w_a$ 与 $w_a^*$ 下任一固定次多项式的均值相差 $O_{a,k}(L^{-b})$，沿两指数之间的线性插值求一次协方差即可，插值中的固定矩由高斯尾一致控制。

对 $\log R_a$ 作 $k$ 次微分，含最高阶导数的一项为 $-\sum_q w_a(q)D^k(l_a E_q)$。其余项是由上述低阶的有限个联合累积量构成的和。对 $\log R_a^*$ 同样展开，低阶项的差全为 $O_{a,k}(L^{-b})$。最高阶项相减时，先按 $w_a$ 取 (7) 的负均值，剩下 $a(D^k f)x_q$ 在两种概率下的均值差仍为 $O_{a,k}(L^{-b})$。因此 (6) 再给 (8)，这次 $\mu_{j,a}=\sum_q w_a(q)x_q^j$。同一矩阵求逆即完成归纳。这里的 $s$ 及参与比较的不同时间长度个数可依赖本轮精度，始终先固定它们再取 $L$ 极限。
