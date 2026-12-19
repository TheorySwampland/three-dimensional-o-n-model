# 每点总强度趋零的面内全连接与平板压强

取三维最近邻铁磁 XY，按[平板](../large-charge/slab.md)在自由横截面上先送两端外的自由延伸至无穷，再送横截面趋于无穷。记面积为 $M$，$d_l,s_l$ 是距离 $l\ge2$ 的两固定面的剩余压强和相对角曲率除以面积的极限。

在每一个完整面 $A$ 上单独增添
$$
 \frac{\lambda}{2M}\left|\sum_{x\in A}s_x\right|^2,\qquad \lambda>0 .
$$
这是两两强度 $\lambda/M$ 的面内真实耦合加常数。新增耦合度至多为 $\lambda$。以 $d_l(\lambda)$ 表示两面均作此增强时的混合增压密度。这里没有外加场。以下用一个变量的面磁化率给出精确表达。

## 两个降函数

记 $P(h)$ 为一面加 $hX$ 的增压密度，$P_l(h,k)$ 为两面分别加 $hX,kX$ 的增压密度，均以无场原图为参照。对 $t>0$ 设
$$
 H(t)=P(\sqrt t),\qquad H_l(t)=\tfrac12P_l(\sqrt t,\sqrt t),
 \qquad C(t)=2H'(t),\qquad C_l(t)=2H_l'(t).
$$
$H,H_l$ 在正轴光滑、递增、凹，$C_l\ge C\ge0$，且二者都不超过 $1/\sqrt t$。确实，有限图上沿共同非负场方向的对数配分是非负线性项与 $\log(1+c t)$ 正和的极限，见[正场的单点谱表示](../lee/response.md#单点谱表示)。导数分别是单面及双面下每面的平均磁化除以 $2\sqrt t$。磁化比较来自 Ginibre。压强极限由[弱场面](../ising-ii/weak.md#不改层距的结论)给出，各个正轴紧区间上的导数也收敛。例如上述对数和的一次导数及固定阶导数均由在一个更小正点的压强一致控制，用局部一致紧性和极限唯一性即可。减去 $\sqrt t$ 单位的场贡献不参与这些定义。记 $C(0),C_l(0)$ 为右极限，允许无穷。

由共同场趋强时的固定端极限，
$$
 d_l=\int_0^\infty [C_l(t)-C(t)]\,dt .
$$
具体地，有限图上先积分至 $h^2$ 得两面均有 $h$ 的混合压强密度。由[同时软化](../embedding/soften.md#任意一组端点同时软化)逐端软化，差至多为 $C_*s_l/(1+h)$，其中有限图先用实际总曲率除以面积。第二面软化时的曲率由全固定时的曲率支配。取极限即可。

## 精确表达

有
$$
 \boxed{\quad d_l(\lambda)
 =\int_0^\infty
 \left[(C_l(t)-\lambda^{-1})_+-(C(t)-\lambda^{-1})_+\right]\,dt .
 \quad}                                                              \tag{1}
$$
因而 $d_l(\lambda)$ 只累计两条曲线之间高于 $\lambda^{-1}$ 的部分，随 $\lambda$ 不减且不超过 $d_l$。对相应较小部分有等式
$$
 d_l-d_l(\lambda)
 =\int_0^\infty
 \big[\min(C_l(t),\lambda^{-1})-\min(C(t),\lambda^{-1})\big]\,dt .
$$

证明对每一面用二维实高斯积分
$$
 e^{\lambda |S|^2/(2M)}
 =\frac{M}{2\pi\lambda}\int_{\mathbb R^2}
        e^{-M|z|^2/(2\lambda)+z\cdot S}\,d^2z .
$$
给定两个向量长度，方向相同时配分最大，可用场角的非负 Fourier 展开。对于非负 $h,k$，在两面之间反射 Cauchy 给
$$
 P_l(h,k)\le \tfrac12 P_l(h,h)+\tfrac12 P_l(k,k).
$$
确实固定截面的时间无限柱中，分子是两个带场首态向量与 $K^l$ 的配对，$K^l$ 正半定。单面向量的方向任意时，整体旋转不改变自配对。有限截面压强对各场向量是单位 Lipschitz，故正向标量压强收敛在紧集上一致，整个向量积分的上界可用各个对角值，取等点的小邻域给同样的下界。尾部由负二次型和至多线性的场增压控制。对固定截面先取时间极限时也可用相同的线性上界支配。因此
$$
 d_l(\lambda)=2\sup_{t\ge0}\left[H_l(t)-\frac t{2\lambda}\right]
               -2\sup_{t\ge0}\left[H(t)-\frac t{2\lambda}\right].
$$
两函数均凹且在零为零，分别积分导数的正部得到 (1)。同样的公式和正传递谱还给 $d_l(\lambda)$ 对整数 $l$ 不增且凸，因每个共同场的对角压强有此性质。

## 亚临界增强的起点

当 $\beta<\beta_\chi$ 时记
$$
 c_j=\tfrac12\sum_{y\in\mathbb Z^2}G_\beta(j,y).
$$
则
$$
 C(0)=c_0,\qquad C_l(0)=c_0+c_l,\qquad
 d_l(\lambda)>0\quad\Longleftrightarrow\quad\lambda(c_0+c_l)>1 .
$$
前两式的上界可由零场横向核支配后取极限。反向把面分成大方片，逐片只用该片内的场作为磁化下界，再在有限片送场强至零。片内二点平均极限等于面和，靠边比例趋零，双面用相对的两片即可。因 $c_l>0$，由 (1) 得最后一式。单面自身的相应增压密度要到 $\lambda c_0>1$ 才严格为正。有一段参数内单面没有面积级增压，两面合在一起却有。

## 与极大长度相配

令 $\beta_0<\beta<\beta_\chi$，$0<\beta_0$ 固定，$n$ 是 $x_j=j^2s_j$ 的整数极大点，$a_n=n s_n$。取 $v=a_n^\sigma$，$0<\sigma<1/2$。由[单面下界 (8)](dilute.md#极大长度附近的单面下界)，
$$
 C(v^2)\ge c v^{-2/5}
$$
对充分大的 $n$ 成立。这里 $v\ge c n^{-\sigma}$，所以 $v^{-2/5}\le C n^{1/4}$。取 $\lambda=A v^{2/5}$，$A$ 充分大，(1) 在 $0<t\le v^2$ 的积分与未截断时相同。故对 $n/2-1\le l\le n$ 有
$$
 0\le d_l-d_l(\lambda)\le d_l-[P_l(v,v)-2P(v)]
 \le C_*s_n a_n^{(1-2\sigma)/3}=o(s_n) .
$$
末步使用[弱场估计 (17)](../ising-ii/weak.md#只看趋零的场强)。在同一个 $\lambda\to0$ 处，压强差已保留至所需的相对精度。要排除 [无界极大值](../large-charge/force.md)仍需控制 (1) 在 $l=\lfloor n/2\rfloor,n$ 时的变化，不能只用 $C_l(t)\le t^{-1/2}$。
