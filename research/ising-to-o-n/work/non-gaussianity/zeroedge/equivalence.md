# 任意边、无场二价点和首根前的虚场响应

**研究推导，待复核。** 本页证明三个全称命题等价，没有假设它们成立。有限自由铁磁 XY，$s_x=(X_x,Y_x)$ 是单位圆自旋，$z_x=X_x+\mathrm iY_x$，权为 $\exp\sum_{x<y}J_{xy}s_x\cdot s_y$。$J\ge0$，磁窗 $f\ge0$ 非零，允许零分量。以零场期望记
$$
 F(t)=\langle e^{\mathrm i t \sum f_x X_x}\rangle,\qquad
 A_x(t)=-\mathrm i\langle z_x e^{\mathrm i t \sum f_y X_y}\rangle,\qquad
 H_{xy}(t)=\langle z_x\bar z_y e^{\mathrm i t \sum f_w X_w}\rangle.
$$
镜映给这三者皆实，$H_{xy}=H_{yx}$。设首正零点为 $\lambda$。连通图上[单性及场坐标运动](../../dimer-color/diagram/zero.md)给 $F'(\lambda)<0,\ A_x(\lambda)>0$，且
$$
 \partial_{J_{xy}}\lambda=-H_{xy}(\lambda)/F'(\lambda).
                                                                  \tag{1}
$$
无场归一化的导数在根上乘零。可先证明连通图的比较，再加趋零的正边逼近一般图；首根收敛由紧集整函数收敛和实根性给出。严格正窗与允许零分量的全称比较同样等价。

## 等价命题

以下命题中的量词都是任意有限图、$J$ 及 $f$。

1. 增大任意单边时 $\lambda$ 不增。
2. 在一组半径 $p_x\in[0,1]$ 下用 $p_x p_y J_{xy}$ 与 $p_x f_x$ 代替耦合和磁窗。增大任意单个半径时 $\lambda$ 不增。只在变化的点无磁场且恰有两个邻点、两条边等强的情形要求此比较已经足够。
3. 固定 $0<t<\lambda$。每个 $x$ 的实数 $A_x(t)/F(t)$ 随任意一边耦合不减，比较限于沿途首根均大于 $t$ 的区间。

**一与二。** 第一项结合逐点场单调给第二项。反向在已有的任意两个不同点 $x,y$ 外，添加无场点 $o$，两条边 $ox,oy$ 同乘 $\epsilon$。积分掉 $o$，原图权重乘上
$$
 I_0(\epsilon |s_x+s_y|)
   = 1+\frac{\epsilon^2}2(1+s_x\cdot s_y)+O(\epsilon^4).
$$
在原图连通时，首根移动为 $(\epsilon^2/2)\partial_{J_{xy}}\lambda+O(\epsilon^4)$，因此第二项的限制版推出 (1) 右端非正。只要扩充后的图类别不受限，这一步允许 $xy$ 本来就有正耦合。

**一推三。** 取 $j$ 为 $J_0$ 的首正根，添加一枚与 $x$ 以边强 $\epsilon$ 相连的新点，窗系数为 $j/t$。在 $\epsilon=0$ 时扩图首根恰在 $t$，且为单根。在频率 $u$ 处按 $\epsilon$ 展开，略去与 $u$ 无关的正因子，得到
$$
     J_0(ju/t)F(u)-\epsilon J_1(ju/t)A_x(u)+O(\epsilon^2).
$$
故扩图的首根为
$$
             t-\epsilon \frac t j\frac{A_x(t)}{F(t)}
               +O(\epsilon^2).                                      \tag{2}
$$
对所比较的两个原图用第一项，再令 $\epsilon\downarrow0$。事实上只需两端首根均大于 $t$。与[在高斯标记旁接小根](../../dimer-hit/leaf.md)相似，这里小根来自独立圆自旋，测试量是实际点场响应。

**三推一。** 取连通原图，沿一边变化。若某处 $\lambda'>0$，则在该处
$$
 \frac{A_x(t)}{F(t)}
       =\frac{c_x}{\lambda-t}+O(1),\qquad
 c_x=-A_x(\lambda)/F'(\lambda)>0.
$$
余项在耦合与 $t$ 的联合邻域解析，故固定 $t$ 的边导数当 $t\uparrow\lambda$ 时首项是 $-c_x\lambda'/(\lambda-t)^2$，与第三项冲突。

## 对随机削弱的用途

假定第一项成立。一列有限图上若对所取磁窗有 $V=\langle(\sum f_xX_x)^2\rangle=O(1)$ 且负四阶累积量趋零，则在第二项的任意削弱下也一致如此。的确按[零点乘积](../../dimer-color/diagram/zero.md#逐根响应)，
$$
 -\kappa_4=12\sum_a\lambda_a^{-4},\qquad
 12\lambda^{-4}\le -\kappa_4\le 6 V\lambda^{-2}.
$$
削弱图上 $V$ 不增由 Ginibre 给出，全窗为零时直接读四阶累积量为零。故原图 $\lambda\to\infty$ 足够。若另知[同一随机图上平均](../interior/damping.md)的二、四阶矩相差 Wick 值 $o(1)$，则该图的随机 $V$ 有方差 $o(1)$，因为平均后的四阶累积量等于条件四阶累积量的平均加 $3\operatorname{Var}V$。

这里的桥接没有给出第一项的证明。二价点论证使用可任意添点的图类，不能由此反推固定三维格上临界图的特殊削弱一样困难。Ising 的单边结论见 [Camia、Jiang、Newman 的 Theorem 2](https://arxiv.org/abs/2207.12247) 和[更正证明](https://arxiv.org/pdf/2611.09151#page=1)，其中的连通分量删去公式尚未迁移至上述圆自旋。
