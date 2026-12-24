# 用额外的高斯读数估计一族未来窗的创新

**研究推导，待复核。** 结合[条件 Appell 矩阵](../reconnect/arraygram.md)和[隐藏读数的创新](hidden.md)给出一个条件估计。新读数不参与实际报告，只在概率空间上额外生成。足够估计它对一枚隐藏开关的预测增益和它在一个法向时段的对数密度变化。本页没有证明这两项所需的衰减或增长率。

## 一段报告和额外读数

采用[带开关报告](../cascade/switch.md)的三维最近邻模型，$N=3,4$，在[偶周期磁化率端点](../../continuity/endpoint.md)取极限态。也可直接用[隐藏读数](hidden.md#设定和结论)中的格条件模型。令 $H$ 为一个取值在 $[0,1]$ 上的有序隐藏坐标，与振幅联合满足格条件。固定实际报告时段 $[u,v]$。当前信号为 $X_s$，速率为 $\lambda_s$，实际报告历史为 $\mathcal Y_s$，以 $E_s$ 表给定该历史后的条件期望。以下用单个活动坐标书写。若一张面同时有多个独立噪声，各创新的能量和二次变差对活动坐标相加，证明相同。

取一族 $M$ 个振幅的固定实线性组合，组成向量 $A$，例如[未来的平滑窗](../reconnect/array.md#平面与结论)。令
$$
    c_s=\operatorname{Cov}_s(H,X_s),\qquad
    d_s=\operatorname{cum}_s(H,X_s,A),\qquad
    \Delta=\int_u^v\mathbb E[\lambda_s c_s^2]\,ds .
$$
$d_s$ 是 $M$ 维向量，目标为控制 $\int_u^v\mathbb E[\lambda_s |d_s|^2]\,ds$。由 $H$ 的报告创新等距，$\Delta\le1$。

固定正偶数 $k$，取
$$
          t=M^{-1/2+1/(2k)},\qquad V=\sqrt t\,A+G ,
$$
其中 $G$ 为独立的 $M$ 维标准高斯。报告路径的算法不读取 $V$。定义
$$
 \begin{aligned}
      b_s &=\mathbb E[H\mid V,\mathcal Y_s]-E_s H,\qquad
      D=\Delta+\mathbb E b_v^2,\\
      L &=\log\frac{dP(V\mid\mathcal Y_v)}
                         {dP(V\mid\mathcal Y_u)}(V).
 \end{aligned}
$$
因此 $D\le2$，而 $\mathbb E L=I(V;\mathcal Y_v\mid\mathcal Y_u)$。
由条件 Pinsker 界，$\mathbb E b_v^2\le I(H;V\mid\mathcal Y_v)/2$。直接用 $\mathbb E b_v^2$ 即够。

用[两份条件副本](../reconnect/arraygram.md#结论)的记号，记 $\Gamma_{a,s}(A)$ 为两份和的 $a$ 次 Appell 张量的条件二阶矩算子。设对每个固定的 $p\ge2$ 及 $1\le a\le k$，
$$
       \left\|\sup_s\|\Gamma_{a,s}(A)\|_{\rm op}\right\|_p
                        \le C_p M^{(a-1)/2+\xi},                  \tag{1}
$$
其中 $0\le \xi<1/4$。再设对 $2\le a\le k$ 有
$$
    \left\|\sup_s\sup_{|w|=1}
                E_s|w\cdot(A-E_sA)|^a\right\|_p
                     \le C_p M^{a/4-1/2+\xi}.                    \tag{2}
$$

例如[未来面行和](../reconnect/arrayline.md#未来整面条件协方差的行和)和该文所引的窗矩适用时，两式都可取任一 $\xi>3\eta/2$。第一式见[Appell 矩阵上界](../reconnect/arraygram.md#结论)。第二式在 $a=2$ 时由行和即得。任意更高固定阶 $l$ 下，条件 $l$ 阶范数对所有单位方向的上界在取时间上确界后，任意固定阶的矩范数至多 $C_{p,l,\epsilon} M^{1/4+\epsilon}$，见[方向上的粗高矩](../reconnect/arraygram.md#方向上的粗高矩)的一阶张量情形。插值时将 $l$ 取得充分大，得到 (2)。

## 条件估计

若 (1)–(2) 成立，则任取 $r>1$ 和 $0<\sigma<1-1/r$，有
$$
\boxed{\begin{aligned}
 \int_u^v\mathbb E[\lambda_s |d_s|^2]\,ds
     \lesssim\;&
       \Delta^{1-1/k}
       \left[M^{(k-1)/2+\xi}
                    (1+\|L_+\|_r)D^{1-1/r-\sigma}\right]^{1/k}\\
     &+M^{1/2-1/k+2\xi/k}\Delta^{1-\sigma}.
\end{aligned}}                                                     \tag{3}
$$
常数可依赖 $k,r,\sigma$ 和假设中的各固定阶常数。$L_+=\max(0,L)$。特别在 $\Delta\lesssim M^{-1/2}$ 时，只要有某个 $0<\theta<1/2$ 使
$$
           D\lesssim M^{-\theta},\qquad
           1+\|L_+\|_r\lesssim M^{\theta(1-1/r)/2},              \tag{4}
$$
取 $\xi,\sigma$ 足够小，(3) 右侧就有严格的负幂。

## 额外信息的两个代价

令 $E_s^V=\mathbb E[\,\cdot\mid V,\mathcal Y_s]$，
$$
         a_s=E_s^V X_s-E_s X_s,\qquad
         C_s^V=\operatorname{Cov}(H,X_s\mid V,\mathcal Y_s).
$$
在给定 $V$ 的报告创新中，$E_s^V H$ 是扩散系数为 $\sqrt{\lambda_s}\,C_s^V$ 的有界鞅。于是
$$
 \begin{aligned}
    \mathbb E\sup_s|b_s|^2+
          \mathbb E\int_u^v\lambda_s |C_s^V|^2 ds
                      &\le C D,\\
    \left\|\int_u^v\lambda_s |C_s^V|^2 ds\right\|_p&\le C_p
                                   \qquad (1\le p<\infty).
 \end{aligned}                                                     \tag{5}
$$
确实将两个预测鞅都减去 $E_u H$。给定 $V$ 的鞅的末值二阶矩恰为 $D$，由两项的条件正交性即知。再用 Doob 及鞅平方函数不等式。

实际报告增量给出的 $V$ 的对数似然比为 $L$，在给定 $V$ 的报告创新下
$$
       L=N_v+\tfrac12[N]_v,\qquad
       [N]_v=\int_u^v\lambda_s |a_s|^2 ds ,
$$
$N$ 是从零开始的连续鞅。用 Burkholder–Davis–Gundy 吸收 $N_v$，得
$$
      \left\|\int_u^v\lambda_s |a_s|^2 ds\right\|_r
                         \le C_r (1+\|L_+\|_r).                   \tag{6}
$$

## 一次混合累积量的平方和

固定 $s$，按实际后验取两份独立信号和开关，并对每份独立取一次额外高斯读数。对同名变量用撇表示第二份。写
$$
   P_{j,F}(w)=
       \left.\nabla_z^{\otimes j}
         \frac{e^{z\cdot w}}{(E_s e^{z\cdot F})^2}\right|_{z=0},
          \qquad F=A,V .
$$
在两份和上计算时，先将 $F$ 中心化或不中心化给出同样的读数。记 $T_{j,s}=\operatorname{cum}_s(H,X_s,A,\ldots,A)$，有 $j$ 个向量槽。由生成函数的两次求导，
$$
 \begin{aligned}
  T_{j,s}
     &=\tfrac12 E_s[(H-H')(X_s-X'_s)P_{j,A}(A+A')]\\
     &=\tfrac12 t^{-j/2}
               E_s[(H-H')(X_s-X'_s)P_{j,V}(V+V')].
 \end{aligned}                                                     \tag{7}
$$
第二行先固定两份信号，平均两个高斯的指数与分母里相应项相消。另一方面
$$
       \|\Gamma_{k,s}(V)\|_{\rm op}
        \le C_k\sum_{j=0}^k t^j \|\Gamma_{j,s}(A)\|_{\rm op},
                  \qquad\Gamma_{0,s}=1 .                          \tag{8}
$$
具体把 $P_{k,V}$ 展开成 $t^{j/2}P_{j,A}$ 和独立高斯的 $k-j$ 次 Wick 张量的对称积。后者的二阶矩算子范数至多 $2^{k-j}(k-j)!$，由高斯配对即得。对称化是正交投影，固定项数给 (8)。所以由 (1) 和 $t$ 的取值，$F_*=\sup_s\|\Gamma_{k,s}(V)\|_{\rm op}$ 在每个固定阶的矩范数至多为 $C_p M^\xi$。

在 (7) 第二行先给出 $V,V'$。两个差乘积的条件均值为
$$
           C_s^V+C_s^{V'}+(b_s-b'_s)(a_s-a'_s).
$$
在任意单位张量方向用 Cauchy，再对方向取上确界。因此
$$
 \begin{aligned}
  |T_{k,s}|^2
     &\le C t^{-k}\|\Gamma_{k,s}(V)\|_{\rm op}
       \left[E_s|C_s^V|^2+E_s(b_s^2 a_s^2)
                                      +E_s(b_s^2) E_s(a_s^2)\right].
 \end{aligned}                                                     \tag{9}
$$
只使用时刻 $s$ 的 Gram 算子范数，故右侧各单项内最外层条件期望可在 $\mathbb E\lambda_s$ 下撤掉。在最后一项只撤 $a_s^2$ 一侧。令
$$
      B_*=\sup_s |b_s|^2
                           +\sup_s E_s \sup_{u\le w\le v}|b_w|^2 .
$$
由 (5) 和有界性，对任何 $p>1$ 有 $\|B_*\|_p\le C_p D^{1/p}$，因为第二项可用 Doob。

把 (9) 右侧后两项积分，合计至多为常数乘
$$
      t^{-k}\mathbb E\left[
           F_* B_* \int_u^v\lambda_s |a_s|^2 ds\right]
       \lesssim M^{(k-1)/2+\xi}D^{1-1/r-\sigma}(1+\|L_+\|_r).
$$
这里用 Hölder 的三个倒指数 $\sigma,1-1/r-\sigma,1/r$。第一项同样只需在 $F_*$ 上付 $\sigma$，其余用 (5) 在一次与足够高阶之间插值。因此
$$
    \int_u^v\mathbb E[\lambda_s |T_{k,s}|^2]ds
        \lesssim M^{(k-1)/2+\xi}
                        D^{1-1/r-\sigma}(1+\|L_+\|_r).           \tag{10}
$$

## 从偶数阶回到一个窗槽

以 $Z$ 表 $\tfrac12(H-H')(X_s-X'_s)$ 给定逐点无序对后的条件期望。由[交换符号](../discovery/gap.md#一张非负密度)，$Z\ge0$ 且 $E_s Z=c_s$。$A+A'$ 在无序对上已知，(7) 第一行可将两差之积的一半换为 $Z$。取 $d_s$ 的单位方向 $w$，为零时取任意单位方向。写 $y=w\cdot(A+A'-2E_s A)$。则
$$
     |d_s|=E_s[Z y],\qquad
     \langle T_{k,s},w^{\otimes k}\rangle
             = E_s\left[Z\left(y^k+\sum_{j=2}^k e_j y^{k-j}\right)\right].
$$
由 (2)，每个系数 $e_j$ 的绝对值至多为 $\Lambda M^{j/4-1/2+\xi}$，$\Lambda\ge1$ 具有任意固定阶的一致矩。确实把中心化后的生成函数分母取负二次幂，系数为若干中心矩的乘积，总阶为 $j$，至少出现一个正阶矩。这个界对全部方向及时刻一致。因此逐项用 Young，
$$
       E_s[Z |y|^k]
           \le 2|T_{k,s}|+ C_k \Lambda^k c_s M^{k/4-1/2+\xi}.
$$
这里 $k$ 为偶数，且 $0<j\le k$ 时
$(j/4-1/2+\xi)k/j\le k/4-1/2+\xi$。按正测度 $Z$ 用 Hölder 即得
$$
     |d_s|^2\le C_k c_s^{2-2/k}|T_{k,s}|^{2/k}
                   +C_k\Lambda^2 c_s^2 M^{1/2-1/k+2\xi/k}.
$$

积分后的第一项用 (10) 和 $\Delta$。第二项用 $E_s H$ 为有界鞅，故其二次变差有任意固定阶的矩界，一次矩为 $\Delta$。用 Hölder 和插值给出 (3)。

这里的额外高斯只在每个窗口上取一次，与真实一次振幅报告向量不同。没有对给定 $V$ 后的后验假设格条件，(7)–(9) 使用的是给定 $V$ 以前的矩阵。
