# 层间旋转只保留一部分共同方向

**研究推导，待复核。** 沿用[层图的空间收缩](layer.md#层和空间)。三维最近邻零场单位球面，固定有限 $N\ge3$，偶周期磁化率端点先取该温度周期热力学极限。假设 W，取可积二荷纪录与共同磁根、空间谱子列。层权 $A$ 不可约、非负、对称、对角为零，算子范数一，正单位主列 $a$。每条边的空间阵 $L_{ij}$ 逐项非负，$L_{ij}v=L_{ij}^{\mathsf T}v=v$，反向取转置。层数 $m$、$A$ 及以下的颜色阵固定。初图各层独立。

## 旋转和压强

取实颜色收缩 $O_{ij}=I_d\oplus R_{ij}$，反向取转置。令
$$
        C=(A_{ij}O_{ij})_{ij},\qquad
        V=\{(a_i u)_i:u\in\mathbb R^d\},
                 \qquad \ker(I-C)=V .
$$
$V$ 只用前 $d$ 根轴。这个假设包括沿闭路的旋转积有 $d$ 维共同不动空间的情形。确实先从根层沿树把一个标架传到各层，再用[旋转的平方差](fock.md#旋转的错位)即可。令
$$
 \begin{gathered}
       \mathcal A=(A_{ij}L_{ij}\otimes O_{ij})_{ij},\qquad
       W=\tfrac12Y^{\mathsf T}\mathcal A Y,\qquad
       M_i=v^{\mathsf T}Y_i,\qquad
       U=\tfrac12 M^{\mathsf T}C M,\qquad B=W-U,\\
       \bar M=\sum_i a_i\Pi_d M_i,\qquad U_+=|\bar M|^2/2,
                    \qquad U_0=U-U_+ .
 \end{gathered}
$$
$\Pi_d$ 只取前 $d$ 个坐标。记 $T$ 为 $\mathcal A$ 限于余空间并以单层余协方差平方根夹心后的二范数极限，按[有号收缩](fock.md#主模以外的任意收缩)取子列。置
$$
     D_0(q)=\det{}_{V^\perp}(I-q C)^{-1/2},\qquad
     D_1(q)=\det{}_2(I-q T)^{-1/2},\qquad
     \psi_q(u)=D_0(q)D_1(q)\prod_i\mathcal L(a_i u).
$$
假设 $2\le d\le N$。则
$$
       \boxed{\qquad
          \lim_R\eta^d\mathbb E e^W
                 =(2\pi)^{-d/2}\int_{\mathbb R^d}\psi_1(u)\,du .
              \qquad}                                              \tag{1}
$$
$V$ 外容许负一特征值。$d=0$ 时由[严格次临界的主模](fock.md)得到相同公式。下文在加场后仍用一根没有场的共同方向，所以没有用它证明 $d=1$。若 $m=2$，则 $d=1$ 也在[分层投影](partial.md)的范围内。

## 两种补偿

用 $s=1-q$，置
$$
   \begin{aligned}
     J_q(h)&=\mathbb E e^{qW+s h\cdot\bar M-s|h|^2/2},&
     j_q(u)&=s^{d/2}J_q(u/\eta),\\
     Z(q)&=\eta^d\mathbb E e^{q W+s U_+}
              =(2\pi)^{-d/2}\int_{\mathbb R^d}j_q(u)\,du
                                    &&(q<1).
   \end{aligned}                                                    \tag{2}
$$
两个指数归一成的概率分布分别记为 $Q_{q,h},Q_q^+$。对 $h$ 用共同旋转取第一轴。第一种图留第二轴无场，第二种图保留整个共同子空间对称。在第二种图中，$sU_+$ 的异点边只连前 $d$ 轴，同点项按自旋长度确定改写为其余轴上的负平方和及常数。因此都满足[留一根轴的锥条件](../../continuity/cone-source.md#实铁磁图)。

当 $q$ 在 $[0,1)$ 的紧集上时有
$$
                  j_q(u)=\psi_q(u)+o(1)                             \tag{3}
$$
对 $u$ 的各紧集一致。取[严格收缩余模的有场式 (3)](subspace.md#主模的任意临界子空间)，该文的 $A$ 用 $qC$，各层主磁场用 $a_i h$，余算子用 $q\mathcal A$ 在余空间的限制，即得此式。

当 $q\to1$，$s\gg\tau$（比值趋于无穷）时，对任意 $u\to u_*$ 有
$$
                      \liminf_R j_q(u)\ge\psi_1(u_*).
                                                                    \tag{4}
$$
事实上以 $h=u/\eta$，取 $\zeta$ 为 $d$ 维标准高斯，$y=h+\sqrt{q/s}\,\zeta$，$l_R(x)=e^{-|x|^2/2}\mathbb E e^{x\cdot M_i}$。主模线性化后
$$
            j_q(u)=\mathbb E_\zeta
                  \left[\prod_i l_R(a_i y)\,
                                \mathbb E_{a y} e^{q(U_0+B)}\right] .\tag{5}
$$
$\mathbb E_{a y}$ 指逐层独立按 $a_i y$ 加场。固定 $\zeta$，有 $\eta y\to u_*$。因 $U_0$ 只读 $V^\perp$，在 $U_0$ 中各 $M_i$ 可减去 $a_i y$。$B$ 只读余空间。在独立层中两者有联合高斯二次型极限，由[主模倾斜的重叠](layer.md#只给主模耦合)的证明，保留有限个颜色矩阵元即可。两个极限独立，$\exp(U_0+B)$ 的极限高斯积分为 $D_0(1)D_1(1)$。截断后用 Fatou 给出 (4)。

在 $Q^+_q$ 的归一因子中也可保留 $q=1$，这时取 $x\in\mathbb R^d$，
$$
    Z(q)=(2\pi)^{-d/2}
       \int \prod_i l_R(a_i x/\eta)\,
                  \mathbb E_{a x/\eta} e^{q(U_0+B)}\,dx .
                                                                    \tag{6}
$$
与 (4) 同理，$q\to1$ 时下极限至少为 (1) 右端。

## 一个有小超额的水平

在内部区间固定 $L\ge1$，只考虑 $q\to1,\ s\gg\tau$ 且有
$$
                 j_q(u)\le\psi_q(u)+\alpha
                               \qquad (|u|\le L).                  \tag{7}
$$
$\alpha>0$ 可取为依赖 $L$ 及共同极限数据的充分小的固定常数。此处不要求与下一参数有间隔。记 $h=u/\eta$，
$$
       X_i=\sqrt s\,(Y_i-a_i v h),\qquad
       H=\sqrt s\,(\bar M-h),\qquad
       Z_X=\tfrac12 X^{\mathsf T}\mathcal A X
                         =s(W-h\cdot\bar M+|h|^2/2).
$$
末端则取 $Q^+_q$，$q\to1$，要求
$$
          Z(q)\le (2\pi)^{-d/2}\int\psi_1(u)\,du+\alpha ,
                                                                    \tag{8}
$$
并改用 $X_i=\eta Y_i,\ Z_X=\tau W$。以下两种情形共同写 $Q$ 为所用的图，$t=s$ 或 $\tau$ 为其平方尺度。

有
$$
 \boxed{\quad
         \mathbb E_Q e^{c(|Z_X|+\sum_i|v^{\mathsf T}X_i|^2)}
                          \le C,\qquad
         \mathbb E_Q (X^2_{i,w})^2
                 \le C[(v^\top w)^2+t K(w,w)]\quad(w\ge0).
     \quad}                                                       \tag{9}
$$
数字上标表示轴，$X^b_{i,w}=w^\top X_i^b$。在内部界中常数可依赖 $L$。

先记录一项概率比较。任给足够小而固定的 $\lambda>0$，取 (7)、(8) 的 $\alpha$ 充分小，则分别在 (5)、(6) 中可限于
$$
       |\zeta|\le C_\lambda\ \text{或}\ |x|\le C_\lambda,\qquad
               |B|+|U_0|\le C_\lambda
$$
且丢掉的归一化概率至多为 $\lambda$。确实上述下界计算可用有界连续截断，截断后的高斯积分逼近预报值，再用 (7) 或 (8)。内部区间对 $u$ 紧集一致，由逐列的收敛及 $\psi_1$ 的正下界。

在上述限制内，密度由固定倍独立层有场律控制，并保留有界的参数积分。因此下列各量分别在 $Q$ 下以至少 $1-2\lambda$ 的概率有固定上界，

* 任一确定单位列下的 $|X_{i,w}^b|$，以及正权边上 $|\langle X_i^2,L_{ij} X_j^2\rangle|$。
* 对 $w\ge0$，$|X_{i,w}^2|$ 除以 $v^\top w+\sqrt{t K(w,w)}$。
* 内部区间对 $w\ge0$，$|X_{i,w}^2-a_i (v^\top w)H^2|$ 除以 $\sqrt{s K(w,w)}$。

零列略去。第一项用[带场中心估计](../largefield/pressure.md#初始强场的重叠)和[逐边重叠矩](layer.md#补偿场及矩估计)，$X_i$ 与以各自实场为中心的列只差有界倍的 $v$。后两项在第二轴没有场，独立图的方差由[强场核比较](strong.md#一张有限图上的比较)给出，且 $K(w,w)\ge(v^\top w)^2$。在末项的差中共同场的主项恰好抵消。

## 空轴控制其余方向

记 $G$ 为 $Q$ 下所有层 $X^2$ 的二点矩阵。因第二轴的符号是无场铁磁 Ising，每个对角层块 $G_{ii}$ 是非负列外积的正积分。对非负窗 $w$，空轴二阶与四阶的比有统一界，由[锥定理的单轴实根](../../continuity/last-axis.md#实根处的权重)。故上面的第二项及 Paley–Zygmund 证明 (9) 第二式。
用非负列外积分解对该式取迹，
$$
      \|G_{ii}\|_{\rm F}^2
                  \le C\operatorname{tr}((vv^\top+tK)G_{ii})
                  \le C'\|G_{ii}\|_{\rm F}.
$$
其它层块由半正定性得相同界。

这里可用[中心化单腿及重叠 (1)–(3)](../largefield/center.md#中心化单腿)，说明对不同颜色边的适用性。将其标签改成
$(X_i^b+\mathrm i X_i^2)/\sqrt2$ 或 $(-X_i^b+\mathrm i X_i^2)/\sqrt2$，$b\ne2$。各标签对应[锥条件](../../continuity/cone-source.md#实铁磁图)中同向的闭锥方向，场在第二轴以外为实平移。这时全体变量同取下半平面即可，再整体反号改回上半平面。第二轴整体反号使系数实。一次截取和中心化不变，两个标签的中心二次系数由[逐点协方差比较](../../continuity/last-axis.md#两个比较)在绝对值下以 $G$ 相应项上控。故该文的行和及有向圈估计原样成立。逐点确定平移先在中心化中消去，末尾再加回均值。特别地，对任意单位列及轴，中心化单窗有统一的次高斯界。

由第一项概率界，任一层 $\|\mathbb E_Q X_i\|$ 有界，沿均值方向测试即可。第二轴的每条正权边有非负期望 $b_{ij}$，用中心化重叠界及[有理重数步骤](layer.md#补偿场及矩估计)，其二次均值范数至多 $C(1+b_{ij})$。第一项概率界及 Cauchy 于是给 $b_{ij}\le C$，只需一开始选 $C\sqrt{2\lambda}<1/2$。
这里 $C$ 只依赖重叠界的普适乘数及 $L_{ij}$ 行列和的上界，后者由 $v_x\asymp R^{-3/2}$ 得到。更明确地说，$G$ 的二范数所给的加法项可依赖 $\lambda$，乘 $b_{ij}$ 的系数与它无关。再用同一重叠界对各轴的中心化读数，改回复合均值时只添两个有界范数的线性读数及一个有界常数，得到 (9) 第一式。

## 内部的主模和第二轴

在 (7) 下，写 $\epsilon=\eta/\sqrt s$，则
$$
 \begin{aligned}
       &\mathbb E_Q H=O_L(\epsilon),\qquad
         \operatorname{Cov}_Q H=I_d+O_L(\epsilon^2),\qquad
                          -\operatorname{cum}_4(H^2)\lesssim_L\epsilon^4 ,\\
       &\mathbb E_Q
         |X_{i,w}^2-a_i(v^\top w)H^2|^2
                     \lesssim_L s K(w,w)+\epsilon (v^\top w)^2
                                      \qquad (w\ge0).
 \end{aligned}                                                    \tag{10}
$$
第一行由 (4)、(7) 及[平方半径的根乘积](center.md#真竖边图上的小值事件)。具体地，在 $Q_{q,0}$ 给 $\sqrt s\,\bar M$ 加共同场 $z\in\mathbb R^d$，对数矩母函数减 $|z|^2/2$ 等于 $\log(j_q(\epsilon z)/j_q(0))$。共同轴上是 Lee–Yang 根乘积，$Q_{q,0}$ 在前 $d$ 轴有旋转对称。于平方半径 $0,L^2/(2\epsilon^2),L^2/\epsilon^2$ 用弦差，根参数平方和为 $O_L(\epsilon^4)$，再在 $z=u/\epsilon$ 微分即得。

第二行只用一根空轴。先归一到 $a_i v^\top w=1$，写 $P_0=X_{i,w}^2,\ H_0=H^2$。若 $sK(w,w)\ge1$，直接用 (9)。否则两个方差均有界。设 $\sigma^2=\mathbb E_Q(P_0-H_0)^2,\ d_0=(-\operatorname{cum}_4 P_0)^{1/4}$。按[小值估计中的混合累积量 (3)](center.md#非负磁窗减去近高斯的磁窗)，
$$
        \operatorname{cum}_4(P_0-H_0)
              \le -d_0^4+C_L(\epsilon d_0^2+\epsilon^2)
              \le C'_L\epsilon^2 .
$$
所引混合估计只在第二轴取两枚非负窗，使用[两个正方向的矩阵表示](../largefield/gauss.md#两个正方向之间的矩阵)，不需要另一空轴。因此
$\mathbb E_Q(P_0-H_0)^4\le3\sigma^4+C'_L\epsilon^2$。若 $\sigma^2$ 大于充分大倍的 $\epsilon$，超过半个标准差的概率有普适正下界。由第三项概率界即得 (10)，取 $\lambda$ 小于该正下界的一半。

对第一轴的中心化列，其协方差按半正定序不超过第二轴的协方差。这里用[纵横差](../larger/transverse.md#第三阶符号的微分式)的二阶符号。所需的[两种荷源](../../continuity/cone-source.md#两个独立荷源及定向作用)适用于当前前两轴和所有其余收缩，齐次化及对有号方向的实根论证见[正源二次型](../traceaxis/pole.md#一个带任意纵向背景的三阶符号)。

于是对第一轴任意实单位列 $w$，
$$
            \operatorname{Var}_Q(X_{i,w}^1-a_i(v^\top w)H^1)
                                                   \lesssim_L s+\epsilon ,
$$
以 (10) 作用在正负部分即可。该差在 (5) 的截断积分内以固定正概率为 $O_L(\sqrt s)$，因包含 $y$ 的线性项消去，其余用[中心协方差及均值](../largefield/pressure.md#初始强场的重叠)。这给出二次矩的同一上界，特别
$$
                   \sum_i \|\mathbb E_Q X_i\|^2
                                      \lesssim_L s+\epsilon .       \tag{11}
$$
其余轴的均值由反号对称为零。(1) 的内部积分和末端见[共同子空间的收尾](fixed.md)。
