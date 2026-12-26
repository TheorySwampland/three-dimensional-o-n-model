# 孤立单极的软钉常数和格点回路

**研究推导，待复核。** 用[局部选相位](local.md#局部选相位)的 $S_j(m;\omega)$。单荷 $m\ne0$ 在一枚细胞内，$s=5^{N-h}$。记 $A_l[m]$ 为[逐荷常数](../lattice/fusion.md#逐点常数和全表公式)中的长度 $l$ 的无限格根点和，已包含回返概率，不含 $1/l$。有
$$
 \boxed{\qquad
       \left|\sum_{j>h} S_j(m;\omega)
                    -\sum_{l\le s^2}\frac{A_l[m]}{l}\right|
                          \le C |m|^{3/2}.
       \qquad}                                                     \tag{1}
$$
常数对 $m,h,N,\omega$ 一致。因[一致的单荷桥比较](bridge.md#单荷回路)，亦有
$$
       \sum_{j>h} S_j(m;\omega)
                =\Delta_m\log s+b[m]+O(|m|^{3/2}).                 \tag{2}
$$
后一式用格上逐点定标时，$\Delta_m\log(1/\epsilon)+b[m]$ 部分已抵消，还剩 $\Delta_m\log a_h$ 及至多常数乘 $|m|^{3/2}$ 的逐点费用。余项自身可能与速度同阶。[参考点对的消去](local.md#结论)针对整份软钉常数，不在各点各自舍掉这个余项。

## 以两枚相同分块位置的荷计算

记 $M=\sqrt{|m|}$。在本页取 $a_h=1$ 的长度单位，$\epsilon=1/s$。取一个充分大的绝对整数 $K$，在原点和 $R e_1$ 处放 $m,-m$，$R=s\lceil K M\rceil$ 以最细格步计。按[紧支背景](local.md#可用的紧支背景)以 $L=M$ 构造 $F$，取 $\rho$ 为充分大的绝对常数，$K>12\rho$。在两端内球精确使用单荷，紧支在边长 $O(Ms)$ 的最细格盒内，且
$$
          \|F-U_1-U_2\|_2^2\le C M^3/s .
$$
两端对所有层级块都有相同余数，反号只作共轭。[逐层分离 (2)](local.md#结论)给
$$
     \left|\sum_{j>h} d_j(F;\omega)-2\sum_{j>h}S_j(m;\omega)\right|
             \le C M^3\sum_{j>h}\psi(\rho\,5^{j-h})\le C'M^3.      \tag{3}
$$

以 $A$ 表给出 $F$ 的紧支联络。写
$$
        B_l(A)=\sum_x E_x\!\left[\mathbf1_{S_l=x}
                                         (1-\cos\oint A)\right],
        \qquad p=\frac6{6+s^{-2}} .
$$
由[末层软钉的消元](../convex/pinned.md#以齐次小质量代替末端软钉)与[带钉迹的分解](../gauge/finite.md#带钉积分的一次和二次项)，
$$
      \sum_{j>h}d_j(F;\omega)
         =\sum_{l\ge1}(1+(1-p)l)p^l\,\frac{B_l(A)}l+O(M^3).        \tag{4}
$$
只用这两页送周期时的格上等式和界。为说明误差对荷的一致性，末层取 $Q_\tau=(s^2\mathcal L_A+I+\tau(\alpha_sP_s-I))^{-1}$，平坦端记 $Q_\tau^0$。支撑与调相位所用的扩大共占 $O(M^3)$ 个 $s$ 块，记块集为 $E$。每个 $s$ 块 $B$ 上有
$$
       \|Q_\tau\mathbf1_B\|_{\mathfrak S_2}\le C,\qquad
       \|(Q_\tau-Q_\tau^0)\mathbf1_B\|_{\mathfrak S_2}
                                       \le C e^{-c d(B,E)}
$$
由[统一隙](../lattice/adaptive.md#磁核的统一常数)及[远列比较](../convex/pinned.md#以齐次小质量代替末端软钉)。其中 $\mathfrak S_2$ 是 Hilbert–Schmidt 范数。投影一阶迹差每块只读一枚归一向量。二阶迹差含两份逆及不混合各块的有界因子，将两逆逐个作差，按两列块的 Hilbert–Schmidt 范数配对。因此两项每块至多 $Ce^{-c d(B,E)}$，合计为 $O(M^3)$。剩下齐次质量行列式及一阶恒等迹差正给 (4) 的求和项，保留了复标量的系数一。

## 比较每长度的损失

单荷从距荷 $r\ge 10\sqrt l+10$ 的根点出发的回路损失，连同回返概率至多 $C m^2\sqrt l/r^4$。沿[半桥估计 (7)](../lattice/string.md#每一回路长度的相位损失)在局部实势上作停止，势和差分都只乘 $m$，用二阶矩即得。其余位置或更近处可直接用 $C l^{-3/2}$。故
$$
    A_l[m]\le C M^3,\qquad
    A_l[m;\ r\ge D]\le C m^2\sqrt l/D
                     \quad(D\ge 10\sqrt l+10),                    \tag{5}
$$
第一式按 $r\asymp M\sqrt l$ 分割。这也适用于非中性单荷，因只读小盒内闭路和回返概率。

设 $A_C$ 为两荷未截断的 Coulomb 弦势。用 $1-\cos\theta=\tfrac12|1-e^{i\theta}|^2$ 及 (5)，有 $B_l(A_C)\le C M^3$。在 $l\le s^2$ 时，根点到两荷之一的距离至少 $R/2$。两份单荷相位的乘积展开给
$$
      |B_l(A_C)-2 A_l[m]|
             \le C(M^3 m^2\sqrt l/R)^{1/2}
             \le C'M^3(\sqrt l/s)^{1/2}.                          \tag{6}
$$
确实交叉项由两份相位减一的模长乘积控制，在上述两区各用一次 Cauchy–Schwarz。

在调整站相位之前，$A-A_C$ 取相同整数弦的实势差，平方可和，且 $D(A-A_C)=F-U_1-U_2$。平方可和性在无穷远用有限弦势的平方反比界即可。由[桥的面积估计](../gauge/coulomb.md#闭游走的充分条件)，
$$
       B_l(A-A_C)\le C\sqrt l\,\|F-U_1-U_2\|_2^2
                              \le C' M^3\sqrt l/s .
$$
故二阶范数的三角不等式给
$$
     |B_l(A)-B_l(A_C)|\le C M^3\big((\sqrt l/s)^{1/2}+\sqrt l/s\big).
$$
在 $l\le s^2$，连同 (6) 除以 $l$ 求和花 $O(M^3)$，把 $(1+(1-p)l)p^l$ 换成一也一样，因差至多 $C l/s^2$。在 $l>s^2$，直接用 $B_l(A)\le C M^3(1+\sqrt l/s)$，以及 $p^l\le e^{-c l/s^2}$。代入 (4)、(3) 即得 (1)。
