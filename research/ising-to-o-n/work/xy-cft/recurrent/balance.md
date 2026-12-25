# 复返场与圆盘平衡的共同取列

**研究推导，待复核。** 固定 $\beta_\chi$ 的三维零场自由 XY，不识别别的临界温度。以下使用[热迹条件](../../ising-ii/thermal.md)，此条件在该温度尚未证明。给出一个把[磁场复返](../../non-gaussianity/recurrence/window.md)接到 [Ising II 的平衡选取](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/e60b95c7253eac7b63706e7ea85914555057/research/unique-cft-lean/output/UniqueCFT/Model/Balance.lean)上的三择一。它只需两个非负读数的累计界及圆盘余项正部的平均界，容许条带和接触在个别半径上无界。把局部熵传到连续场、并由平衡推出固定性仍有额外输入。

## 两个读数

用[圆周扫掠](../../ising-ii/sweep.md)的平面平方根态、平均圆盘熵 $D$、方向平均的条带率 $\bar\sigma(w)$ 及宽度极限 $\bar\sigma$。写 $r=e^t$，
$$
 h(t)=D(r)/\pi-\bar\sigma r,\qquad
 x(t)=r[\bar\sigma-\bar\sigma(2r)],\qquad
 y(t)=r[D'(r)/\pi-\bar\sigma(2r)].
$$
两者非负，$h'=y-x$。对 $a>0$ 写 $P_a(t)=a e^{-a|t|}/2$，下标表示在整条实轴上与 $P_a$ 卷积。固定 $0<b<a<1/2$。令 $L=\log 2$。还可放入任意非负局部可积量 $k(t)$，假设 $k$ 在负半轴有界，在正半轴满足 $\int_0^T k(t)\,dt\le C(1+T)$。例如取 $[jL,(j+1)L)$ 上的 $U_{2^j}$，$j\ge0$，其中 $U$ 见[窄方环与圆环](../entropy/annulus.md)。定义

$$
 Z(t)=1+(x+y+k)_b(t),\qquad
 d(t)=y_a(t)-x_a(t).
$$

三择一如下，至少一项成立。

1. 有 $t_i\to\infty$，$Z(t_i)$ 有界，$\limsup_i d(t_i)<0$。
2. 有 $t_i\to\infty$，$Z(t_i)\to\infty$，$\limsup_i d(t_i)/Z(t_i)<0$。
3. 存在一列整数 $j_i\to\infty$，$Z(j_i L)$ 有界，在每个固定紧 $u$ 区间上
   $$
       d(j_i L+u)\to0\qquad\text{一致}.                              \tag{1}
   $$
   同一列格距 $2^{-j_i}$ 的[盒单位磁场](../../non-gaussianity/selection/return.md)收敛到非高斯场 $\Phi$，该场在伸缩后按二点质量重新归一，有两个方向正下密度的返回，二点盒质量在两端均为 $t^{p+o(1)}$，$1<p<2$。磁场、全部矩及两个平滑熵读数的局部平移轮廓可以同时复返。

特别地，只要所有序列有 $\liminf_{t\to\infty}d(t)/Z(t)\ge0$，就有第三项。第二项描述的是**负差**在高峰上的逃逸，只要求排除在高峰处与 $Z$ 同阶的负差。单独排除 $x$ 或 $y$ 的全部高峰是更强的要求。第三项给出平衡，尚未从这里得到精确伸缩律。

## 截断对数时间

由[阶梯平移](../entropy/stair.md)和[扫掠正部界](../../ising-ii/sweep.md)，
$$
 \int_0^T (x+y+h_++k)\,dt\le C(1+T),\qquad |h(t)|\le C(1+|t|).
                                                                      \tag{2}
$$
负时间的 $x,y,h$ 有界，使用单点熵乘面积及切点公式即可。对 $p=x+y+h_++k$，逐段交换积分或用指数尾求和，多一个固定的卷积也有 $\int_0^T p_b\le C_b(1+T)$。因为
$$
   e^{-b|u|}Z(t)\le Z(t+u)\le e^{b|u|} Z(t),                            \tag{3}
$$
每个整格点 $jL$ 的值被相邻整段的积分乘常数支配。因此 $Z(jL)$ 的前缀均值一致有界，$(h_+)_a(jL)$ 同样成立。给定任何趋于无穷的整数前缀 $N$，可把末端缩短至 $N'=N-O(\sqrt N)$，使 $(h_+)_a(N'L)=O(\sqrt N)$。这不改变任一**有界**观测的前缀极限。由 (2) 的导数积分和指数尾，
$$
 \frac{1}{N'L}\int_0^{N'L} d(t)\,dt
       =\frac{h_a(N'L)-h_a(0)}{N'L}\le o(1).                         \tag{4}
$$
未对任意原末端直接使用 (4)。

若前两项均不成立，则 $d_-(t)/Z(t)\to0$。由 (2) 和 (4)，
$$
       \frac1{N'L}\int_0^{N'L}|d(t)|\,dt\longrightarrow0.            \tag{5}
$$
在这个步骤，只用负差上界，其余一切高峰也被同一有号积分消去。

## 同一个平移表

在[全部前缀的平稳磁场表](../../non-gaussianity/recurrence/window.md)的每个指标 $j$ 上附加 $Z(jL)$ 及 $x_a(jL+\cdot),y_a(jL+\cdot), Z(jL+\cdot)$。系数可用 $v\mapsto v/(1+v)$ 紧化，函数在每个有限区间上一致 Lipschitz，因指数卷积的对数变化率有界，零函数另行保留。所有坐标在一份紧度量表中。任取前缀平移经验极限，因 $Z(jL)$ 的均值有界，几乎处处 $Z(0)$ 有限，(3) 使全部轮廓有限。紧化不影响此处的局部一致拓扑。

按前节缩短末端不改变这份经验极限。由 (5)，$\int_0^L\min(1,|d(jL+u)|)\,du$ 的经验均值趋零。这一读数在所有有限轮廓处连续，故极限几乎处处 $x_a=y_a$ 于 $[0,L]$。利用平移不变性和连续性得整个实轴相等。特别地，(1) 的结论适用于任意有限轮廓的支撑点。

由[严格指数与全前缀下界](../../non-gaussianity/recurrence/window.md#全部前缀上的频率与每个固定长度的过去窗口)，存在与经验极限无关的 $c_0>0$，有
$$
     \nu\{\Phi\text{ 非高斯},\ 1+c_0\le p<2\}\ge c_0 .
$$
这里 $p$ 为二进对数增长量的两向遍历平均，附加更多平移坐标不改变给定样本上的平均。选 $C_0$ 使 $Z(0)>C_0$ 的概率至多为 $c_0/2$。在余下正概率事件上取一个双向遍历的支撑点，按[复返表的论证](../../non-gaussianity/selection/return.md#用磁场律作为表中坐标)同时返回磁场和熵坐标的各个基邻域。用原格点的平移逼近此点即得第三项。

还有一个直接的频率版本。固定 $A<\infty$、$\epsilon>0$ 和一个非零非负光滑体磁窗。存在 $C_1,\delta>0$，使满足
$$
 Z(jL)\le C_1,\qquad \sup_{|u|\le A}|d(jL+u)|<\epsilon,\qquad
 -\kappa_4(\text{同一盒单位的该磁窗})>\delta
$$
的指标有严格正下密度。否则取 $C_1>2C_0$，沿门槛 $\delta\downarrow0$ 的反例前缀抽经验极限。上述有限轮廓上的严格条件为开条件，非高斯场的该窗严格亏损，固定一个充分小正门槛就与开集下极限矛盾。按[同一前缀的回看选择](../../non-gaussianity/recurrence/window.md#向后始终超过给定斜率)，还可要求任一预定长度的向内各段都有超过一次的增长，取 $C_1$ 充分大、$\delta$ 可依赖长度。

## 平衡给出整条原始读数

沿第三项再抽一列。将 $x,y$ 的平移看作局部有限测度，由 $Z(j_i L)$ 有界和 $b<a$，有
$$
   \int_{|u|>M} e^{-a|u|}
      (x+y)(j_i L+u)du\le C e^{-(a-b)M}.
$$
故任何共同的局部弱极限 $X,Y$ 满足 $P_a*(X-Y)=0$。用 $1-a^{-2}\partial_u^2$ 作用即得 $X=Y$。此外 $x(t)=e^t f(e^t)$ 中 $f(r)=\bar\sigma-\bar\sigma(2r)$ 非负、递减且凸。递减性及每个紧区间上的积分界给紧区间上的一致上界，再以凸性控制内区间上的 Lipschitz 常数。故 $X$ 有连续密度，$Y$ 没有原子。由 $h'=y-x$，
$$
 \sup_{|u|\le A}|h(j_iL+u)-h(j_i L)|\longrightarrow0                \tag{6}
$$
对每个有限 $A$ 都成立，因为非负测度对无原子极限的区间积分收敛在紧区间内一致。这里没有把 $h(j_iL)$ 的绝对值假定为有界。

## 可以替换的前提

若已在所有有限轮廓上证明 $y_a(0)\ge x_a(0)$，第一项即不可能。在此情形下，以下任一前提可代替逐点排除第二项，仍得到第三项和 (6)。

* 在某列末端满足 (4) 的前缀上，$d_-$ 一致可积，即 $\lim_{M\to\infty}\limsup_T T^{-1}\int_0^T d_-\mathbf1_{d_->M}\,dt=0$。在 $Z\le B$ 部分负差趋零，在 $Z>B$ 部分先按一致可积性截断负差，再用 (2) 使比例趋零。
* 有某列经验极限在零号位置的 $h_a$ 也有限。这里把 $h_a$ 以扩充实轴紧化后加入表。由 $h_a'=d$ 和 (3)，有限性是平移不变事件。在这个事件内，$h_a$ 沿每条极限轨道不减，平稳性使它几乎处处恒定。若有限性只对部分样本成立，则还须与非高斯且 $1<p<2$ 的事件有正概率交集。这个方法完全不用负差的一致可积性。

[Ising II 的累计比较](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/e60b95c7253eac7b63706e7ea85914555057/research/unique-cft-lean/output/UniqueCFT/Selection/Loop/Balance.lean)由逐点的圆盘余项上界和条带率界得出。此处累计尺度的选择使用了一个接触项的符号及两向指数表。它还没有把格点熵极限识别为磁场代数的熵，也没有证明所需的逆比较。
