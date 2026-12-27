# 将交换波包的指数小下界提升到固定成功率

**研究推导，待复核。** 接[精确副本交换](switch.md)及[置换的时间谱](../match/flip.md)。以下给一项严格的充分条件。它允许在小总时间频率上只取得指数小的列平方，再由分离带内的一次正规化取得平面密度所需的正质量。尚未从局部正规性推出该条件。

## 可检验的列平方

令 $U$ 为两份局部代数中有界的交换酉，或由精确交换算子组成的收缩列。总内部转角不变。令 $\alpha_t$ 为两份物理平移共同作用。要求 $|t|\le2w$ 的所有 $\alpha_t(U)$ 都实现目标内区的交换，并在同一容许外区内。可用比目标略大的内区、略小的外区和[精确交换 (1)](switch.md)。空间边长为 $W$，$w$ 可固定，也可随 $W$ 增长。用于[置换检验](../match/flip.md)时要在时间方面留足余量，例如 $w=o(W)$，还可把初始时间宽度取为 $10w$。

选正整数 $n$。令 $g_n(t)$ 为 $e^{-100nt^2}$ 乘一枚固定实光滑切口，切口在 $[-1/2,1/2]$ 等于一，支在 $(-1,1)$，再按二范数归一。令
$$
 \begin{aligned}
      T(v,k)&=\int_{\mathbb R}g_n(t)e^{-\mathrm i kt}
                             \alpha_{w(v+t)}(U)\,dt,\\
      d\pi_n(v)&=c_n(1-v^2)^n\mathbf1_{|v|<1}\,dv,\qquad \int d\pi_n=1,\\
      M&=\int_{-1}^1\int_{-n}^n T(v,k)^*T(v,k)
                                  \frac{dk}{2\pi}\,d\pi_n(v).
 \end{aligned}                                                     \tag{1}
$$
$0\le M\le1$，由 Plancherel 即得。它与内区两份代数交换，属于外区，且总荷为零。以 $\Xi=\Omega\otimes\xi$ 为真空和化学势基态的积。若能取
$$
    n\to\infty,\qquad \frac{n}{wW^2}\to0,\qquad
     \boxed{\qquad
       \limsup_W
       (\Xi,\mathbf1_{[e^{-n},1]}(M)\Xi)>0 ,
     \qquad}                                                       \tag{2}
$$
则沿再取列有保持总荷的精确内区交换收缩列 $B$，支撑仍在同一容许外区，且
$$
       \liminf_W\|B\Xi\|^2>0,\qquad
          \|\alpha_t(B)-B\|\le C|t| n/w .                           \tag{3}
$$
每个 $n$ 的常数相同。若 (2) 的谱质量趋一，则 $\|B\Xi\|\to1$。这给[时间谱检验](../match/flip.md)中零点的质量，在固定正成功率时沿用所引的均方遍历条件。可将 CFT 时间厚度先按 $w$ 的固定倍数定义，再与宏观边长取对角。

当 $\Xi$ 在同时物理平移下不变，$M$ 的真空配对只读 $U\Xi$ 的一个频率窗。以 $D$ 表作用于总荷零向量的生成元，
$$
    (\Xi,M\Xi)=\int \left(\int_{-n}^n
                |\widehat g_n(k-wE)|^2\frac{dk}{2\pi}\right)
                   (\!U\Xi,\mathbf1_{dE}(D)U\Xi\!) .
$$
内层权在 $|wE|\le n/2$ 为 $1-O(e^{-c n})$，在 $|wE|\ge2n$ 为 $O(e^{-c n})$，由高斯变换及截断的二范数误差即得。只给这个配对指数小的下界一般达不到 (2)。可以改给
$$
            (\Xi,-\log[(M+e^{-n})/(1+e^{-n})]\Xi)
                           \le (1-\delta)n
$$
其中 $\delta>0$ 固定，则 (2) 成立；若左端为 $o(n)$ 则成功率趋一。这是对外圈正元的谱测试。

## 多项式界只付一次频宽

