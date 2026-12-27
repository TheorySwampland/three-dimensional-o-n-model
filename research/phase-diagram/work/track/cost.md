# 严格易面下被动局部测试的方差

研究推导，待复核。取[实际平面参数](cut.md)，$3\le N<\infty$，给定被动实场允许任意方向。在偶周期上另加活动场 $t\sum X_i$，$0<t\le1$。记
$$
    \delta=u+\gamma-\kappa>0,\quad v_i=Q_i,\quad
    r_i=(1-|v_i|^2)^{1/2},\quad
    A=\sum_x F((v_{x+i})_{i\in D}).
$$
$D$ 为固定有限连通格点集，至少两点。$F$ 光滑，支在所有 $r_i\ge\epsilon>0$ 的内区。再把 $\alpha A$ 加到实际作用中，$\alpha$ 可正可负。常数可读 $F,D,\epsilon$ 和参数紧范围，$\gamma$ 有固定正底。则在 $|\alpha|\le c\delta$，所有足够大的偶周期上，
$$
 \boxed{\begin{aligned}
        V^{-1}\operatorname{Var} A &\le C\delta^{-1}t^{-2/3},\\
        \operatorname{Cov}(X)&\preceq E[YY^{\mathsf T}],\qquad
       V^{-1}\operatorname{Var}\sum_i X_i\le 1/t .
 \end{aligned}}                                                      \tag{1}
$$
$V$ 为格点数，$F$ 无须旋转不变或单调。若干固定测试可在同一邻域同时使用。原图没有加 $\alpha A$ 时，第一式对任意光滑的局部 $F$ 也成立，不要支撑截断。以下场记号 $h Z$ 中 $Z$ 只读 $Q$。

## 两次分部多留一项

给定 $v$，余角就是无其它单点势的活动圆周，定义
$$
   m_i=E[X_i\mid v],\quad M_{ij}=E[X_iX_j-Y_iY_j\mid v],\quad
                         D_0=mm^{\mathsf T}-M .
