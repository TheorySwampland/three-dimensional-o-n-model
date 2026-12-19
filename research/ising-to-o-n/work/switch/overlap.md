# 任意有限分量的双层压力及其延拓

两个独立铁磁球面系统用对应点的点积相连。对所有固定的 $2\le N<\infty$，本页给出一个只依赖单层二点平方和的小参数指数矩界。若有非零的高斯场候选且二点核强 $L^2$ 收敛，则该界能逐步延伸到整个高斯临界参数以内。对 $N=1,2,3,4$，没有高斯候选时也有更强的[逐图比较](../loop/overlap.md)及[点积 Wick 上界](../dimer-hit/vector.md)。本页不对一般 $N$ 假设任意阶格点 Wick 上界。

## 有限图的微分

设 $Y_i=b_i s_i$，$b_i>0$，$s_i$ 为单位球面自旋，取有限窗口。令 $A_{ij}=\mathbb E Y_i^1Y_j^1$ 为单分量协方差，$B=\operatorname{tr}A^2$。取独立副本 $Y'$，设
$$
W=\sum_i Y_i\cdot Y_i',\qquad n(t)=\mathbb E e^{tW},\qquad t\ge0 .
$$
在按 $e^{tW}$ 倾斜的系统上，用 $K$ 记两层合并后单分量的协方差，指标只取两层中的观测窗。$H$ 是交换两层的置换矩阵，$h=\operatorname{tr}(KH)$，$F=\|K\|_{\rm HS}$，$L=KHK$。协方差矩阵逐项非负，$(\log n)'=Nh/2$。记 $\bar a$ 为 $a$ 的交换位置。以下常数可依赖 $N$。

