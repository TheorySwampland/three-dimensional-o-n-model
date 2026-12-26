# 去掉单点角动能后的一个复时间步

**格点推导，待复核。** 取[角动量平移](symbol.md)及[半层极分解](polar.md)的有限横图。固定一点 $i$。记
$$
 s(n)=v(n)/v(n+1),\quad b(n)=\log s(n),\quad
        M=1+|N_i|,\quad \alpha_t=\operatorname{Ad}_{T^{it}}.
$$
本文 $M$ 是无界单点权。常数仍与有限横层及位置无关。

## 结论

实时间酉乘积
$$
                 F_i(t)=\alpha_t Z_i\,e^{it b(N_i)}
$$
在 $|\Im z|<1$ 有全纯延拓，直至两边界有弱连续值，且
$$
    \boxed{\quad
       \|(F_i(z)-Z_i)M\|\le C |z|(1+|\Re z|)^m
                       \qquad (|\Im z|\le1).\quad}                  \tag{1}
$$
这里 $m$ 是某个固定整数。$F_i(\pm i)$ 均有界且只支在本点和邻点。特别
$$
                    \|[H-H_0,Z_i]M\|\le C,                           \tag{2}
$$
其中 $H=-\log T$，$H_0=-\log V$。故相对独立竖向转移，真实转动在大本点角动量上的差小一个逆荷因子。对原来没有右侧修正的 $\alpha_t Z_i$ 不作带内有界性断言。

## 角变动块

若 $L$ 是一份有界算子，$L_d$ 记其第 $i$ 点输出减输入恰为 $d$ 的部分。由[另一半层的实时间界 (4)](symbol.md#另一半层的全纯差)及[极分解角带 (2)](polar.md#结论)，对
$W_t=\widetilde T^{it}$、$T^{it}$ 和 $Q^{\pm1}$ 均有
$$
              \sum_d (1+|d|)^k \|L_d\|\le C_k(1+|t|)^{k+1}
                            \quad(k\ge0),                             \tag{3}
$$
对 $Q^{\pm1}$ 用 $t=0$。确实取角宽 $c/(1+|t|)$，移线后对 $d$ 求和。由此 $M T^{it}M^{-1}$ 等有多项式界。

对 $m,n$ 差 $d$，由[相邻比同侧差界](jacobi.md#三对角型的常数)有
$$
 (1+|m|)\left(
       |b(n)-b(m)|+
       \frac{|s(n)-s(m)|}{\sqrt{s(n)s(m)}}+
       \left|\frac{s(n)}{s(m)}-1\right|+
       \left|\frac{s(m)}{s(n)}-1\right|
             \right)\le C(1+|d|)^3 .                                \tag{4}
$$
当 $|d|\le(1+|m|)/2$ 且 $|m|\ge2$，逐项累加 $b$ 的差即可。其它情形两下标都至多 $C(1+|d|)$，直接用 Bessel 递推。特别
$$
 \|[b(N_i),L]M\|+
          \sum_{\epsilon=\pm1}
    \left\|[s(N_i)^\epsilon,L]s(N_i)^{-\epsilon} M\right\|
                      \le C\sum_d(1+|d|)^3\|L_d\| .                  \tag{5}
$$
所有带无界单点因子的式子可先在有限荷输入上计算，再按块绝对求和。

## 一阶差

把[单项移位余项](symbol.md#单项移位的余项)用到 $Z_i$。此时 $R=s(N_i)$。由 (4) 的第二项，$D(t)M$ 的范数按 (3) 至多多项式增长。[积分乘子](symbol.md#积分乘子)取 $g=1$，则在 $Q$ 一侧的余项右乘 $M$ 仍然有界，因为积分的最后一个乘子是 $N_i$ 的有界函数。移回 $Q$ 时用 $M^{-1} Q M$ 的有界性。再由 (5) 对 $L=Q$ 的估计，$b(X_i)$ 换为 $b(N_i)$ 的误差也可右乘 $M$。这就得到了 (2)。

对实 $t$ 在共同图核心上求导，
$$
 F_i'(t)=i\left(\alpha_t Z_i\right)
                   (b(N_i)-\alpha_t b(N_i)) e^{itb(N_i)}
              -i\alpha_t([H-H_0,Z_i]) e^{itb(N_i)} .
$$
(2)、(3)、(5) 使右侧乘 $M$ 后的范数至多多项式增长。这里 $T^{it}$ 与 $e^{itb(N_i)}$ 各保持 $H$ 的图域，后者由 $\operatorname{Dom}H=\operatorname{Dom}\log V$ 即得。积分证明 (1) 的实轴界。

## 边界及内部

在 $T$ 本征向量间有
$$
              \alpha_{\pm i} Z_i=U^{\mp1} Z_i s(N_i)^{\pm1}U^{\pm1}
                     =(Z_i+C_\pm)s(N_i)^{\pm1},
$$
其中
$$
  C_\pm=Z_i U_i^{\mp1}[s(N_i)^{\pm1},U_i^{\pm1}]s(N_i)^{\mp1},
           \qquad U_i=\exp\!\left(
                    \tfrac12\sum_{j\sim i}J_{ij}\cos(\theta_i-\theta_j)\right).
$$
这是精确单点式，因为其它横边全部交换而消掉。由 (5) 得 $\|C_\pm M\|\le C$。同一计算在 $t\pm i$ 时给
$$
 \begin{aligned}
      \alpha_{t\pm i} Z_i
         &=\alpha_t(Z_i+C_\pm) (I+D_\pm(t))s(N_i)^{\pm1},\\
      D_\pm(t)&=\alpha_t(s(N_i)^{\pm1})s(N_i)^{\mp1}-I .
 \end{aligned}
$$
由 (3)、(5)，$D_\pm(t)M$ 和 $(\alpha_t C_\pm)M$ 有多项式界。故 $F_i(t\pm i)-F_i(t)$ 右乘 $M$ 后也有相同类型的界，得到所需的边界估计。

最后给出延拓顺序，避免对任意角多项式施加逆转移。先对 $T$ 的有限谱两端看 $\alpha_z Z_i$ 的整个矩阵元。两边界作用于右端向量 $w$ 的界为 $C(1+|t|)^m\|M w\|$。乘 $(2+z^2)^{-k}$ 取足够大整数 $k$，由水平条带上的三线定理得内部相应的多项式界。有限谱向量在 $M$ 图域为核心，因为 $H$ 图域含所有角光滑向量且连续嵌入 $M$ 图域。故得到从 $\operatorname{Dom}M$ 到整空间的延拓。然后才对右端的有限荷向量乘 $e^{izb(N_i)}$，并对 $(F_i(z)-Z_i)M/z$ 的矩阵元再次作相同插值。零点可去，边界界此时只乘右端的普通范数。由有限荷稠密得到 (1) 及所述全纯性。此论证的一步边界仅在 $t=0$ 给出严格有限支撑，尚未推出其它时间的空间局域估计。
