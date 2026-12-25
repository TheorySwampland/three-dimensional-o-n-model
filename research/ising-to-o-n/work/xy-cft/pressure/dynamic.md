# 单点动力学上磁窗的扩散时间紧性

取三维 $\beta_\chi$ 自由 XY，沿[二点幂界 (1)](matched.md#结论)成立的格距列。可把该幂写为 $q\in(1,3)$。取 $L=1/a$，$b=b(a)$，$c_L=b^2 L^3$，
$$
           F=\frac1{b L^3}\sum_x f(x/L)\cdot s_x ,
$$
$f$ 是固定有界紧支窗。取每点单位速率的热浴重抽或角扩散的非负生成元 $D$，即[活动切口](diffusion.md)的两种 Dirichlet 形式。可先用有限区域内的更新，外侧固定不动。全格上用柱函数形式的闭包，单点热浴的各项有界正，角导数可闭由单点 Gibbs 分部积分得到。以下为研究推导，待复核。

## 高能尾

对 $M\ge1$，
$$
        \boxed{\qquad
              \|\mathbf1_{\{L^2D\ge M\}}F\|_2^2
                     \le C_f M^{-(3-q)/2} .
              \qquad}                                                \tag{1}
$$
更一般地，可先给出任意一批独立单点高斯报告 $Y$，使用给定 $Y$ 的实际后验生成元 $D_y$ 及后验平方均值，再对 $y$ 作真实平均，(1) 仍成立。精度及掩膜任意，常数不变。于是两种情况都有
$$
      \langle F,(1-e^{-\tau L^2 D})F\rangle
                         \le C_f\tau^{(3-q)/2},\qquad 0<\tau\le1,   \tag{2}
$$
后验式仍取平均。这里得到的是扩散时间上的均方连续模，不主张动态场极限已经唯一或在此时间单位下非静止。

**证明。** 将原格按边长 $k$ 的立方块划分，$1\le k\le L$，令 $F_Q$ 表取在其中一个块上的和。给定报告 $y$，在该块的同心二倍与四倍盒之间取 $m\asymp k$ 层切口。在[活动切口的能量式 (5)](diffusion.md#二活动切口的精确能量)中取 $D$ 所代表的检验为 $F_Q$，使用单份真实后验。检验不要求在 $[0,1]$ 中，只把望远镜和上界换成 $\mathbb E_y F_Q^2$ 即可。撤去辅助高斯并平均各层，得到光滑 $g_Q$，满足
$$
 \begin{aligned}
   \mathcal D_y(g_Q)&\le C k^{-2}\mathbb E_y F_Q^2,&
   \mathbb E_y g_Q^2&\le \mathbb E_y F_Q^2,\\
   \mathbb E_y[(g_Q-F_Q)H]&=0
     &&\text{对所有四倍盒外的有界读数 }H .
 \end{aligned}
$$
末式来自每个消边报告给定后内外独立。小的 $k$ 可将倍数统一放大为八。不同块的梯度支撑重叠次数一致有界，单点重抽的能量也如此。两个误差在各自放大盒不相交时正交，其余项用 Cauchy。记 $g=\sum_Qg_Q$，则
$$
      \mathbb E_Y\big[\|F-g\|_{2,y}^2+k^2\mathcal D_y(g)\big]
            \le C\sum_Q\mathbb E F_Q^2\le C_f (k/L)^{3-q}.          \tag{3}
$$
这里乘积测试正交只在同一个真实后验内使用，最后一步则回到原先验的二点求和，因而不需要给定外场的相关比较。

取 $1\le M\le L^2$，令 $k$ 与 $L/\sqrt M$ 可比，(3) 与谱定理即得 (1)。若 $M>L^2$，直接对 $F$ 算能量，$\mathcal D_y(F)\le C_f/c_L$。二点对角界给 $c_L\gtrsim L^{3-q}$，因 $q>1$ 有 $L^2/(M c_L)\lesssim M^{-(3-q)/2}$。最后按二幂谱带或分布函数积分得 (2)。

## 全格距极限下的分数阶阈值

另假设有[非零全格距极限](../normalization.md)，$f$ 取非零光滑紧支窗。使用全格**先验**的生成元，令 $\theta_*=(3-2\Delta)/2$。则
$$
 \begin{cases}
     \sup_{L\ge1}\langle F,(L^2D)^\theta F\rangle<\infty,
                                 &0<\theta<\theta_*,\\
     \langle F,(L^2D)^\theta F\rangle\to\infty,
                                 &\theta>\theta_* .
 \end{cases}                                                        \tag{4}
$$
小 $L$ 的单位可在紧区间取有正下界的标准磁归一。第一式由 $q>2\Delta$ 任意逼近及 (1) 得到。

为证第二式，记 $X_k$ 为半径 $k$ 的盒内二点和。则 $c_L\asymp X_{\lfloor L\rfloor}=L^{3-2\Delta+o(1)}$，且存在 $\eta>0$ 使 $X_k\lesssim k^{2-\eta}$。两项来自[二点正则变化及严格下端](../normalization.md)。用 $\mu_L$ 表 $F$ 对 $D$ 的谱测度。在 (3) 中逐块保留实际的行和，末项可改为 $C_f X_k/c_L$。因此
$$
           \mu_L([v,\infty))\le C_f X_{\lceil v^{-1/2}\rceil}/c_L,
                                 \qquad L^{-2}\le v\le1 .
$$
另一方面，
$$
               \int v\,d\mu_L\ge c_f/c_L,\qquad
               \int v^2\,d\mu_L\le C_f/c_L .                        \tag{5}
$$
前者对热浴来自单点条件密度的一致正下界，对转动能量直接用圆周均匀边缘。后者将 $DF$ 写成单点生成元作用于该点磁项的和，每项除去系数后有界、只读该点及一阶邻居，且给定该点外部后的条件均值为零。故不相邻的不同项正交。

在 $0<\delta<1$ 下，由上面的分布函数界，
$$
       \int_{[0,\delta]} v\,d\mu_L
                \le C_f L^{-2}+C'_f\,\delta^{\eta/2}/c_L .
$$
固定 $\delta$ 足够小，因 $c_L=o(L^2)$，这比 (5) 第一项的一半还小。再由 (5) 第二项截去足够大的常数以上的谱，得到固定 $0<\delta<M_0$ 使
$$
                 \mu_L([\delta,M_0])\gtrsim_f 1/c_L .
$$
从而 $\langle F,(L^2D)^\theta F\rangle\gtrsim_{\theta,f}L^{2\theta}/c_L$，证明 (4)。等号处可能受慢变因子影响，本页未作断言。

这一结果控制磁窗在高谱端的质量，并未把所有扩散尺度的慢函数反向表示为磁窗。后者与[后验慢函数判据 (3)](diffusion.md#一混合边界与扩散尺度)所需的方向有关。
