# 从一个正弦模的方差到带限电流的指数矩

取三维最近邻铁磁 XY 模型，固定 $0<\beta<\infty$。在边长 $n\ge4$ 的周期立方体上取零场 Fourier 整数流，$I_a(x)$ 为从 $x$ 到 $x+e_a$ 的净流。记

$$
b_n(x)=\sin\frac{2\pi(x+1/2)}n,\qquad
J_n=\frac1n\sum_{t,x,y} I_1(t,x,y)b_n(x)b_n(y).
$$

这是[横向正弦判据](../../continuity/wave.md)的波形。以下定理把该判据的一个小指数换成二阶矩。其在临界点所需的方差上界尚未证明。

## 结论

假设只在二进边长上有

$$
V=\sup_{j\ge2}\operatorname{Var}J_{2^j}<\infty.                            \tag{1}
$$

则对于全部整数 $n\ge4$，

$$
\sup_n\mathbb E e^{sJ_n}<\infty\qquad(s\in\mathbb R).
$$

更一般地，每个方向 $a$ 的实边场 $F_a$ 在任一固定 $x_a$ 的层上，都是两横坐标上次数各至多 $k$ 的 $n$ 周期三角多项式的格点限制。允许不同的层用不同多项式。设各多项式的连续上确界范数至多 $S$。则

$$
\boxed{\qquad
\log\mathbb E\exp\left(\frac1n\sum_{a,x}F_a(x) I_a(x)\right)
\le C(1+k+S)^3\qquad (0\le S\le n).
\qquad}                                                                  \tag{2}
$$

常数只依赖 $\beta,V$。特别地，固定任一有限频率波形时所有固定参数的指数矩一致有界，因小于 $S$ 的有限多个格子可单独计算。证明使用[同号双盖](../../embedding/cover.md)给出的压强界，以及下文的带限比较。仅需固定端柱体曲率时，(1) 已经足够，这一点在下面第一步中直接给出。

## 零偏移压强

