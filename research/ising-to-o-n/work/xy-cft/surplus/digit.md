# 一个位置的任意进位

**研究推导，待复核。** 在[驻定形式后验](../relative/formal.md)的共形基场上，采用[未读正中央](../relative/lift.md)的固定通道。使用[平移商 (1)](../weakform/digit.md#平移在低能量商上的作用)中的全部假设与记号，尤其
$$
 \mathcal X=\mathcal S_\infty\otimes\mathcal A,\quad
 \mathfrak n^{m+1}=0,\quad
 \mathcal X_{\ge d}=\bigcap_{\lambda<d}\ker\mathscr J_\lambda,\quad
 L_\lambda=b^{-\lambda}U_\lambda .
$$
这里 $\mathcal S_\infty$ 取[所有有限矩及多项式层权](../relative/graded.md#按阶的空间)，输出半范数记为 $|\cdot|_u$，容许换用较强的输入半范数 $|\cdot|_v$。$U_\lambda$ 模 $\mathfrak n$ 为恒等。本文固定一条路径，不用公移挑位。对
$$
 B_e=\mathscr L\tau_e,\qquad
 z=\sum_{\ell=1}^t b^{\ell-1}e_\ell\in J_{b^t},
 \qquad e_\ell\in J_b,\qquad
 B(z,t)=B_{e_t}\cdots B_{e_1}=\mathscr L^t\tau_z,
$$
记 $\Gamma=\Gamma_0$ 为积分掉根字母的形式单点条件平均。取[通道的单个输入影响](../relative/reverse.md#擦去初始中心)
$\kappa=C b^{h_0-3}<1$，$\beta=-\log_b\kappa$。

## 不读被碰到的一个字母

对每个 $d\ge0$，一致于所有 $t,z$，
$$
  \boxed{\quad
   |\Gamma B(z,t)F|_u\le C(1+t)^m b^{-dt}|F|_v
                   \qquad(F\in\mathcal X_{\ge d}).
  \quad}                                                         \tag{1}
$$
没有对位串的限制。若 $d<\beta$，还可去掉左侧的 $\Gamma$。若 $d\ge\beta$，去掉 $\Gamma$ 后至少可把指数 $d$ 换成任意 $d'<\beta$。当 $e_t$ 是未读的一位时，去掉 $\Gamma$ 对任意 $d$ 都不用降指数。

先说明单点商的两个性质。令 $\mathcal N=\ker\Gamma$。有
$$
 B_e\mathcal N\subset\mathcal N,\qquad
 B_e\mathcal N=0\quad(K_0\text{ 不读 }A_e),\qquad
            \mathcal N\subset\bigcap_\lambda\ker\mathscr J_\lambda .
                                                                    \tag{2}
$$
第一项由[单点消去 (5)](../relative/formal.md#条件算子与两种消去)得到。若通道未读该位，保留根输出也能先给定其余细字母积分掉 $A_e$，各阶截断再取极限的论证相同。特别 $\mathscr L\mathcal N=0$。由 $\mathscr J_\lambda\mathscr L=L_\lambda\mathscr J_\lambda$ 且 $L_\lambda$ 可逆得最后一项。故 $\Gamma$ 保持全部形式能量读数，且
$$
       \Gamma B(z,t)=
       (\Gamma B_{e_t})\cdots(\Gamma B_{e_1})\Gamma .                \tag{3}
$$

### 实段

先证实部 $\Gamma^0\mathcal L^t\tau_z$ 的 (1)，此时 $m=0$。对实柱函数 $F$，半宽 $r$ 且 $J_\lambda F=0$ 于 $\lambda<d$。只要 $N=b^t\ge C(1+r)$，取 $x=z/N$，球 $D(x)$ 半径 $\delta$ 固定充分小，在终端坐标中至多碰到根输出的支撑。沿用[物理实现](../modulus/label.md#在真磁场上实现固定字母)和[单个格胞的分离 (4)](../modulus/packet.md#真实字母和局部物理变量的两种传播)。有精确等式
$$
  \Gamma^0\mathcal L^t\tau_z F
       =\Gamma^0\mathcal R\,
             \mathsf Q_{D(x)}\big((\bar F)_{1/N,x}\big).             \tag{4}
$$
$\bar F$ 为给定真磁场的均值，右侧先给定球面芽，再给定终端全部字母，最后清去根字母。确实同任意非根字母测试配对，产生这些字母的初始输入与 $F$ 所用输入不交。给定真场，内外私有数独立。所有非根输出均在球外，故可先作球面预测。这里允许 $x$ 任意贴近格胞的边缘，因为 $u_0<1/2$。

由[径向 $L^p$ 谱估计 (4)](../weakform/digit.md#实段的空格)，对任意有限 $p\ge2$，(4) 中球面变量的 $p$ 阶范数至多
$C_{p,d}((1+r)/N)^d\|F\|_p$，只用半径 $C'(1+r)/N$ 至 $\delta$ 之间的同心传播。其后 $\mathcal R$ 由[后验层尾 (5)](../modulus/label.md#后验的局部性)把一个稍高的实矩送入所需的全部层权，球面在固定盒内，常数与 $x$ 无关。最后 $\Gamma^0$ 连续。

$N<C(1+r)$ 时沿用[真实层尾 (5)](../relative/reverse.md#固定输入的空间层尾)的[有限矩版本](../relative/graded.md#反向指数收敛保留)。$\tau_z F$ 的输入上确界仍至多 $e^{C_p(1+r)^3}\|F\|_p$，输出半宽门槛为 $\lceil r/N\rceil+2$。到 $C'_p(1+r)^3$ 层用收缩，以后用指数尾，损失至多 $(1+r)$ 的固定幂。该多项式还可吸收 $N^d$。对任意实部输入，先把每个柱函数层减去[有限柱右逆](../relative/lift.md#实部的二阶估计)所给的低能坐标。因总减量为零，逐层求和即得所需估计。

### 带回根字母

实部中 $F\in\ker\Gamma^0$ 时，任意 $p>1$ 有
$$
             \|\mathcal L^t\tau_z F\|_p\le C\kappa^t\|F\|_p .         \tag{5}
$$
对 $t\ge1$ 和任意终端柱函数 $G$，先给定初始表，比较原来的 $E[G\mid A^0]$ 与把细位 $z$ 固定成指定字母后的均值。第二项与 $\tau_z F$ 配对恰为零。由[单路径似然比 (3)](../relative/reverse.md#擦去初始中心)，两项的差逐点至多 $C\kappa^t E[|G|\mid A^0]$。用 Hölder 即得 (5)。$t=0$ 显然。

实部全空间的粗界为 $|\mathcal L^t\tau_z F|_u\le C_u|F|_v$，不含 $t$，正是 (4) 后小 $N$ 情形的收缩与指数层尾论证，那里只在最后吸收 $N^d$ 时才用到小 $N$。逐输出层在 (5) 和粗界之间插值，任给 $\gamma<\beta$，在 $\ker\Gamma^0$ 上
$$
              |\mathcal L^t\tau_z F|_u\le C b^{-\gamma t}|F|_v .
$$
具体地，若 $|\cdot|_u$ 用 $p$ 阶矩和 $s$ 次层权，取 $l$ 充分大，粗界用 $(s+2)l$ 次层权和 $1/l$ 次幂，再逐层用 $(1+n)^{-2}$ 求和。

对实部一般输入，把 $B_e^0$ 依 $\Gamma^0\oplus(1-\Gamma^0)$ 作下三角分块，第一块按 (3)、(4) 有 $C b^{-dt}$ 的乘积上界，第二块有 $C b^{-\gamma t}$。非对角项处只有一次转换，每种 $e$ 都是固定连续算子。若 $d<\beta$ 取 $d<\gamma<\beta$，几何求和得全输出 (1)。若 $d\ge\beta$，可在 $\mathcal X_{\ge d'}$ 中使用前一结论。

### 形式段

记 $Q=\sum_{\lambda<d}\mathscr j_\lambda\mathscr J_\lambda$，$Q_0$ 为实部。由 (2) 及平移商，$B_e$ 和 $\Gamma B_e$ 均保持 $\ker Q$。用[幂零分段](../weakform/digit.md#幂零分段)的
$C=Q Q_0+(1-Q)(1-Q_0)$
共轭到 $\ker Q_0$。任意乘积中至多 $m$ 步严格升幂零阶，实段对 $\Gamma^0 B_e^0$ 由 (3)、(4) 给任意 $d$ 的指数，对 $B_e^0$ 本身可用任意 $d<\beta$。输入半范数只需调整有限次，总项数至多 $C_m(1+t)^m$。于是由 (3) 得 (1) 及其无 $\Gamma$ 版本。最末一位若不读，由 (2) 可在最末一步前加 $\Gamma$，只少算一步。
