# 光面上未涂抹磁场的二次型变换

**研究推导，待复核。** 取三维最近邻自由 XY 的 $\beta_\chi$ 磁场极限，二点为无接触纯幂，$1/2<\Delta<1$。使用[外楔交的光面测度](../action/moment.md)、[精确速度的能量域](../action/speed.md)及[单枚缩窗的切线作用 (1)](../action/contact.md#向光面缩窗)。不要求高阶精确尺度律。以下直接在能量形式域上取得光面每一点的恒等式，未把光面点场当成能作用于真空的 Hilbert 空间算子。

## 结论

用 $u=t+x,\ v=t-x,\ y=x_2$，$P=P_u,\ p=P_v,\ Q=\widehat Q=P_{y^2}$，取所有使下式有限的向量组成 $\mathcal D$，
$$
     \|\psi\|_{\mathcal D}^2=
           \|(1+p)\psi\|^2+
          \|P^{1/2}(1+p)^{1/2}\psi\|^2+
          \|Q^{1/2}(1+p)^{1/2}\psi\|^2 .                             \tag{1}
$$
$p$ 分别与其余两算子强对易。给定任意有 Lipschitz 一阶导数的实函数 $h$，记 $U_h=e^{-iP_h}$。该酉双向保持 $\mathcal D$，且对每个磁分量、每对 $\psi,\chi\in\mathcal D$ 和全部实 $v,y$，
$$
     \boxed{\quad
       \langle U_h^*\psi,\phi(0,v,y)U_h^*\chi\rangle
                    =\langle\psi,\phi(0,v-h(y),y)\chi\rangle .
     \quad}                                                          \tag{2}
$$
这里点场的三个自变量依次为 $u,v,y$。不在空间坐标上取导数，也没有只在去掉 $v$ 的零频后才作比较。

## 能量平衡

先去掉 (1) 中最后一项，记相应域为 $\mathcal D_0$。点场是 $\mathcal D_0$ 上连续的双线性读数，对点位置连续，范数上盖与位置无关。由[两端热界与点场](../modular/local.md#两端留白)和二点纯幂，
$$
       \|\mathbf1_{H\le L}\phi(z)\mathbf1_{H\le L}\|\le C L^\Delta\quad(L\ge1),
                         \qquad H=P+p .
$$
对每一个固定 Lorentz 变换，有限能带被送入一个仍有限的能带，故标量场协变性在这些矩阵元上由涂抹后缩窗成立。在 $P\le M,\ p\le N$ 的谱盒中同时对两端及点作一次真实 Lorentz 推进，可使两个上界都为 $\sqrt{MN}$。因此这个谱盒中对应上盖为 $C(MN)^{\Delta/2}$。对 $M,N$ 从一开始独立取二进谱段，比较任意两个盒时各方向取两端中较大的上限；该上限至多为两端上限之积。用 Cauchy 不等式对每端求和，因 $\Delta<1$，
$$
 \sum_{M,N}(MN)^{\Delta/2}\|\psi_{M,N}\|
       \lesssim \left(\sum_{M,N}MN\|\psi_{M,N}\|^2\right)^{1/2}
       \lesssim\|\psi\|_{\mathcal D_0}.
$$
这里 $\psi_{M,N}$ 为各段的正交分量。固定谱盒内的位置连续性来自平移的酉作用，绝对和给全域结论。

$U_h$ 与 $p,Q$ 交换。还有
$$
      P[U_h\psi]\ \le\ 2P[\psi]+C_h(p[\psi]+Q[\psi]) .                 \tag{3}
$$
确实，先用 $p$ 的有界谱带及有界光滑 $h$。由[能量相位 (1)](../action/speed.md#结论)的非负二次多项式，一次项由常数项和二次项的几何平均乘二控制，且 $|h'|^2\le C_h(1+y^2)$。逼近一般 $h$ 时可先乘 $\chi(y/n)$ 再光滑化，$\chi$ 于原点附近恒一且光滑紧支。函数有共同二次增长上界，导数有共同一次增长上界。由光面正测度的二次矩和 $Q$ 形式域稠密，酉强收敛，用形式下半连续性得 (3)。再去掉 $p$ 的截断。代入 $(1+p)^{1/2}\psi$ 并同时考虑 $-h$，得到域的双向保持。

## 反楔有界制备在图范数稠密

记 $W=\{u>0,\ v<0\}$，$\mathcal A=M(W)$。则
$$
          \{B\Omega\in\mathcal D:B\in\mathcal A'\}
                 \quad\text{在 }\mathcal D\text{ 中稠密}.              \tag{4}
$$
先只用 $\mathcal D_0$。反楔在 $u$ 负移、$v$ 正移下送入自身，故将 $B$ 按这两半轴上的光滑紧支核作平移平均，仍在 $\mathcal A'$ 内。在真空上作用是 $P,p$ 两个快速下降的 Fourier 乘子，固定核后从 Hilbert 空间到 $\mathcal D_0$ 有界。用反楔循环性，再使两个核趋于单位脉冲，就得 $\mathcal D_0$ 的稠密性。

取 $\chi_0\in C_c^\infty((0,1))$ 非负，积分一，
$$
      S_\epsilon=\int_0^1 \chi_0(t)e^{i\epsilon tQ}\,dt,\qquad
                     0<\epsilon\le1 .
$$
由[外楔交半侧包含](../action/moment.md)，$e^{is Q}$ 在 $s\ge0$ 时把 $\mathcal A'$ 共轭进自身，故 $S_\epsilon B\Omega$ 仍有反楔有界制备，可取弱算子积分。固定 $\epsilon$ 时，$S_\epsilon$ 从 $\mathcal D_0$ 有界到 $\mathcal D$。$Q^{1/2}$ 项用 $Q^{1/2} S_\epsilon$ 有界即可。为控制 $P^{1/2}$，写 $S_\epsilon=g(\sqrt\epsilon\sqrt Q)$，$g(x)=\int\chi_0(t)e^{it x^2}dt$ 为 Schwartz 函数。由[根号相位的能量界](../modular/oscillator.md#根号的有限传播)，
$$
     \|P^{1/2} e^{is\sqrt Q} w\|
                         \le \|P^{1/2}w\|+\tfrac12 |s|\|w\| .
$$
若先要求有界截断，则用 $\min(\sqrt Q,n)$ 再取下半连续极限。对 $g$ 作 Fourier 积分使 $P^{1/2}$ 的图范数有界，且与 $p$ 的权相容。

最后在任意固定 $\psi\in\mathcal D$ 上，$S_\epsilon\psi\to\psi$ 按 $\mathcal D$ 范数成立。事实上 $e^{isQ}$ 在该图范数强连续，$Q,p$ 项由交换给出；$P$ 项的范数连续用[能量二次式 (5)](../action/speed.md#抛物线)，弱收敛由闭性，故强收敛。先在 $\mathcal D_0$ 中逼近再施固定 $S_\epsilon$，最后送 $\epsilon\downarrow0$，得到 (4)。

## 从一侧切线到点

先设 $h\ge0$ 且 $v<0$。取实光滑 Gevrey 窗 $F(a,b,c)$，支在 $a>0,b<0$ 的紧子集，按
$$
                    (a,b,c)\longmapsto(\epsilon a,b,y+\sqrt\epsilon\,c)
$$
推出，记对应的磁场为 $X_\epsilon$。令 $l$ 为 $h$ 在 $y$ 处的仿射切线。$U_h X_\epsilon U_h^*$ 隶属 $\mathcal A$，因为 $\mathcal A_h\subset\mathcal A$。$U_l X_\epsilon U_l^*$ 对充分小的 $\epsilon$ 也隶属 $\mathcal A$，因为这是普通 Poincaré 变换，$u$ 不动，另外两坐标在极限为 $b-h(y)<0$ 和 $y$。因此对任意 $B\in\mathcal A'$，
$$
      \|(U_h X_\epsilon U_h^*-U_l X_\epsilon U_l^*)B\Omega\|
           \le C_{F,h}\|B\|\epsilon^{1-\Delta/2}.                     \tag{5}
$$
这里只把 $B$ 移到两项左侧，再用[单窗切线估计 (1)](../action/contact.md#向光面缩窗)。不要求 $l$ 在全轴都是 $h$ 的下界。

取右槽为 (4) 的任一向量，左槽任取 $\psi\in\mathcal D$。由点场的连续形式和 (3)，两项均可按窗积分取极限。这里使用的形式在右槽属于涂抹场算子域时与通常矩阵元相同，可先对左槽作有限能量截断，将自伴涂抹场移到左槽，再用形式连续性及能带核心。因此 (5) 给出 (2) 对任意 $b<0$ 涂抹，随后缩小 $b$ 窗至 $v$。用 (4) 及 (3) 延至全部右槽。

沿 $v$ 的平移与 $U_h$ 对易并保持 $\mathcal D$，故 (2) 对全部 $v$ 成立。由双向域保持，移项即得 $-h$ 的公式。任意一阶导数 Lipschitz 的实 $h$ 是两个同类非负函数之差，例如先加 $C(1+y^2)$。用光面群交换及加性即得全部结论。

(2) 只在同一光面上搬动真磁插入。它没有给出法向导数 $\partial_u\phi$ 的变换，不能直接把 $i[Q,P_u]$ 换作伸缩生成元。
