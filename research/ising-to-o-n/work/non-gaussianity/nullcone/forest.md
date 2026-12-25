# 用标记之间的有效电阻控制两条桥的相遇

**研究推导，待复核。** 取[同图两桥的盒平均](../continuation/scales/ordinary.md#任意配对的盒平均)的访问指示 $I^a_i$、实际时间 $T^a_i$、未归一测度 $\Pi_2$ 和概率表 $\lambda$。以下将该页的 $(p!)^4$ 降为 $(p!)^2$，允许任意偏移配对、重复格点及一次测量中的重合。仍按普通磁二点单位，不需要 W。

## 有限图估计

先在有限零场铁磁单位球面图上取 $N\ge3$，令 $X_i=s_i^1$，$V_{ij}=\langle X_i X_j\rangle$，$f\ge0$，$V(f,f)=1$。四根 $X_f$ 腿指定一种配对，所得 $\Pi_2$ 的质量为 $\langle X_f^4\rangle/3$。令 $g>0$。在 $\lambda$ 的两边缘 $\lambda_1,\lambda_2$ 的支撑并集 $J$ 上要求
$$
     \sup_{i\in J} V(i,f)\le C_0\sqrt g,\qquad
     B=1+\sup_{i\in J}\sum_{j\in J}
           (\lambda_1(j)+\lambda_2(j))(V_{ij}/g)^2 .
$$
则对任意 $p\ge1$，
$$
 \boxed{\qquad
     \int\left(\sum_{i,j}\lambda_{ij}T_i^1T_j^2\right)^p d\Pi_2
          \le C^p(p!)^2\, g^{2p} B^{p-1}.
       \qquad}                                                       \tag{1}
$$
若图的度数和正边强有统一上界、正边强还有统一正下界，$T$ 可换为 $I$。常数允许依赖这些界、$C_0,N$。

## 有根森林

固定 $p$ 对位置 $x_a=(i_a,j_a)$，$1\le a\le p$。把每对位置当作一个编号顶点。对 $a\ne b$ 设
$$
    W_{ab}=g^{-1}\sum_{u\in x_a,\,v\in x_b} V_{uv},\qquad W_{aa}=0 .
$$
各对按两个槽求和，允许相同。加入顶点 $0$，以单位电导将它连到每个编号点，其余边电导为 $W_{ab}$。记 $D=I_p+\mathcal L_W$，其中 $\mathcal L_W$ 为加权图 Laplace 矩阵。取中心高斯向量 $Y$，协方差 $D^{-1}$，$Y_0=0$。记 $r_{ab}=\mathbb E_Y(Y_a-Y_b)^2$，即这张图上的有效电阻。由 $\mathbb E_Y(Y^{\mathsf T}DY)=p$ 及 $D\succeq I_p$，
$$
     \sum_{1\le a<b\le p} W_{ab}r_{ab}+\sum_a r_{a0}=p,\qquad r_{a0}\le1 .
$$
第一项遍历非零顶点间的边。对任意遍历所有非零编号恰一次的路径 $\pi$，有
$$
     \prod_{ab\in\pi}r_{ab}\ge(\det D)^{-1} .
                                                                    \tag{2}
$$
事实上将该路起点连向零，就得到全图一棵树。沿树将各点势换为与父点之差的线性变换，其行列式绝对值为一。协方差行列式为 $(\det D)^{-1}$，至多是对角元之积。根边给出的对角元至多一，删去即得 (2)。此论证允许路径使用零电导边。

## 用同一根零向量切一对位置

在前三个实轴中设
$$
      q(t)=(1+t^2,\ \mathrm i(1-t^2),\ 2\mathrm i t),\qquad
      q(t)^{\mathsf T}q(s)=2(t-s)^2 .
$$
这是一根闭锥方向。令 $q_a=q(Y_a)$，并取
$$
       F=X_f+g^{-1/2}\sum_{a=1}^p q_a\cdot(s_{i_a}+s_{j_a}),
           \qquad A=\tfrac12\langle F^2\rangle .
$$
对固定 $Y$，由[复零向量的单参数估计](../symmetric/exponential.md#给每种访问次序自己的边权)，$\langle e^F\rangle\le e^A$。同一编号内即使位置重合，两腿也无收缩。所有内积都非负，且
$$
    \mathbb E_Y A
       =\tfrac12+g^{-1/2}\sum_a (1+r_{a0})
                             [V(i_a,f)+V(j_a,f)]
                        +2\sum_{1\le a<b\le p} W_{ab}r_{ab}
       \le C p .                                                      \tag{3}
$$

把 $\int\prod_a T^1_{i_a}T^2_{j_a}\,d\Pi_2$ 分解为两条桥上各 $p$ 个编号切口按实际时间次序 $\pi,\sigma$ 的非负质量 $M_{\pi,\sigma}$。在磁指数中保留四枚 $X_f$ 和每一位置槽的两根 $q_a$ 腿，系数为 $g^{-2p}/[4!(2!)^{2p}]$。逐槽展开，即使槽的线性形式相同也可只取这个项。由[矩阵切口](../tensor/cut.md#原格点恒等式)指定原配对和两个槽各自所在的桥。内部收缩为 $2(Y_a-Y_b)^2$，端收缩为 $1+Y_a^2\ge1$，其它项亦非负。因此有
$$
       \sum_{\pi,\sigma} M_{\pi,\sigma}
                 \prod_{ab\in\pi}(Y_a-Y_b)^2
                 \prod_{ab\in\sigma}(Y_a-Y_b)^2
                  \le C^p g^{2p} e^A .                               \tag{4}
$$
这里同一格点允许不同的 $q_a$。[同点切口](../symmetric/shared.md#一处四荷给出确切接触质量)按编号读取，同一次停留 $t$ 上指定 $k$ 枚切口及其次序的体积为 $t^k/k!$。依次收缩矩阵就按所选次序取内积。对实际时间幂求和时所有编号次序已经相加，不再除以重数阶乘。

若左端非零，取对数并对 $Y$ 平均。由函数 $\log\sum_j a_j e^{z_j}$ 的凸性及
$\mathbb E_Y\log (Y_a-Y_b)^2=\log r_{ab}+\mathbb E\log Z^2$（$Z$ 标准正态），(3) 和 (4) 给出
$$
   \sum_{\pi,\sigma}M_{\pi,\sigma}
                 \prod_{ab\in\pi}r_{ab}\prod_{ab\in\sigma}r_{ab}
                     \le C^p g^{2p} .
$$
利用 (2) 两次，得到逐表界
$$
       \int\prod_a T^1_{i_a}T^2_{j_a}\,d\Pi_2
                       \le C^p g^{2p}(\det D)^2 .                     \tag{5}
$$
整个过程只用 $A$ 的均值。次序已在 (4) 中同时保留。

## 对位置表求和

矩阵树定理给 $\det D=\sum_{\mathcal T}\prod_{ab\in\mathcal T,\,a,b\ne0}W_{ab}$，其中 $\mathcal T$ 为 $0,\ldots,p$ 上的标号树。也可把 $D$ 写成删去第零列的关联矩阵的加权 Gram 矩阵，作 Cauchy–Binet 展开。含圈时子式为零，树上子式绝对值为一。树数至多 $(p+1)^p\le C^p p!$，因为每个非零顶点只需指定父点。

按 $\lambda^{\otimes p}$ 独立取各对 $x_a$。固定一棵树，从最深的叶子逐对积分。若父点为 $0$，权为一。否则每一步 $\int W_{ab}^2 d\lambda(x_b)\le C B$，因为平方至多是四项平方和的四倍。每棵树有至多 $p-1$ 条非根边。因此
$$
       \|\det D\|_{L^2(\lambda^{\otimes p})}
                     \le C^p p!\, B^{(p-1)/2} .
$$
代入 (5) 即得 (1)。对访问指示，按[给定完整访问集合后的停留估计](../continuation/scales/ordinary.md#去掉时间并对位置求和)，给定这两份集合，已访问点每次报告的 $-\log T$ 条件均值有统一上界。这个输入只用[有限图重数](../continuation/scales/surgery.md#删去同方向的两次穿越)和单位时间预算。对所需的 $2p$ 项之和用 Jensen，(5) 左边的时间换成访问指示只另付 $C^p$。

若换用 $q>2$ 且 $B_q=1+\sup_i\sum_j(\lambda_1(j)+\lambda_2(j))(V_{ij}/g)^q$，同样有 $\|\det D\|_q\le C^p p! B_q^{(p-1)/q}$。于是将展开表限在事件 $E$ 时，(1) 的 $B^{p-1}$ 可换为
$$
         B_q^{2(p-1)/q}\,\lambda^{\otimes p}(E)^{1-2/q} .
$$

## 临界格点上的应用

取[任意配对的盒平均](../continuation/scales/ordinary.md#任意配对的盒平均)的三维周期磁化率端点、有限分量及可积纪录。令 $g=g_R$，两边缘最大原子至多 $C_0 R^{-3}$。原文的普通增长和端窗界给出本页前提，且 $2<q<3/\rho$ 时 $B_q\le C_q$。它们先在热力学极限成立，固定 $R$ 时对充分大的偶周期盒也可用。因此 (1) 的右边为 $C^p(p!)^2g^{2p}$。若要求不同编号两对中有两个位置相距至多 $l$，$1\le l\le R$，按两边缘的原子上界，此事件的概率至多 $C p^2(l/R)^3$。可在上述费用中再乘 $(l/R)^\epsilon$，任取 $0<\epsilon<3-2\rho$，将 $q$ 取到充分接近 $3/\rho$ 即可。

具体地，沿用该文的 $Q=\Pi_2/(1-d)$、$S_h,S$、$\zeta=\min(1,b_R/g_R)$、$x=d+R^{-1}$、$P$。任意允许的盒宽都有
$$
             \|S_h\|_{L^p(Q)}\le C p^2\zeta^{-2},
                 \qquad \mathbb E_Q e^{c\zeta\sqrt{S_h}}\le C .
$$
故[原稀有事件 (4)](../continuation/scales/ordinary.md#单窗亏损给出的显式稀有事件)及其后的配分增益均可使用
$$
              \eta=\frac{\zeta^2}{(1+\log(1/\zeta))^2}.
$$
确实对原来按 $x$ 选出的 $h$ 及 $E=\{S_h-S>c\}$，仍有 $P(E)\le Cx^\xi$ 且 $c_0\le \mathbb E_Q[S_h\mathbf1_E]$。用上面的 $p$ 次范数并取 $p=2+\lceil\log(1/\zeta)\rceil$ 得 $Q(E)\gtrsim\eta$，其余按二值事件比较及密度下尾原样代入。这里没有得到 $\zeta$ 的正下界。