记 $M_n(s)=\mathbb E e^{sJ_n}$，$p_n=n^{-3}\log Z_n(0)$，$W_n$ 为沿时间方向的绕数。在偶数立方体上，[横向反射](../../continuity/wave.md#横向反射)取两个横向倍数均为一给出

$$
\mathbb E e^{s c_n^2 W_n}\le M_n(s),\qquad
c_n=n^{-1}\sum_x |b_n(x)|\ge 1/2.
$$

在零点比较二阶项，得到 $\operatorname{Var}W_n\le16\operatorname{Var}J_n$。因此由[立方方差到热迹](../../embedding/cover.md#从立方方差到热迹)可取 $C_0<\infty$ 使

$$
0\le p_m-p_\infty\le C_0/m^3\qquad(m\ge4).
\tag{3}
$$

同一[双盖定理](../../embedding/cover.md)已给出固定端曲率一致有界。这里取 (3) 推出对非恒定波形的定量结论。

## 半波贴片

先只考虑时间边的偏移。在时间长度 $m$、两横向长度 $n$ 的环面上，记 $\mathcal Z_{m;n,n}(A)$ 为在每条时间边的 Fourier 权中乘 $e^{A(x,y) I_1(t,x,y)}$ 的未归一化配分函数，$A$ 不随时间变。设 $m\ge4$ 为偶数且

$$
n/m\ge128(1+k).
$$

将每个横向长度 $n$ 的圆周切成 $q=\lfloor n/\ell\rfloor$ 个长度 $\ell=m/2$ 的连续整段和长度 $r=n-q\ell$ 的余段。切分可整体平移。令

$$
h(d)=b_m(d)\quad(0\le d<\ell),\qquad
d_* = \frac qn\sum_{d=0}^{\ell-1} h(d)\ge\frac38 .
$$

最后不等式用 $q\ell/n\ge3/4$、$h\ge h^2$ 及半波的平方平均为 $1/2$。

**贴片表示。** 任意满足前述带限条件且连续范数至多 $S$ 的 $F(x,y)$，均可写成下列格点数组的凸组合。两横向独立切分，在第 $i,j$ 对整段的起点 $u_i,v_j$ 处取系数 $c_{ij}$，数组值为

$$
c_{ij} h(x-u_i)h(y-v_j),\qquad |c_{ij}|\le16S,                            \tag{4}
$$

任意一坐标在余段时取零。段内坐标按圆周正方向计算。

事实上，记 $p_d=h(d)/\sum h$，$d_0=(\ell-1)/2$，在连续的带限空间上定义平移平均算子

$$
(T H)(x,y)=\sum_{d,e}p_dp_e H(x+d_0-d,y+d_0-e).
$$

单方向导数的范数至多 $45(k/n)\|H\|_\infty$。可对单变量 Laurent 多项式乘 $z^k$ 得到次数至多 $2k$ 的多项式。单位圆内其模至多 $\|H\|_\infty$，外部至多 $|z|^{2k}\|H\|_\infty$。$k>0$ 时在单位圆上的点取半径 $1/(2k)$ 用 Cauchy 估计，换回 $z=e^{2\pi i x/n}$ 并扣回乘子即可。$k=0$ 时导数为零。因此 $\|T-1\|\le45 k\ell/n<1/2$。令 $H=T^{-1}F$，连续范数至多 $2S$。在每个整段对取 $c_{ij}=d_*^{-2} H(u_i+d_0,v_j+d_0)$，满足 (4)。把两个切分分别作独立均匀整格平移，任一固定位置以概率 $q/n$ 落在每个指定段内坐标 $d$。故数组的平均恰为 $T H=F$。

## 尺度比较

对任意上述 $F$，若 $16 S m/n\le s$，则

$$
\mathcal Z_{m;n,n}(F/n)
\le [ Z_m(0) M_m(s)]^{(n/m)^2}.                                           \tag{5}
$$

按 Fourier 正权，对数配分函数对实幅度凸，故只需验证一种 (4) 数组。沿 $x$ 读传递算子。每步取 $C^{1/2}U_x C^{1/2}$，$C$ 为跨层的正卷积核，$U_x$ 为包含时间偏移的层内权重乘算子。每步迹类，伴随恰将偏移反号，见[正弦波横向反射](../../continuity/wave.md#横向反射)。每个整段的乘积记为 $P_i$。由 Schatten Hölder 给每个整段分配指数 $n/\ell$，其范数至多 Hilbert–Schmidt 范数

$$
\|P_i\|_{n/\ell}\le(\operatorname{Tr}P_iP_i^*)^{1/2}.
$$

$P_iP_i^*$ 在该方向的总长度是 $m$。正半波 $h$ 关于段中点对称，所以偏移变成 $b_m(x)$ 乘原有的 $y$ 向贴片及对应 $c_{ij}/n$。若 $r>0$，余段是无偏移正算子 $K$ 的 $r$ 次幂，其 $n/r$ 范数为 $(\operatorname{Tr} K^n)^{r/n}\le(\operatorname{Tr} K^m)^{r/m}$。故所有留到下一步的横向 $x$ 长度均为 $m$，幂指数之和为 $q/2+r/m=n/m$。

对 $y$ 重复这一过程。每个最终的立方体偏移形如 $c_{ij} b_m(x)b_m(y)/n$ 或零。其配分函数由 $|c_{ij}|m/n\le s$ 和电流的反号对称性至多为 $Z_m(0) M_m(s)$。所有幂次之和是 $(n/m)^2$，证明 (5)。整除并非必要。

在时间长度也为 $n$ 的立方体上，允许每层用不同的 $F_t$。令 $K_t$ 为层内零偏移半权、时间卷积核和层内零偏移半权的乘积，卷积核使用幅度 $F_t/n$。卷积在 Fourier 基上的每个本征值都是正 Bessel 系数乘正指数，故 $K_t$ 正自伴且迹类。即使彼此不交换，也有

$$
\operatorname{Tr}\prod_t K_t
\le\prod_t(\operatorname{Tr} K_t^n)^{1/n}
\le\prod_t(\operatorname{Tr} K_t^m)^{1/m}.
$$

每个 $m$ 次幂迹都可用 (5)。除以 $Z_n(0)$ 再用 (3) 得到

$$
\boxed{\,
\log\mathbb E\exp\left(\frac1n\sum_{t,x,y}F_t(x,y) I_1(t,x,y)\right)
\le(n/m)^3(C_0+\log M_m(s)).
\ }                                                                        \tag{6}
$$

本式的前提是 $n/m\ge128(1+k)$ 和 $16 S m/n\le s$。

## 指数矩归纳

在二进长度上证明对某固定 $s>0$，所有 $M_n(s)\le2$。当 $n\ge1024$，令 $m=n/256$，取 $F_t=2s b_n(x)b_n(y)$。式 (6) 的两个条件均满足。若 $M_m(s)\le2$，则

$$
M_n(2s)\le K:=\exp\big(256^3(C_0+\log2)\big).
$$

重要的是 $K$ **不依赖** $s$。于是

$$
M_n(s)-1
\le s\mathbb E\big[|J_n|e^{sJ_n}\mathbf1_{J_n>0}\big]
\le s\sqrt{V K}.
$$

先选 $s>0$ 充分小，使 $s\sqrt{V K}\le1$，同时对有限多个 $4\le n<1024$ 的二进长度有 $M_n(s)\le2$，再按长度归纳即可。

对一般 (2)，用 Hölder 分成三个方向，每方向的幅度放大三倍。取 $L=\max\{128(1+k),48S/s\}$。当 $n\ge4L$，取最大的二次幂 $m\le n/L$，以刚证的 $M_m(s)\le2$ 代入 (6)，$n/m<2L$ 给 (2)。若 $n<4L$，直接对三方向带偏移的角配分取模，对数增量至多 $3\beta n^3(\cosh(S/n)-1)$，在 $S\le n$ 时仍满足 (2)。

上述归纳还给出每个固定带限波形在宏观幅度范围内的立方对数矩母函数上界。这里用到二进方差控制小指数归纳，不能仅凭抽象概率变量的方差一致有界推出相同结论。
