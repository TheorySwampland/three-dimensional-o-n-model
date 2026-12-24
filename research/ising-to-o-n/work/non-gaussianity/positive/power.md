# 振幅的定次 Appell 多项式在任意矩阶的方向界

**研究推导，待复核。** 对任意确定的欧氏单位张量，把两份副本在逐点无序对上配起来，可以在高矩中把 Appell 多项式的次数降一。权在尺度 $d$ 的格胞上恒定时，最大值只付 $\log(R/d)$。另用生成树和距离差分取得二阶矩的高频衰减。插值以后在所有尺度上求和，常数只按矩阶的固定幂增长。下文不用 W。

## 结论

取[振幅生成树](../cascade/tree.md#模型和结论)的三维最近邻、固定 $N=3,4$、偶周期热力学极限及 $\beta_*$ 零场态 $\mu$。记 $q_x$ 为一块的平方振幅减去其均值，两块维数均不超过二。取二荷纪录
$$
     b_l\le C_0 B(l),\qquad B(l)=b_R(R/l)^\rho,\qquad
                  1\le l\le R,\qquad 1<\rho<3/2.
$$
置 $Y=R^3b_R^2$，$e=3-2\rho$，任取 $0<\xi<e$。位置集 $I$ 在直径至多 $C_1R$ 的格盒内，且在一个坐标方向厚度至多 $C_1 vR$，$1/R\le v\le1$。记
$$
                         L=Yv^{e-\xi}.
$$
取 $a\ge1$ 个独立副本的和 $X=\sum_{j=1}^a q^{(j)}$，限于 $I$，定义
$$
   \mathcal A^{[a]}_k(X)
         =\left.\nabla_t^{\otimes k}
            \frac{\exp(t\cdot X)}{(\mu\exp(t\cdot q))^a}\right|_{t=0}.
$$
对每个固定正整数 $a,k$ 有
$$
 \boxed{\quad
     \left\|\left\langle T,\mathcal A^{[a]}_k(X)\right\rangle\right\|_p
            \le C_{a,k,\xi}\,p^{2k-1} L^{k/2}\|T\|_{\rm HS},
        \qquad 2\le p<\infty .
         \quad}                                                     \tag{1}
$$
$T$ 是 $I^k$ 上任意确定实表，范数用计数测度。常数还可依赖模型、$\rho,C_0,C_1$。例如二次时，$a=1$ 给
$$
   \left\|\sum_{i,j} T_{ij}(q_i q_j-\mu(q_iq_j))\right\|_p
                        \lesssim_\xi p^3 L\|T\|_{\rm HS}.
$$
各项的中心来自零场。若对原图另乘二阶密度有界的非负权并归一，只要**归一以后的密度**二阶有界，则保留原多项式的 (1) 由 Hölder 直接传递。这里未允许 $T$ 依赖整份样本的实际测量历史。

## 跨两组的累积量算子

令 $m\ge2$ 固定，将 $m$ 个槽任意分成两个非空组，把
$$
          K_m(x_1,\ldots,x_m)=\operatorname{cum}_\mu
                                     (q_{x_1},\ldots,q_{x_m})
$$
看成两组之间的矩阵。对二进 $d$，在固定二进格胞划分中，$P_d$ 表在边长 $d$ 的各格胞与 $I$ 的交集内取计数平均的正交投影，$P_1=1$。可取 $R$ 为二进，其他情形在划分中向上取整到下一二进边长。以 $(1-P_d)_j$ 表只作用在任一指定的槽 $j$ 上。将证
$$
 \begin{aligned}
       \|K_m\|_{\rm op}&\lesssim_{m,\xi} L^{m/2},\\
       \|(1-P_d)_jK_m\|_{\rm op}
             &\lesssim_{m,\xi} L^{m/2}(d/R)^{c_{m,\xi}},
                        \qquad c_{m,\xi}>0.                        \tag{2}
 \end{aligned}
$$
两个结论都允许重合位置。算子从一组指标的平方可和空间映到另一组的平方可和空间。

### 按最大距离分盒

令 $D$ 为这 $m$ 个位置的直径，下截一，按二进档 $D\asymp D_0$ 求和，最大档并入 $D_0=R$。以 $d_*$ 记两标签之间最短距离，下截一。用 [生成树 (1)](../cascade/tree.md#模型和结论)，取 $0<\varepsilon<\min(e/4,\xi/4)$。每一项的绝对值平方至多
$$
   C_{m,\varepsilon}
          (R/d_*)^{2\varepsilon} B(D_0)^2
                         \prod_{a'\in\mathcal T} B(d_{a'})^2 ,
$$
其中 $\mathcal T$ 是一棵最小生成树，边距上截 $R$。最短的一条边有长度 $d_*$，这里和后面只需到固定倍数。可以把右端换成对全部标号树及其上一条特选边的和，将额外的 $2\varepsilon$ 次幂放在特选边上。

在矩阵两边分别依照该组的第一枚位置所属的 $D_0$ 格胞分块。每一块行或块列只有有界个可能的相邻块，全部位置都在一个直径至多 $C D_0$ 的盒内。故算子范数至多为最大块 Hilbert–Schmidt 范数的常数倍。置 $w=\min(1,vR/D_0)$。根位置至多有 $C D_0^3 w$ 种选择。给定任一父位置，按其周围的距离壳，把子位置在盒和薄层的交集内求和，有
$$
 \begin{aligned}
    \sum B(d_{a'})^2
          &\lesssim D_0^3 B(D_0)^2 w^e,\\
    \sum B(d_{a'})^2(R/d_{a'})^{2\varepsilon}
          &\lesssim D_0^3 B(D_0)^2 w^e
                          \left(\frac R{D_0 w}\right)^{2\varepsilon}.
 \end{aligned}
$$
确实半径 $s$ 的二进壳至多有 $C s^3\min(1,vR/s)$ 枚点，在 $s=D_0 w$ 两侧分别求和，幂次由 $2\rho>2$ 和 $2\rho+2\varepsilon<3$ 保证。逐叶求和后，每一块的平方和至多
$$
              C Y^m (D_0/R)^{me} w^{1+(m-1)e}
                          \left(\frac R{D_0 w}\right)^{2\varepsilon}.
                                                                    \tag{3}
$$
在 $D_0\le vR$ 时由 $me>2\varepsilon$，在 $D_0>vR$ 时由 $1-e>0$，先开根再按档求和皆为几何级数。因此
$$
                   \|K_m\|_{\rm op}
                    \le C Y^{m/2} v^{me/2-\varepsilon}.
                                                                    \tag{4}
$$

### 单槽的高频衰减

在这里暂去掉薄层增益，取 $v=1$。限制在 $d_*\le 4s$ 的部分，允许再乘任意模至多一的系数。其算子范数至多
$$
                    C Y^{m/2}(s/R)^{e/2-\varepsilon},
                          \qquad 1\le s\le R.                     \tag{5}
$$
确实 $D_0\lesssim s$ 的各档直接用 (3)。对 $D_0\gg s$，特选边必须不长于 $4s$，于是比 (3) 多出 $(s/D_0)^{e-2\varepsilon}$。开根求和得到 (5)。

设 $d\ll R$，取 $s=R(d/R)^\lambda$，$0<\lambda<1/(2+2m\rho)$。把 $K_m$ 乘一个关于 $d_*/s$ 的 Lipschitz 截断，在 $d_*\le 2s$ 处为零，$d_*\ge3s$ 处为一。删下的部分用 (5)，投影不增大算子范数。对保留的部分，若 $d/s$ 充分小，在同一 $d$ 格胞内移动指定槽，矩阵元之差至多
$$
                             C_m(d/s) B(s)^m .
$$
这是[分离点差分 (1)](../symmetric/chart.md#点上的界)对固定阶累积量的各分拆分别使用，再加截断函数的变化。若两端截断均为零则无须估计，否则沿短格路各标签始终相隔至少 $s$。施行 $1-P_d$ 后用整个矩阵的 Hilbert–Schmidt 范数，得到上界
$$
            C_m R^{3m/2}(d/s) B(s)^m
                  =C_m Y^{m/2}(d/R)(R/s)^{1+m\rho}.
$$
故有 $C Y^{m/2}(d/R)^{c_m}$ 的界，$c_m>0$，而 $d/R$ 有正下界时直接用 (4)。再同 (4) 的薄层界取加权几何平均，因 $\varepsilon<m\xi/2$，留给 $c_m$ 一个充分小的固定正权即可得 (2)。

## 二阶矩和粗格投影

记 $\Gamma_k$ 为 $\mathcal A_k^{[a]}(X)$ 的原点二阶矩矩阵。按[跨两组的分拆](../cascade/appell.md#一张镜面只留下跨面的块)，
$$
        \Gamma_k(\mathbf i,\mathbf j)
           =\sum_{\mathcal D}\prod_{B'\in\mathcal D}
                              a K_{|B'|}(x_i:i\in B') .
$$
这里 $x$ 为拼合的两张表。每个分拆块都同时碰到 $\mathbf i$ 和 $\mathbf j$。确实联合生成函数的对数只留下含两组变量的累积量，独立副本数给每个累积量乘 $a$。于是每项是若干跨组矩阵的张量积，允许左右槽重新排列。由 (2)，
$$
          \|\Gamma_k\|_{\rm op}\le C L^k,\qquad
          \|(1-P_d)_j\Gamma_k\|_{\rm op}
                         \le C L^k(d/R)^c,\qquad c>0.              \tag{6}
$$
在后式中只须对含指定槽的那个分拆块用更强的界。因而对 $T$ 只要在某一槽有 $P_d T=0$，(1) 左侧的二阶范数就至多为 $C L^{k/2}(d/R)^{c/2}\|T\|_{\rm HS}$。

## 逐点无序对上的高矩

按次数归纳证明 (1)，允许 $a$ 是任意固定正整数。一次时由[正关联包络和正权矩](distant.md#未投影的加权和)得
$$
          \|u\cdot q\|_p
                  \le Cp\left(\sum_{ij}|u_i||u_j|\mu(q_iq_j)
                         \right)^{1/2}
                  \le C p \sqrt L\,\|u\|_2.                        \tag{7}
$$
最后一步用 (2) 的 $m=2$。有限份独立相加只改常数。

假设 $k\ge2$ 且已知 $k-1$ 次的结论。先取一份在第一个槽内为格胞常数的 $T$，格胞边长 $d$，以 $T_i$ 记第一个槽定为 $i$ 后的张量切片。取 $X'$ 是独立副本，使用[降一次恒等式 (3)](../reconnect/arraygram.md#降一次)，有
$$
 \begin{aligned}
      \left\langle T,\mathcal A^{[a]}_k(X)\right\rangle
         &=\mathbb E\left[\sum_i(X_i-X_i')W_i\,\middle|\,X\right],\\
       W_i &= \left\langle T_i,\mathcal A^{[2a]}_{k-1}(X+X')\right\rangle .
 \end{aligned}
$$
令 $\mathcal U$ 为 $a$ 对副本的逐点无序对。各 $W_i$ 由 $\mathcal U$ 确定。给定这些无序对后，$X-X'$ 的各坐标中心化且联合正关联。为说明正关联，先在有限图，按[逐点振幅的格条件](../cascade/switch.md#两个相反方向的开关)写出无序对固定时的两份密度乘积。用符号指定每处较大的值归于哪一份，一份随符号递增，另一份随符号递减，因而乘积仍有格条件。差向量随符号递增，全部翻转给出中心化。独立的 $a$ 对作和仍有相同性质。若不在极限态中选条件律的版本，下面的矩不等式可先固定 $R,a,k,p,T$ 在有限图证明，再以紧支撑上连续的积分送到极限，应用零场的各个矩估计。

写 $\alpha_i=\|T_i\|_{\rm HS}$，$U=\max_{\alpha_i>0}|W_i|/\alpha_i$，零表时取 $U=0$。在上述条件律内用[正关联凸比较 (2)](../cascade/tree.md#用正关联控制任意局部函数)，得
$$
     \mathbb E\left[\left|\sum_i(X_i-X_i')W_i\right|^p
                             \,\middle|\,\mathcal U\right]
        \le 2^p U^p
           \mathbb E\left[\left|\sum_i\alpha_i(X_i-X_i')\right|^p
                             \,\middle|\,\mathcal U\right].
$$
所以由 Jensen、Hölder 及 (7)，
$$
      \|\langle T,\mathcal A^{[a]}_k(X)\rangle\|_p
                  \le C_a p\sqrt L\,\|T\|_{\rm HS}\,\|U\|_{2p}.
$$
因 $T_i$ 不同的取值至多 $C(R/d)^3$ 个，取 $p'=2p+4\log(2R/d)$，在 $p'$ 阶按归纳假设取最大即有
$$
       \boxed{\quad
           \|\langle T,\mathcal A^{[a]}_k(X)\rangle\|_p
             \le C_{a,k,\xi}\, p
                  (p+\log(2R/d))^{2k-3} L^{k/2}\|T\|_{\rm HS}.
                \quad}                                             \tag{8}
$$
若只有别的槽为格胞常数，先交换到第一个槽，结果不变。以上只对给定无序对后的差使用正关联，并未把随机的 $W_i$ 视为原图的确定系数。

## 逐级求和

用 $P_d^{\otimes k}$ 把 $T$ 分成最粗格 $P_R^{\otimes k}T$ 和所有
$$
                       (P_d^{\otimes k}-P_{2d}^{\otimes k})T,
                                 \qquad d=1,2,4,\ldots,R/2 .
$$
后者按槽展开为 $k$ 项，每项含一个 $P_d-P_{2d}$，其它槽是 $P_d$ 或 $P_{2d}$，各项 Hilbert–Schmidt 范数至多为原表范数。最粗格用 (8) 即够。其余每一项在 $2p$ 阶用 (8)，二阶用 (6) 后面有高频衰减的界。对 $p$ 阶插值时二阶的权为 $1/(p-1)$。因此全部项相加后，除了 $C_{a,k,\xi} L^{k/2}\|T\|_{\rm HS}$ 以外，至多需要
$$
             C p\sum_{j\ge1}(p+j)^{2k-3} e^{-c'j/p}
                        \le C_{k,\xi}p^{2k-1}.
$$
这就得到 (1)。
