# 交换质量窗与外楔交的二次矩

**条件推导，待复核。** 三维零场自由 XY，$\beta_\chi$，取 W。只用[外楔交的半径 $R$ 和一次等距 $I$](../atlas/causal.md)。沿用[质量窗的记号](radial.md#质量变量的两个乘子)。这一页不需要弱交换子的界。

## 只在一枚磁腿上假定局域性

假设
$$
     \boxed{\qquad
          \langle RI f,RI g\rangle=0
         \quad\text{若 } f,g\in C_c^\infty(0,\infty)
                             \text{ 的质量支撑互离}.
       \qquad}                                                      \tag{1}
$$
例如，若 $\cos(t\sqrt Q)$ 相对 $\sqrt H$ 有任意一个有限速度，$Q=P_{y^2}$、$H=P_u$，则 (1) 成立。确实固定 $p>0,k$，对所给互离质量窗，取 $p,k$ 在该处的足够小共同邻域，使两份 $\sqrt H$ 支撑仍有正距。在这两槽之间余弦矩阵元于零附近为零，故 $Q$ 形式配对为零。两窗只需在 $\sqrt Q$ 域，按一次谱序这对所给磁窗及共同光滑紧支的 $p,k$ 因子成立。$pY^2$ 的形式由质量支撑互离自动消去，留下的就是 (1)。已知的[有限传播](../modular/oscillator.md#根号的有限传播)采用相反次序，尚未给出这里的条件。

在 (1) 下存在 $0\le c\le1$ 使
$$
                 \mathcal E(f,g)=c\langle\partial_m f,\partial_m g\rangle,
          \qquad b_o(s)\equiv c,\qquad \eta(1)\le 1-c .              \tag{2}
$$
$\eta$ 是[外整锥标准部分的联合谱律](../atlas/spectrum.md#结论)。因而若另有标准部分占满一次，或只在一列实频率上 $b_o(s)\to0$，则全部磁矩共形。不需偏移绝对一阶矩或某个物理速度常数的锐值。

证明如下。[质量差 (2)](radial.md#质量变量的两个乘子)的表示只用 W。求差的两项均在质量窗上局域，故 $D$ 的卷积核只支在零点。具体把一槽 $e^{-r}Tf$ 取成趋于原点质量的光滑近似恒等，另一槽任取离零的紧支光滑测试。由卷积的分布极限得到支撑结论。故 $D$ 是多项式，由偶性及实轴 $0\le D(s)\le s^2+\nu^2$ 可知次数至多二。又由 $D(z)=(z^2+\nu^2)(1-\langle u(\bar z+i),u(z+i)\rangle)$ 在 $|\Im z|<1$ 中全纯，必有 $D(i\nu)=0$。因此 $D(s)=c(s^2+\nu^2)$，第一式由 (2) 中的质量导数公式得到。

由 $u$ 的有界性和高度一上的范数 $\sqrt{1-c}$，Poisson 公式给 $\|u(z)\|\le\sqrt{1-c}$ 于 $\Im z\ge1$。对固定 $-\pi/2<\theta<\pi/2$，按[贴边角能量 (3)](../atlas/spectrum.md#结论)，
$$
        \int e^{-(\pi+2\theta)\lambda}\,d\eta
             =\lim_{Y\to\infty}\|u(iY e^{i\theta})\|^2\le 1-c .
$$
令 $\theta\downarrow-\pi/2$ 并用 Fatou 即得末式。

## 有限弱交换子下

有[一次质量的第二个带宽](radial.md#取得第二个带宽)时，(1) 等价于 $\rho$ 为常数。此时
$$
          \rho=4c,\qquad
          a(s)=c s,\qquad
          c_{\rm point}'(0)=-\ell c .
$$
这里 $c_{\rm point}$ 是[原点的两场系数](response.md)而非常数 $c$。正向直接代入 $D$。反向若 $\rho$ 为常数，$(1-\cosh(2x))\check D$ 只支于零，$\check D$ 的支撑也只在零。故 (1) 成立。

因此在有限弱交换子条件下，若磁场不共形且有 (1)，必有一个正比例的外整锥退化部分，同时原点运动方向的系数严格为负。这个分支在单纯的[质量与半径模型](product.md)中确实存在，尚需使用真实磁网的结构才能排除。
