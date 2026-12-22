# 减场幅度由张量指数矩决定

**研究推导，待复核。** 用[中心配分的截断](clip.md)及[有界换端逼近](decrease.md)的 W、可积纪录、固定 $N\ge3$ 和记号。$A,B$ 维数为 $d,e=N-d$，两块内各有一轴受纵场 $tX_f+sZ_f$。$G(f,f)=1$，$p=G*f$，$f\ge0$ 光滑紧支。写
$$
          T_A=P_A-\frac de P_B,\qquad v=f/p,\qquad
          B_0=\alpha^{-1}D_{T_A}(v)
$$
为零场极限概率空间中的张量读数。先在固定 $t,s$ 作热力学及格距极限，后送两场趋于无穷。以下证明使用[尖锐的平面半径](radius.md)。

## 指数矩

表中的任一 $\lambda_*$ 均保证 $\mathbb E e^{uB_0}<\infty$ 于 $0\le u<\lambda_*$。多行适用时可取最大者。

| 条件 | $\lambda_*$ |
| --- | --- |
| 任意 $N,d$ | $1/d$ |
| $N=3,\ d=2$ | $3/4$ |
| $N=4,\ d=2$ | $1$ |
| $(v,v)_{K-2\alpha^2G^2}=0$ | $1$ |

这里 $p$ 在 $\operatorname{supp} f$ 有正下界。核 $H=\sqrt v\,G\sqrt v$ 的范数为一。确实 $\sqrt v\,p$ 在 $\{v>0\}$ 上严格正且为特征值一的特征函数。对称核非负，用该函数作 Schur 权即有上界。因而第一行由
$$
           T_A=\frac1e\sum_{i\in A,\ j\in B}(E_{ii}-E_{jj})