**局部估计。** 逐项成立
$$
\boxed{\qquad |K'_{ij}|\le C_N\big(L_{ij}+\sqrt{h K_{ij} L_{ij}}\big).\qquad}\tag{1}
$$
事实上固定一条竖边 $a,\bar a$，沿用[四点刚性](../dimer-hit/rigidity.md)的双线性配对记号，将读数中的每条腿乘上它的权。对这条边的贡献是
$$
2K_{ia}K_{j\bar a}+(N-2)U(ia|j\bar a)-N D(ia;j\bar a)
$$
在 $a,\bar a$ 两种顺序上的平均，见[增边微分](../dimer-hit/thermal.md#局部界)。两个 $U$ 项的和正是 $D(ij;a\bar a)$，由[四腿半正定比较](../continuity/cut.md#两个交叉配对)有
$$
\begin{aligned}
|D(ij;a\bar a)|&\le 2\sqrt{K_{ia} K_{i\bar a} K_{ja} K_{j\bar a}},\\
|D(ia;j\bar a)|&\le 2\sqrt{K_{ij} K_{i\bar a} K_{aj} K_{a\bar a}} .
\end{aligned}
$$
第一行由两种顺序的乘积之和控制，第二行先提出 $\sqrt{K_{ij}}$，再对 $a$ 求和用 Cauchy–Schwarz 即得 (1)。同一证明也直接来自把同向四矩写作三种 $W$ 之和。

**微分界。** 由 $\|L\|_{\rm HS}\le F^2$ 及 Cauchy–Schwarz，
$$
\begin{aligned}
\|K'\|_{\rm HS}&\le C_N(F^2+\sqrt h\, F^{3/2}),\\
|h'|&\le C_N(F^2+hF).
\end{aligned}
$$
第二式用 $\sum_i L_{i\bar i}=\operatorname{tr}(KHKH)\le F^2$。因此 $R=F+h$ 满足
$$
|R'|\le C_N R^2,\qquad
R(t)\le\frac{R(t_0)}{1-C_N(t-t_0)R(t_0)}
\tag{2}
$$
于 $t\ge t_0$ 且分母正的范围。固定有限窗口下，可先在两个有限自由图上做，随后把 $K$ 及固定阶导数传到单层局部极限。在 $t_0=0$，$R(0)=\sqrt{2B}$，所以
$$
\log n(t)\le C'_N t^2 B,\qquad 0\le t\le c_N/\sqrt B.
\tag{3}
$$
这里先由 (2) 得 $R\le 2\sqrt{2B}$，再用 $h(0)=0$ 及 $h'$ 的界积分。负 $t$ 由反转一层得到。

## 高斯候选下到首个极点

考虑一列窗口及权重。将空间单位坐标等距嵌入一个固定有界区域的 $L^2$，格胞指标各除以格胞体积平方根。假设

* 单分量算子 $A$ 在 Hilbert–Schmidt 范数下趋于非零算子 $A_\infty$。
* $Y$ 对任意固定有限组 $L^2$ 测试的联合分布趋于中心高斯，颜色独立，协方差 $A_\infty$。若原来只确定了光滑磁窗，算子范数上界允许用二次均值逼近。

写 $\lambda=\|A_\infty\|_{\rm op}>0$，$\lambda_j$ 为其非负特征值。则沿该列有
$$
\boxed{\qquad
n(t)\ \longrightarrow\ \prod_j(1-t^2\lambda_j^2)^{-N/2},
\qquad |t|<1/\lambda .
\qquad}\tag{4}
$$
区间内部有任意阶导数收敛。$|t|\ge1/\lambda$ 时 $n(t)\to\infty$。

**重叠的收敛。** 先取任意固定个数的独立层。任意两层的不同副本重叠 $W_{ab}=Y^{(a)}\cdot Y^{(b)}$ 与所有固定线性测试联合收敛。事实上先在固定有限维空间投影，随后取极限。对补投影 $D$，未保留项二阶矩为 $N\operatorname{tr}((DAD)^2)$，故误差一致消失。若投影的函数不在格胞空间中，用格胞平均压缩该投影即可，亦可直接用嵌入后的随机函数计算。高斯端的重叠是 $\sum_{j,\alpha}\lambda_j Z_{j\alpha} Z'_{j\alpha}$，其中两族独立标准高斯。其指数矩就是 (4) 右端，超过闭阈值后不再有限。截断给后一个发散结论。

**延伸指数矩。** 由 (3) 已有统一的小区间。若在 $[0,s]$ 上有统一指数矩上界，则对任意 $0\le t<s$ 可在联合弱收敛中带入 $e^{tW_{12}}$ 及任意固定次数的重叠多项式。取四层时还可带入 $e^{t(W_{12}+W_{34})}$，因为两对独立。两种说法都由 Hölder 与 (3) 对每一对给出的全部固定阶矩上界得到。特别地
$$
h(t)=\frac{2\mathbb E[W_{12}e^{tW_{12}}]}{N n(t)},\qquad
F(t)^2=\frac{\mathbb E[(W_{13}+W_{24})^2 e^{t(W_{12}+W_{34})}]}{N n(t)^2} .
$$
后一式由两个独立倾斜系统的一次协方差收缩得到。于是两量在 $t<s$ 时均趋于高斯端的读数。在每个 $[0,T]$、$T<1/\lambda$ 上，高斯端的 $R$ 一致有界。具体地，和、差两方向协方差特征值为 $\lambda_j/(1\mp t\lambda_j)$，且 $h=2t\sum_j\lambda_j^2/(1-t^2\lambda_j^2)$，两种表达中所需级数均在该紧区间收敛。

若统一指数矩区间的正上确界 $s_*$ 小于 $1/\lambda$，选 $s_*<T<1/\lambda$。从 $t_0<s_*$ 足够接近 $s_*$ 开始，前段收敛使格点 $R(t_0)$ 最终至多为高斯端在 $[0,T]$ 上界加一。(2) 因而能将 $R$ 的有界性延续固定正长度，超过 $s_*$，积分 $h$ 即与定义矛盾。有限多个例外窗口的指数矩始终有限。这证明 (4) 的整个开区间和区间内的导数收敛。

上述方法没有把一般 $N$ 的上界无条件推进至 $1/\|A\|_{\rm op}$。其延拓使用高斯候选来识别倾斜的平方和，因而仅是反证路线的一个输入。