$$
$M$ 逐项非负，$D_0\succeq0$，$m_i=t\sum_j E[Y_iY_j\mid v]$。沿用[投影分部 (6)–(7)](../../../ising-to-o-n/work/center-kernel/projection.md#二两个分部积分式)，置
$$
 \begin{aligned}
 U(v)&=\sum_i(h Z_i-u|v_i|^2)+\alpha A,\qquad w_i=\partial_i\psi,\\
 g_i&=\operatorname{div}_i w_i+\partial_i U\cdot w_i
                  +\sum_{j\sim i}(\kappa w_i-\gamma w_j)\cdot v_j,\\
 \mathcal L\psi&=H-m^{\mathsf T}g,\qquad H=t\sum_i v_i\cdot w_i .
 \end{aligned}
$$
活动平面上的场处处严格正，$\psi$ 为光滑实函数。对任意光滑 $B(v)$，
$$
 E[B\mathcal L\psi]=E\sum_i m_i w_i\cdot\partial_i B,\qquad
 E[B(m_j H-(Mg)_j)]=E\sum_i M_{ij}w_i\cdot\partial_i B .
$$
这是逐点转动 $v_i$ 的一个分量和 $X_i$，第二式另插入 $X_j$ 再减去两处都换成 $Y$ 的式子。被动边的导数带 $\kappa w_i$，活动边带 $-\gamma w_i$，后者按被乘的活动端点改名就得到 $-\gamma w_j$。用两式展开平方，得
$$
 \begin{aligned}
 E(\mathcal L\psi)^2= E\bigg[&
   g^{\mathsf T}D_0 g+\sum_i t m_i|w_i|^2
                   +\sum_{ij}M_{ij}\|\partial_i\partial_j\psi\|_{\rm HS}^2\\
   &+\sum_{i\sim j}M_{ij}\{\kappa |w_i-w_j|^2+
                         (\gamma-\kappa)(|w_i|^2+|w_j|^2)\}\\
   &+2u\sum_i M_{ii}|w_i|^2-
                   \alpha\sum_{ij} M_{ij} w_i^{\mathsf T}
                                (\partial_i\partial_j A) w_j\bigg] . \tag{2}
 \end{aligned}
$$
边和只取一次，$ij$ 为全点对时按有序二重和。确实，对 $g_i$ 沿 $v_j$ 求导，除去把 $w$ 换成其导数的部分，留下相邻项 $\kappa w_i-\gamma w_j$ 和 $\partial_j\partial_i U$ 项。对 $w$ 本身的导数再用第二个分部式。其余各项即引文的同一计算。

写 $B_i=2u M_{ii}+(\gamma-\kappa)\sum_{j\sim i}M_{ij}$。每个可能贡献 $F$ 的二阶导数的平移盒内，均有
$$
              M_{ij}\le C M_{ii},\qquad B_i\ge c\delta M_{ii}
                 \qquad(i,j\text{ 在该平移盒内}).                   \tag{3}
$$
把场接至一共同角点，沿盒内的固定短路用[有界电荷的局部换位 (3)](../../../ising-to-o-n/work/embedding/energy.md#有界电荷的局部换位)移一枚正腿。条件边强在这里有正底，带回半径只改常数。取同盒一个邻点也给第二式。由于固定重叠数，(2) 的最后一项可用一半的 $\sum_i B_i |w_i|^2$ 吸收。因此 (2) 保留 $E[g^{\mathsf T}D_0g]$ 及 $E\sum_i B_i |w_i|^2/2$。

## 场导数和局部测试

$\mathcal L$ 的像在零均值空间稠密。这一步逐张有限图使用[原像的稠密性](../../../ising-to-o-n/work/center-kernel/projection.md#四像的稠密性)。其所需 $v$ 的密度光滑严格正，$m_i/r_i^2$ 在闭球乘积光滑严格正，因条件角级数对各半径只剩偶次，保留一条本点场腿即可。$A$ 只乘光滑正密度。提升算子和反射生成元不受改变。

于是由 $\mathcal L$ 的两次分部，任意实向量 $d$ 都满足
$$
   E[(d^{\mathsf T}m)\mathcal L\psi]=-E[d^{\mathsf T}D_0 g],
    \qquad
   \operatorname{Var}(d^{\mathsf T}m)\le E[d^{\mathsf T}D_0 d].
$$
末式用 Cauchy、(2) 和稠密性。这就是 (1) 第二行的矩阵比较，对全一向量再用活动转动。对 $A$ 则有
$$
              \operatorname{Var} A\le
                   2E\sum_i\frac{m_i^2}{B_i}|\partial_i A|^2 .      \tag{4}
$$
在条件角图，按[整数荷下界 (2)](../../../ising-to-o-n/work/embedding/charge-axis.md#整数电荷的二次幂下界)及在本点场边移动一枚荷，
$$
      M_{ii}\ge\max\{m_i^4/r_i^2,\ c t r_i^2 m_i\},\qquad
      \frac{m_i^2}{M_{ii}}\le C t^{-2/3}r_i^{-2/3}.                 \tag{5}
$$
第二项下界所用的换位常数至多 $C/(t r_i)$，因为所引局部换位证明在乘回边强后只需边强上界。最后取两种上界的几何平均，第一种取 $1/3$ 次。若 $\partial_i A\ne0$，可在相应盒用 (3)，且 $r_i\ge\epsilon$，得 (1)。

当 $\alpha=0$ 时可对不截断的光滑测试用 (4)。对相邻两点同样的换位给 $M_{ij}\ge c r_j^2 M_{ii}$，故 $B_i\ge c\delta M_{ii}\sum_{j\sim i}r_j^2$。$r_i^{-2/3}(\sum_{j\sim i}r_j^2)^{-1}$ 有一致有界期望，由一个星的条件密度和各 $r_j^2$ 在零附近有界的 Beta 先验即可。这里用到至少两名邻点。这样取得未截断版。