$$
及平面实指数矩的 Hölder 不等式得到，总正系数为 $d$。末行用[剩余独立性 (1)](../frequency/residual.md#等式)，零方差时只剩 Wick 平方，$T_A$ 的最大正特征值为一。$u\ge1$ 时不论是否有剩余项，高斯部分都已使指数矩发散。

若 $N=4,d=2$，把每个 $A$ 轴配到一个不同的 $B$ 轴，得到两个正交的平面差 $U,V$，均用 $v/\alpha$ 作窗，则 $B_0=U+V$。在有限图给定这两个平面的平方半径，它们是独立的零场 XY 角图。每个平面差在块内交换两轴时变号，它的每阶偶矩随本块的逐点平方半径递增。的确展开为非负系数乘积，单点插入是平方半径乘 $\cos(2\theta)$，XY Ginibre 给出角乘积非负并随各边耦合递增。两块的半径反向，故[振幅 FKG](../../os/vector/cluster.md#振幅单调差与正链权)给
$$
               \mathbb E U^{2i} V^{2j}\le
                             \mathbb E U^{2i}\,\mathbb E V^{2j}
                         \qquad(i,j\ge0).
$$
先逐阶传到极限。极限中两份符号可各自翻转，故用双曲余弦的非负级数得
$\mathbb E e^{uB_0}\le\mathbb E e^{uU}\mathbb E e^{uV}$。右侧两项在 $|u|<1$ 都有限。

若 $N=3,d=2$，把两根 $A$ 轴记为 $1,2$，补轴为 $3$。置
$$
     U_i=\alpha^{-1}D_{E_{ii}-(I-E_{ii})/2}(v)\quad (i=1,2),
       \qquad V_{j3}=\alpha^{-1}D_{E_{jj}-E_{33}}(v).
$$
对 $i\ne j$，$U_i$ 是第 $i$ 轴平方半径的递增函数，$V_{j3}$ 的条件偶矩随该半径递减。故仍按 FKG，
$$
              \mathbb E e^{u(U_i+V_{j3})}
                       \le\mathbb E e^{uU_i}\,\mathbb E e^{uV_{j3}}
                              \qquad(0\le u<1).
$$
此处先在有限图将 $e^{uU_i}$ 截到固定高度，乘 $V_{j3}^{2k}$，用 FKG 后以固定阶高矩通过格距极限。再放开截断并对双曲余弦求和。$U_i$ 的指数矩由第一行 $d=1$ 给出。两个 $U_i+V_{j3}$ 的平均矩阵为 $\operatorname{diag}(3/4,3/4,-3/2)$，对两项用 Cauchy 即得表中 $3/4$。

## 条件指数矩的转移

用帽表示给定第一块振幅 $r$，$\circ$ 表原场中心化。设
$$
       J=\alpha^{-1}D_{T_A}^\circ(v)-t X_f^\circ+\tfrac de s Z_f^\circ,
       \quad S=t(X_f-\widehat X_f),\qquad H=\widehat J.
$$
给定 $r$ 和第一块全部自旋的条件期望记为 $\mathcal P$。按[两块下的中心误差](../longitudinal/drop.md#原图的有界误差)，$J$ 在所有固定场强的格距极限均有 $B_0$ 的分布，且有限图上有 $\mathcal P J=H-S$。前者可用全部矩及[指数矩的确定性](../frequency/residual.md#从连通式到概率独立)识别。对每个 $0\le u<\lambda_*$，在任一联合格距极限中有
$$
       \mathbb E_{\rm lim} e^{u(H-S)}
                          \le\mathbb E e^{uB_0} .                    \tag{1}
$$
事实上先对增长至多一次的凸截线逼近 $e^{ux}$，在有限图中用条件 Jensen，通过极限后再单调放开即可。这里没有格点上未截断的张量指数上界。

设 $K_r[-u f]=\log\widehat{e^{-u S}}$。由 (1)，在原有场振幅律下
$$
     \lim_{M\to\infty}\ \sup_{t,s\ge1}\limsup_R
                   \Pr\{ K_r[-u f]>M\}=0.                           \tag{2}
$$
具体取 $A>0$，用连续截断 $0\le\chi_A\le1$ 在 $|H|\le A$ 为一、$|H|\ge A+1$ 为零。对固定 $t,s$，$\mathbb E[\chi_A(H)e^{u(H-S)}]$ 可按任意联合子列传到极限，因截后的权只需 $S$ 的实指数矩，而固定场强时原图磁窗的指数尾和条件 Jensen 给 $S$ 任意固定实剂量的一致指数矩。故所求概率的上极限至多
$$
          C/A^2+\exp(uA-M)\mathbb E e^{uB_0},
$$
首项来自 $H$ 的一致二阶矩。依次放大 $M,A$。在 $r^+$ 边缘同样成立，因其密度 $m_A(f;r)/t$ 在格距上极限有一致二阶界。这里取限顺序避免了把未经截断的格点张量指数当成一致可积。

## 实际换场

在 $A$ 角图把 $tf$ 换成 $t(f+g)$，其中
$$
     g=g_+-\lambda f,\qquad 0\le g_+\le C f,\qquad
                                   0\le\lambda<\lambda_* .
$$
当 $g_+=0$ 时任取 $t,s\to\infty$。有正部分时取 $s\ge t^\beta$，$\beta>0$ 固定。使用[有界逼近 (1)、(2)](decrease.md#结论)中的 $B,R,W,D_m$，有
$$
    \boxed{\begin{aligned}
       &\log R+W\longrightarrow0 \quad\text{依 }\mathbb M\text{ 测度},\\
       &\lim_{m\to\infty}\limsup_{t,s\to\infty}\limsup_R
                            \int|B R-D_m|\,d\mathbb M=0 .
    \end{aligned}}                                                   \tag{3}
$$
确实只须对每个 $0<\gamma<1/4$ 控制 $K_{r^+}[g]\le\min(t,s)^\gamma$ 的例外质量。纯减场用 (2)。一般情形取 $q>1$ 使 $q\lambda<\lambda_*$，用
$$
        K_r[g]\le q^{-1}K_r[-q\lambda f]
                     +(1-1/q)K_r[g_+/(1-1/q)] .
$$
第二项由[正方向次幂界 (3)](analytic.md#中心配分对数小于任意正幂)控制。于是原文余下的单侧比较直接适用。若 $A$ 为一维，正部分还可用[Ising 方差控制 (2)](../longitudinal/ising.md#真实参数下的均值)，同样无需场强的幂次关系。

特别在 $N=4$ 两块均为 XY 时可取任意固定 $0<cf\le f+g\le Cf$。这些结论不要求纯张量剩余项为零。
