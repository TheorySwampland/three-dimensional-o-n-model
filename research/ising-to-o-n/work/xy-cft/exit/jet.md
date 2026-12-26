# 局部逼近共形场时的速度得分

**条件推导，待复核。** 取三维零场自由 XY 的 $\beta_\chi$ 聚点 $Q$ 和一份共形磁场 $P$，后者磁维数 $1/2<\Delta<1$。用一份普通高斯格表。将[有限表的速度恒等式](../separated/response.md#有限表恒等式)用在 $Q$ 时，平移精确，特殊共形只在小球中近似。下面证明匹配梯度只需在 $Q$ 上裁剪。局部的相似与特殊共形得分可直接由**两场短表的无条件 Hellinger 距离**估计。

## 表和速度

取固定 $k\ge 24$ 的[再生窗](noisy.md#再生与噪声) $\psi$，中心
$$
     x_i=h O(i+u_0),\quad i\in\mathbb Z^3,\qquad
         u_0\in[0,1)^3,\quad O\in O(3).
$$
物理格宽 $0<h<1$。窗形也随 $O$ 转动。写 $X_i$ 为 $h^{\Delta-3}\psi(O^{-1}(\cdot-x_i)/h)$ 的真磁信号，两分量同读，$Y_i=X_i+Z_i$ 加独立标准高斯。暂对任意有限子表 $D$ 固定位置。期望、协方差和上标圈的中心化均对本表本场。两个光滑空间速度 $u,v$ 按
$$
    \mathcal D_v\Phi(f)
        =\Phi(-\operatorname{div}(v f)+\tfrac{\Delta}3
                                 \operatorname{div}v\, f),\qquad
        V_i[v]=\mathcal D_v X_i
$$
作用，只动信号。记
$$
 \begin{aligned}
   W[v]&=\sum_{j\in D} Z_j\cdot V_j[v],\qquad
          S_D[v]=E[W[v]\mid Y],\\
   C_{i,D}(u,v)
       &=\left[\nabla_i S_D[v]\cdot V_i[u]\right]^\circ ,\\
   R_{i,D}(u,v)
       &= E[\mathcal D_v V_i[u]\mid Y]
                           +\operatorname{Cov}(W[v],V_i[u]\mid Y).
 \end{aligned}                                                       \tag{1}
$$
$S_D[v]$ 是把信号改为 $X+\tau V[v]$ 时的密度对数导数。$R_{i,D}$ 是同时将被预测变量 $V_i[u]$ 改为 $V_i[u]+\tau\mathcal D_v V_i[u]$ 时其后验均值对于 $\tau$ 的导数。$v$ 为常平移或无穷小转动时，两项在 $Q$ 上均严格为零。$P$ 还有伸缩和特殊共形的同一性质。只需支持附近的场律协变。

设 $F$ 是固定光滑紧支磁窗乘积。对给定格表以
$$
        \widehat\Phi(f)=h^{3-\Delta}\sum_i f(x_i)\,Y_i
$$
重建每一腿，取乘积对噪声的 Wick 次序为 $F_h$。即在每一对因子之间减去所用线性噪声的协方差，按所有不交配对求和并乘每对一个负号。条件于真场，$F_h$ 的期望是再生窗替代后的磁词 $\bar F_h$。要求表覆盖所用各窗的支撑。于是对所有固定 $p<\infty$，
$$
    \|F_h\|_p\le C,\quad
    \|\nabla_i F_h\|_p\le C h^{3-\Delta},\quad
    \|\bar F_h-F\|_p\le C h^k.
                                                                    \tag{2}
$$
因为单窗噪声方差为 $O(h^{3-2\Delta})$，再生的确定误差在一致范数中为 $O(h^k)$，在一次导数中为 $O(h^{k-1})$。后一项由同一 Taylor 多项式再生后微分核得出。乘积用普通 Wick 磁矩上界和 Hölder。只在支撑附近用到的固定速度导数同样收敛。可一并对 $F$ 的空间正交轨道平均，重建也取对应平均。

## 两条恒等式

记 $\mathfrak Q_D(u,v)=\sum_i E[C_{i,D}(u,v)F_h]$。若两速度均在重建探针所用的各报告窗上为零，则
$$
                 \mathfrak Q_D(u,v)=\mathfrak Q_D(v,u).
                                                                    \tag{3}
$$
因为两边均为 $E[S_D[u]S_D[v]F_h^\circ]$，用高斯分部积分即可。若 $u$ 是全局常平移，则在 $Q$ 上
$$
       E\mathcal D_{[u,v]}\bar F_h
           =-\mathfrak Q_D(u,v)+
                     \sum_i E[R_{i,D}(u,v)\cdot\nabla_i F_h].
                                                                    \tag{4}
$$
这里 $[u,v]=(u\cdot\nabla)v-(v\cdot\nabla)u$。确实平移不变给出
$E[S_D[v]\mathcal D_u F_h]=-\mathfrak Q_D(u,v)$，因为 $E\mathcal D_u S_D[v]=0$。把左端的 $S_D[v]$ 换回 $W[v]$，补偿项经条件化是 (1) 中的协方差乘 $\nabla_i F_h$。
对 $Z$ 分部积分再加 (1) 中的首项得到 $E\mathcal D_v\mathcal D_u F_h$。由平移不变可减去 $E\mathcal D_u\mathcal D_v F_h$，交换子即 (4)。此步只需 $u$ 的精确对称性。

## 一枚高斯辅助读数

现在以 $x_i$ 为原点、$h$ 为长度单位，真场换成
$$
                U_h(f)=\Phi_Q(h^{\Delta-3}f(\cdot/h)).
$$
允许先将 $Q$ 乘固定正数。设各固定单位球内有界测试的普通任意固定阶矩统一有界。令 $D$ 为根 $i$ 附近半径 $M\ge2$ 的单位格子表。假定
$$
                D_{k,a}(U_h,P)\le C h^\lambda
                                                                    \tag{5}
$$
其中左边是[扩大短盒距离](globe.md#扩大的短盒距离)，权重 $m^{-a}$，窗与重叠上界足够大以容纳下述单位实验。$\lambda>0$。精度仍为一。取 $p,q$ 为固定次数以内、各项系数有界的多项式速度。记 $p$ 为第一根速度，$q$ 为第二根速度。若 $q$ 是无穷小共形速度，则对任意 $\delta>0$，有某个 $p_*>2$ 及 $B<\infty$，使单位坐标下
$$
  \boxed{\quad
   \|\nabla_i S_D[q]\|_{p_*}
    +\|C_{i,D}(p,q)\|_{p_*}
    +\|R_{i,D}(p,q)\|_{p_*}\le C_\delta M^B h^{\lambda-\delta}.
  \quad}                                                           \tag{6}
$$
都用 $U_h$ 的真实律。任意多项式速度的各固定阶范数则至多为 $C M^B$，直接由 (1) 和条件 Jensen 得到。

为证 (6)，将原信号改为 $X+\tau V[q]$，另加一枚实高斯报告，信号取
$$
                 \theta\big(V_i[p]+\tau\mathcal D_q V_i[p]\big)
$$
中的任一实分量。$|\theta|,|\tau|\le c M^{-B_0}$ 时窗的 $C^k$ 界及重叠一致，取 $B_0$ 足够大即可。记联合密度平方根为 $g_{\tau,\theta}$。两场之差在 Lebesgue 二阶中至多为 $C M^a h^\lambda$。每份的任意固定阶 $\tau,\theta$ 及单个 $Y_i$ 坐标的混合导数在二阶中至多为 $C_j M^{B_j}$。事实上密度导数除密度，是若干速度信号乘高斯 Hermite 多项式的条件期望，按噪声方向分量展开至多增加表长固定次幂。平方根求导用有限乘积及 Hölder 即可。以上也保证交换微分和积分。

在 $\tau=\theta=0$，用高阶有限差分可使两场平方根之差的任何固定混合导数的二阶范数至多为 $C_\delta M^{B'} h^{\lambda-\delta/2}$。具体对总阶 $j$ 用步长 $c' M^{-B_0} h^{\delta/(4j+4)}$，取余项阶数充分高。只需 $j\le2$。在 $P$ 上所有含恰一枚 $\tau$ 导数的这些量为零，因为变动是全部测量窗连同辅助窗的一次共同共形运动的切向量。故 $U_h$ 上这些导数本身满足同一估计。

将其除以初始 $g$，变成真实律下的二阶估计。对 $y_i$ 或 $\theta$ 写作 $\partial$，有
$$
        \partial\partial_\tau\log g^2
          = 2\frac{\partial\partial_\tau g}{g}
                 -2\frac{\partial_\tau g}{g}\frac{\partial g}{g}.
$$
第一种给 $\nabla_i S_D[q]$，第二种给独立标准高斯乘 $R_{i,D}$ 的相应分量。由上述条件矩，每个因子都有任意固定大阶的多项式上界，插值到略高于二阶，再用 Hölder 即得 (6)，包括另乘 $V_i[p]$ 做中心化的 $C$。辅助噪声独立且非零，去掉它只付常数。此论证没有在另一场的罕见样本上比较无界的对数似然。

## 由恢复方差的距离取得 (5)

取 $p_0$ 为方差归一窗。若只知 $D(T_{\log h}Q)\le C h^\lambda$ 对所有小 $h$ 成立，则[单位的逐步比较](moving.md#一段伸缩)给
$$
        \|\Phi_Q^1(h^{\Delta-3}p_0(\cdot/h))\|_2
                                    =c_\infty+O(h^\lambda),
                               \qquad c_\infty>0 .
$$
把 $Q$ 乘 $c_\infty^{-1}$，对任一固定形状的单位窗，归一化剩余差在普通二阶中为 $O(h^\lambda)$，对 $m$ 盒表的高斯距离花 $O(m^{3/2}h^\lambda)$。所以 $a\ge3/2$ 时有 (5)，且各单位球的固定阶矩一致有界。若只沿子列有 (5) 即可直接使用上述梯度估计。
