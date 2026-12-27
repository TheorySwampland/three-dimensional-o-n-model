# 全部环形读数在真实步长上的切向内积

**真实坐标及函数分析推导，待复核。** 取[环形端点坐标](mellin.md)中可数的判别读数，允许再加 $X$。固定 $b>1$，$c=3\log b$。这里处理伸缩不动的端点，若仅知 $b$ 倍率不动，须留意带限平均可以消去非零周期谐波。

## 实测曲线

用正权重将全部 $Y_{R,j}$ 放入一个实 Hilbert 空间 $H=\ell^2$。写 $C_j$ 为第 $j$ 条读数的[全轴界](mellin.md#共同的复带)，可取 $w_j=2^{-j}/(1+C_j)$。记
$$
       U_i(u)=(w_j Y_{b^i,j}(u))_j,\qquad i\in\mathbb Z .
$$
由该文的原格公式，负指标也有定义。取实偶非负 Schwartz 函数 $\psi$，积分一，Fourier 支撑在 $[-1,1]$。例如用[实测试验的构造](../relative/filter.md#一份可直接取样的试验)。对固定 $0<\sigma c\le1/4$ 取
$$
 \begin{aligned}
       y_i&=(\sigma\psi(\sigma\,\cdot))* U_i,\qquad
       x_i=y_i(0),\qquad v_i=x_{i+1}-x_i,\\
       A_i(z)&=y_i(z)-x_i,\qquad
       K_i(z,w)=[A_i(z),A_i(w)] .
 \end{aligned}
$$
$z,w$ 的复值用整函数延拓，$[\ ,\ ]$ 为不取共轭的双线性内积。卷积只在**实的对数总强度**上做。先在固定正剂量测量一枚根的响应再作平均，不需要实际复剂量。$x_i$ 在 $H$ 的一个固定紧集中，因为尾项有共同平方上盖。

沿原格趋于任一伸缩固定场 $P$ 的子列，$x_i$ 趋于
$x(P)=(w_jY_{P,j}(0))_j$。确实对每个有界强度段用[磁聚点上的值](mellin.md#磁聚点上的值)，再去卷积尾和坐标尾。此时 $u\mapsto Y_{P,j}(u)$ 为常数。故 $x(P)$ 对全部伸缩固定磁场单射，不需要一个尺度选定不同的采样核。

令 $D$ 为算子 $DF(z)=F(z-c)-F(-c)$。则
$$
 \boxed{\quad
      v_i=A_i(-c),\qquad x_{i+1}=x_i+A_i(-c),\qquad
           A_{i+1}=D A_i,\qquad K_{i+1}=D_zD_w K_i .
       \quad}                                                       \tag{1}
$$
这是共同平移与实卷积交换的结果。特别对任一紧集中的固定目标 $S$，
$[A_{i+1}(\cdot),S]=D[A_i(\cdot),S]$。用 $x_i$ 自己作动目标时还要加上 $D_z K_i(z,-c)$。全体更新都是实际相邻步的等式。

## 单点步长控制整条曲线

取 $M>1$，定义
$$
       d_i=\|v_i\|,\qquad
       a_i=\sup_{l\in\mathbb Z}
                       (1+\sigma c|l-i|)^{-M}d_l.                 \tag{2}
$$
若所有步长都为零，下面的再现公式给每条 $y_i$ 为常数。其余情形 $a_i>0$。有
$$
 \boxed{\begin{aligned}
    \|y_i(z-c)-y_i(z)\|
              &\le C_M a_i(1+\sigma |z|)^M e^{2\sigma|\Im z|},\\
    \|A_i(z)\|
              &\le C_M a_i\,\frac{|z|}{c}
                               (1+\sigma |z|)^M e^{2\sigma|\Im z|},\\
    \|v_{i+l}-v_i\|&\le C_M a_i\sigma c |l|(1+\sigma c|l|)^M .
 \end{aligned}}                                                     \tag{3}
$$
常数不随 $\sigma,c$ 改变。故在实际步长的折扣峰上，没有低剂量段或相邻强度区间的未知倍数。

给出全部再现细节。记 $\Delta_i(z)=y_i(z-c)-y_i(z)$。它的 Fourier 支撑在 $[-\sigma,\sigma]$，且 $\Delta_i(-lc)=v_{i+l}$。取实 Schwartz 函数 $\chi$，其 Fourier 变换在 $[-1,1]$ 为一，支于 $[-2,2]$。则
$$
                  \Delta_i(z)=\sigma c
                             \sum_{l\in\mathbb Z}
                          \chi(\sigma(z+lc))\,v_{i+l}.               \tag{4}
$$
确实在实轴上，对原卷积核与平移差应用采样，把样本按步长 $c$ 周期化到 Fourier 空间。间距 $2\pi/c$ 的其它频带与 $[-2\sigma,2\sigma]$ 不交，保留项上乘数为一。也可直接在卷积积分内对两个 Schwartz 核的采样积用 Poisson 求和，因两核的频带和小于 $2\pi/c$，只余积分项。交换由有界原曲线与两核的快速衰减保证。故 (4) 在实轴成立，复轴由绝对局部一致收敛延拓。对 $k\ge0$ 固定，
$$
     |\chi^{(k)}(z)|\le C_{k,N} e^{2|\Im z|}(1+|z|)^{-N}
$$
由 Fourier 积分对整个复变量分部积分。代入 (2)，取 $N>M+2$ 即得第一式及 $\|\Delta_i'(z)\|$ 的多一个 $\sigma$ 的界，后者给第三式。

在同一频带上
$$
         \widehat{y_i'}(\xi)=\frac{\mathrm i\xi}{e^{-\mathrm i c\xi}-1}
                                          \widehat{\Delta_i}(\xi).
$$
在零点用连续值 $-1/c$。这是光滑乘数恒等式，乘回去等于 $\mathrm i\xi$，允许原曲线含常数。以
$\widehat\chi(\eta)\,\mathrm i c\sigma\eta/(e^{-\mathrm i c\sigma\eta}-1)$
代替 (4) 中的 $\widehat\chi$ 并除以 $c$，得到 $y_i'$ 的再现。新核各阶同一界一致，因为 $c\sigma\le1/4$。从零到 $z$ 沿线积分得 (3) 第二式。

## 不会消失的内积

任取 $i\to\infty$ 且 $d_i\ge\epsilon a_i$，$\epsilon>0$。设 $\mathcal S$ 为包含全部 $x_i$ 及全部固定目标 $x(P)$ 的上述紧集。沿共同子列，
$$
      \frac{K_i(z,w)}{a_i^2}\longrightarrow K(z,w),\qquad
      \frac{[A_i(z),S]}{a_i}\longrightarrow L(z,S),                  \tag{5}
$$
在 $z,w$ 的每个复紧集和全部 $S\in\mathcal S$ 上一致，包含任意固定阶复导数。且
$$
                      K(-c,-c)\ge\epsilon^2 .
$$
由 (3) 和紧性即可得到，目标变量的等度连续由 Cauchy 不等式。还可在整个复平面用比 (3) 稍大的权取范数收敛。具体地，$A$ 型变量用
$(1+|z|)^{-M-2}e^{-2\sigma|\Im z|}$ 乘后取上确界，$K$ 型用两份这样的权。由 (3) 先截到大复圆盘，外部统一小即可。平移减常数算子在这些全纯空间上有界，(1) 的内积更新是连续线性的。在上述归一族上相对紧，但没有断言该算子在整个空间紧。

(1) 取正负固定步时，使用共同分母 $a_i$，可得所有真实归一割线的混合内积。逆向为 $D^{-1}F(z)=F(z+c)-F(c)$，作用在 $F(0)=0$ 的空间。例如
$$
  \frac{[v_{i+l},v_{i+k}]}{a_i^2}
    \longrightarrow (D_z^l D_w^k K)(-c,-c),\qquad
  \frac{[v_{i+l},S]}{a_i}
    \longrightarrow (D_z^l L)(-c,S).
$$
若只能采用有限个读数，则利用 (3) 直接得到 $A_i/a_i$ 在原坐标中的非零强切向。

## 共同的等距实现

对无限多个读数，(5) 可以实现为一个共同实 Hilbert 空间中的实际强收敛，同时保持所有目标的位置。精确地说，可能须把 $H$ 等距嵌入一个更大的可分实 Hilbert 空间 $\widetilde H$。有一列线性等距映射 $I_i:H\to\widetilde H$ 使
$$
          \sup_{S\in\mathcal S}\|I_i S-S\|\to0,\qquad
                 I_i A_i(z)/a_i\longrightarrow A(z),
                 \quad [A(z),A(w)]=K(z,w),                        \tag{6}
$$
强收敛在 (5) 所用的加权范数内成立。右边 $\|A(-c)\|\ge\epsilon$。

取 $H$ 的一组可数稠密向量和有理 $z$ 处的 $A_i(z)/a_i$，先取共同子列使所有内积收敛。极限矩阵半正定，给形式有限线性组合定义内积、商掉零范数再完备化。它含有原 $H$ 的一份固定等距副本。再加无穷维可分直和使余维无穷。对前 $n$ 个向量组，原内积矩阵的非负平方根趋于极限矩阵的非负平方根。以各平方根的列为该组的等距模型，把极限模型放到刚才的极限向量上，在补空间中扩张；用同一个嵌入放置原模型。于是有从原 $H$ 到 $\widetilde H$ 的等距映射，前 $n$ 枚都渐近到相应极限。取 $n$ 足够慢增加。对目标用紧性得一致收敛。对实轴上的 $A_i$ 用导数界得到局部一致收敛。复轴上可对两项之差取每一单位向量的配对，在有共同上界的圆盘内以实线段作内部边界用两常数定理，再对单位向量取上确界，得强的局部一致收敛。最后用 (3) 去尾。

## 保留与缺口

(5) 保留[两槽比较](../relative/chord.md)和[平均功](../relative/average.md)需要的实际位移内积及目标差配对。归一切向的全部实测能量均可读出，即使它在每个预先固定的读数上消失。后一种情况下，(6) 中的非零部分可以与原 $H$ 全部正交。故若要对指定磁场坐标逐项微分，仍需证明真实峰的方向不这样逸出。这里也没有证明短距离互易、慢漂移消失，或把带限处理前的任意割线以同一速度恢复。