以 $\mathcal V$ 记把 $T(v,k)$ 当作以 $(v,k)$ 为附加指标的列，故 $\mathcal V^*\mathcal V=M$。$\partial$ 表共同物理平移导数。证明
$$
       (\partial\mathcal V)^*\partial\mathcal V
                 \le C(n/w)^2\big(M+e^{-3n}1\big).                  \tag{4}
$$
这是对[带能量归一化](../../../ising-to-o-n/work/xy-cft/modular/normalize.md)中相对导数的另一种取法。此处只要一阶范数模，且须保持严格局部性。

在固定 $v$ 先视 $T(v,\cdot)$ 为带 $k$ 的列。其范数不超过一，$\|\partial_v T\|\le C n$。后者把 $v$ 导数移到高斯和调制相位，再用 Plancherel。对 $|v|\le1$，这一列在函数值和一阶导数上都可由次数 $C_0 n$ 的列值多项式近似，误差至多 $C e^{-6n}$。确实先去掉 $g_n$ 的切口，误差由上面相同的二范数估计，在函数值和导数上都至多 $C e^{-10n}$。改用变量 $s=t+v$ 后，将高斯及相位的 $v$ 复化，保留 $\alpha_{ws}(U)$ 在实轴。$|v|\le2$ 时积分给出 $e^{C n}$ 的一致范数上盖。取零点处 Taylor 多项式，$C_0$ 充分大即可。去切口只作近似论证，实际列仍为 (1)。

对次数 $\le m$ 的 Hilbert 空间值多项式 $p$ 有
$$
       \int(1-v^2)\|p'(v)\|^2 d\pi_n
             \le m(m+2n+1)\int\|p(v)\|^2d\pi_n .
$$
分部积分所得算子 $-(1-v^2)\partial_v^2+2(n+1)v\partial_v$ 在多项式空间对称，按单项式基为三角阵，对角为 $j(j+2n+1)$，即得此式。对每个输入向量用上述近似，先在 $1-v^2\ge e^{-6}$ 处去掉左侧的权。在其余区域，$\pi_n$ 质量至多 $C\sqrt n e^{-6n}$，直接用 $\|\partial_v T\|\le C n$。由 $w\partial T=\partial_v T$ 得 (4)。

## 用连续列代替单个逆平方根

置 $P=M+e^{-2n}1$。用新的无能量指标 $s\in(0,\infty)$ 及 Lebesgue 测度取
$$
        B_s=\mathcal V(1+sP)^{-1},\qquad
             B^*B=\int B_s^*B_s\,ds=M P^{-1}.
$$
这是严格收缩列，(2) 直接给成功率下界。因 $P$ 与内侧代数对易，列中每一项仍交换两副本，位置及内部旋转不变。用附加指标空间的任意可数正交基取分量即可回到可数列表。

具体的导数估计如下。写 $a=Cn/w$，由 (4)
$$
          \|\mathcal V P^{-1/2}\|\le1,\qquad
          \|(\partial\mathcal V)P^{-1/2}\|\le a,\qquad
          \|P^{-1/2}(\partial P)P^{-1/2}\|\le2a .
$$
求导 $B_s$。给输入 $x$，微分落在 $\mathcal V$ 的项，模至多 $a\|\sqrt P(1+sP)^{-1}x\|$。微分落在后因子时，出现
$$
     -s\mathcal V(1+sP)^{-1}\sqrt P
       \big[P^{-1/2}(\partial P)P^{-1/2}\big]\sqrt P(1+sP)^{-1}x .
$$
最前面的 $s\mathcal V(1+sP)^{-1}\sqrt P$ 范数至多一。两项合并后平方积分，用
$\int_0^\infty P(1+sP)^{-2}ds=1$，得 $\|\partial B\|\le3a$。每个固定 $n$ 有 $P\ge e^{-2n}1$，故在上述积分内求导也可直接用预解式在无穷远的一次衰减支配。由此得到 (3)。整个论证没有为正规化多付 $|\log\inf P|$ 的幂或对数因子。
