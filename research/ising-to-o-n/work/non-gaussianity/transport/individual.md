# 给出整条删链以后的小精度报告

**研究稿，待复核。** 沿用[终点密度](density.md)的临界自由 XY、单尺度增长、$D,f,j$ 及高斯反设。令 $\gamma$ 按 $\mu_{fj}/G_{fj}$ 取值，给定 $\gamma$ 用余图信号 $(p\sigma)_D$ 的高斯报告，记条件报告律为 $Q^\gamma_b$，协方差匹配的中心高斯为 $\Gamma^\gamma_b$。$P_b,\Gamma_b$ 是未删图的报告及匹配高斯。下面所有极限都可理解为先固定 $R$ 取有限自由盒穷竭的上极限，再令 $R$ 趋于无穷。$\mathbf E$ 对桥取平均。

存在固定 $\epsilon>0$，使 $bX_R\le\epsilon$ 时，一致于允许的 $f,j,D$，
$$
 \boxed{\begin{aligned}
    \mathbf E\sum_{a,d\in D}|G_{ad}-G^p_{ad}|^2&=o(X_R^2),\\
    \mathbf E D(Q^\gamma_b\Vert\Gamma_b)
          +\mathbf E D(Q^\gamma_b\Vert P_b)&=o(1).
 \end{aligned}}                                                      \tag{1}
$$
特别地，报告对整条普通链（包括所有耗时）的互信息趋零。第一行允许 $D$ 是固定倍率的整盒。它也保证对任意固定 $T$、$b X_R\le T$，两匹配高斯的平均相对熵趋零。此处没有把余图本身的熵结论推广到任意 $T$。

## 协方差

记 $\Delta^\gamma_{ad}=G_{ad}-G^p_{ad}\in[0,G_{ad}]$，有限盒先用相应有限盒的 $G$。由[替换边 (3)](density.md#接到固定终点的替换边)及该节一次范数估计，
$$
  \mathbf E\Delta^\gamma_{ad}\le C G_{aj},\qquad
  R^{-6}\sum_{a,d\in D}\mathbf E\Delta^\gamma_{ad}/a_R=o(1).
$$
按 $R^{-3}$ 空间积分，$\mathbf E[(\Delta^\gamma_{ad})^2]/a_R^2$ 由
$C (G_{ad}/a_R)(G_{aj}/a_R)$ 控制，后一乘积有一致的 $L^{1+\xi}$ 界于任意 $0<\xi<1$，从 $d$ 到 $a$ 逐个积分即可。截去 $G_{ad}/a_R$ 大的区域，对剩余区域用一次范数小量，得到第一行。两高斯协方差均不小于单位阵，故相对熵任取方向至多为常数乘 $b^2\|\Delta^\gamma\|_{\rm HS}^2$。这可直接沿两矩阵连线用 $-\log\det$ 的二阶导数。

## 匹配各自的二点

对每条 $\gamma$ 用余图自己的 $G^p$ 作 Wick 排序。按[最近配对 (2)](../mirror/pair.md)，此张量 $H^\gamma_n$ 仍有
$$
           \sum_{A,B\in D^n}|H^\gamma_n(A,B)|^2
                     \le C^n(n!)^2 X_R^{2n}.
$$
该证明只用指定边估计及逐项上界 $G^p\le G$，不需要余图平移不变或反射对称。固定 $n$ 后，$|H^\gamma_n/a_R^n|^2$ 同样有以原图核写出的一致可积上界。每个预配对以外的矩，余图 Wick 亏损非负且不大于原图匹配和减去余图实矩。对 $\gamma$ 平均以后，正是[终点密度](density.md)证明中的一次范数小量。预配对用 $G$ 控制，故按 $\gamma$ 与标签一起积分，平方和估计在固定 $n$ 时可乘 $o(1)$。代入同一 [Hermite 展开](../mirror/noise.md#正交展开)，对 $bX_R\le\epsilon$ 得
$$
                 \mathbf E\,\chi^2(Q^\gamma_b\Vert\Gamma^\gamma_b)
                                   =o(1).
$$
用匹配协方差的恒等式
$$
 D(Q^\gamma_b\Vert\Gamma_b)
   =D(Q^\gamma_b\Vert\Gamma^\gamma_b)
      +D(\Gamma^\gamma_b\Vert\Gamma_b)
$$
即得 (1) 第二行的第一项。

再取 $\epsilon$ 小一些，由[换分母](density.md#把分母从匹配高斯换成真报告)，
$\int(dP_b/d\Gamma_b)^{-1}\,d\Gamma_b=1+o(1)$。
对任意 $Q$，相对熵变分式给出
$$
 D(Q\Vert P_b)\le 2D(Q\Vert\Gamma_b)
         +\log\int(dP_b/d\Gamma_b)^{-1}\,d\Gamma_b .
$$
这证明 (1)。对 $D(Q^\gamma_b\Vert P_b)$ 的平均按链与报告分解，恰为两者的互信息加 $D(Q_{j,b}\Vert P_b)$。最后，若用未耗半径的单位坐标 $\sigma_D$ 代替物理坐标 $(p\sigma)_D$ 作报告，两者平均相对熵至多
$b\mathbf E\sum_D(1-p_x)^2/2$，由给定自旋后的高斯比较。这个最后的上界不用于 (1)。
