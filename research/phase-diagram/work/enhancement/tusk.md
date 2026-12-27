# 从被测边所在的块估计零场偶矩导数

研究推导，待复核。直接用[一束场 (A)](../turn/ladder.md)的记号和[双角平方](../turn/sine.md#双角的单项比较)，给出一类图上的结论。将强度为零的边删去，但保留待测 $e=xy$，将平行边合并。取含 $e$ 的块 $B$，指无割点的极大连通子图，桥独立成块。若删去 $B$ 的边后有整连通分量不与 $B$ 相交，容许保留。假设 $B$ 内含 $e$ 的全部简单路 $P$ 均满足
$$
       |E(P)|\le L,\qquad
       \sum_{b\in E(B):\,b\cap V(P)\ne\varnothing} J_b\le D .
$$
不限制整图、块、被挂在割点上的分图的大小。则对 $\sum p_i\le1$，
$$
            0\le H_n\le 4^L e^{2D}\binom{2n}{2} H_1.                   \tag{1}
$$
若 $e$ 是桥，允许强度任意大，并有 $H_n\le n^2\binom{2n}2 H_1$。故这两种情况下均有 (A)。一般图上这里的常数仍可随长度变大。

## 先消去挂在割点上的分图

用 $z_i=e^{\mathrm i\theta_i}$，$G_{uv}=E\cos(\theta_u-\theta_v)$。考察 $2n$ 个位置 $i_a$（可重复），标记 $\sigma_a=\pm1$，各占一半。令
$$
      U=\sum_a\sigma_a\theta_{i_a},\qquad
               H(U)=\partial_{J_e}E\cos U .
$$
删去 $B$ 内的边，含 $u\in V(B)$ 的分量为 $B_u$。这些分量两两不同。用 $\theta_u$ 作 $B_u$ 的零角，则 $B$ 上的角、各 $B_u$ 中去掉共同转动的角、其它连通分量相互独立。置
$$
     s_u=\sum_{a:i_a\in B_u}\sigma_a,\quad
     U_B=\sum_{u\in V(B)}s_u\theta_u,\qquad
     R_u=E_{B_u}\cos\left(\sum_{a:i_a\in B_u}\sigma_a\theta_{i_a}
                                      -s_u\theta_u\right).
$$
若不相交分量有非中性者则 $H(U)=0$。否则 $U_B$ 平衡，且
$$
                 0\le H(U)\le H_B(U_B)\prod_u R_u .
$$
其它分量的字符均值在 $[0,1]$，非负性用 Fourier 展开。若 $s_u\ne0$ 则
$$
                       R_u\le \sum_{a:i_a\in B_u} G_{u i_a}.           \tag{2}
$$
为证明，给 $u$ 添 $|s_u|$ 枚符号为 $-\operatorname{sgn}(s_u)$ 的腿。若原标记已经含 $u$，右端至少为一。其余情形按实配对展开所有点积边，一枚 $z$ 或 $\bar z$ 给复向量 $(1,\pm\mathrm i)$。同号两腿间的开路给零，异号给二，闭环也给二。固定一枚所添腿，逐条读出它到原标记 $a$ 的开路，含经过各边各次的顺序。已读路所余的图正是各点长度削弱的角图，见[剥离一条路](../turn/ladder.md#对端点星)。具体地，在本点已读 $b$ 对，再读 $d$ 对时，除去已读部分的权及普通角矩权后多出 $(1)_d/(1+b)_d$，以独立 $\operatorname{Beta}(1,b)$ 长度平方实现，$b=0$ 用长度一。已读路所取各条边的编号选择消去相应的阶乘。其余标记乘积模不超过一，删去这些标记后的上界正是到达 $i_a$ 的二点函数上同一条路的权，求和得 (2)。

## 块内有一条通过测试的路

对 $B$ 上的次数 $m$，记
$$
 W_m=\prod_b\cos^{m_b}(\theta_{b_-}-\theta_{b_+}),\qquad
 w_m=\prod_b(2J_b)^{m_b}/m_b!,\qquad
 I_m(V)=\int\sin(\theta_x-\theta_y)\sin V\, W_m\,d\theta .
$$
则 $Z_B^2 H_B(V)=2\sum_m w_m I_m(V)^2$。若 $I_m(U_B)\ne0$，在所有 $m_b>0$ 的边再加上 $e$ 的图中，必有一条经过 $e$、两端为不同的 $s_u,s_v\ne0$ 所在点的简单路 $P$。确实取新图中 $e$ 所在的块，若全部非零标记只从该块同一个割点进入或都在别的分量，固定该点角度后将整块及其无标记挂图对这角度反射，积分反号。若至少有两个不同入口，两入口间可取一条含 $e$ 的简单路。对非桥块，把 $e$ 细分后从新点向两个入口取两条内部不交的路即可。再分别延长到所挂的标记。

令 $m(P)$ 只给 $P$ 上除 $e$ 外每条边一枚。对一条固定的 $P$，
$$
 \begin{aligned}
       \sum_{m\ge m(P)} w_m I_m(U_B)^2
         &\le w_{m(P)}\sum_r w_r I_{r+m(P)}(U_B)^2\\
         &\le w_{m(P)} Z_B^2 .
 \end{aligned}                                                       \tag{3}
$$
最后一步先还原双角积分，留在指数外的两个 $W_{m(P)}$ 及四个正弦都至多一。反向估计 $H_B(\theta_u-\theta_v)$ 时，只留路径及所有在 $V(P)$ 外部的边。路径中 $I_{m(P)}(\theta_u-\theta_v)$ 的绝对值是 $2^{-|E(P)|}$，在树边增量上独立积分即可。余图的平方和给 $Z_{B\setminus V(P)}^2\ge e^{-2D} Z_B^2$。固定两端后，各条路在此下界中选的次数集合互不相交，因为补上 $e$ 后含 $u$ 的分量恰为这条路径。故
$$
        H_B(\theta_u-\theta_v)
                 \ge 2\cdot 4^{-L} e^{-2D}
                            \sum_{P:u\to v,\ e\in P}w_{m(P)} .          \tag{4}
$$
将 (3) 按可用端点分组再用 (4)，得 $H_B(U_B)$ 至多是全部不同非零入口对的 $H_B(\theta_u-\theta_v)$ 之和乘 $4^L e^{2D}$。

若 $B$ 仅含一条桥，$U_B=m(\theta_x-\theta_y)$，$|m|\le n$。设 $C=\cos(\theta_x-\theta_y)$。桥上响应是 $\operatorname{Cov}(C,T_{|m|}(C))$，$T_k$ 为第一类 Chebyshev 多项式。由其在 $[-1,1]$ 上的 Lipschitz 常数 $k^2$，此响应至多 $n^2\operatorname{Var}(C)$，不需任何参数上界。

## 恢复标记

每一对入口只需在这两处用 (2)，其余 $R$ 用一。跨入口的二点函数等于块内二点函数乘两侧挂图二点函数，只有块内因子受测边影响。于是
$$
               H(U)\le 4^L e^{2D}
                          \sum_{a<b} H(\theta_{i_a}-\theta_{i_b}) .
$$
桥版常数换成 $n^2$。对 $\prod_a X_{i_a}$ 展开投影，非中性项为零，中性项的总权 $4^{-n}\binom{2n}n\le1/2$。再给各位置独立权 $p$ 并求和，未选位置总权至多一。最后 $\sum_{ij} p_i p_j H(\theta_i-\theta_j)=2H_1$，得到 (1)。
