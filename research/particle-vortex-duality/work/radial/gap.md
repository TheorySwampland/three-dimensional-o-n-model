# 荷曲率取等要求双腿可见的维数四自旋二

**条件定理，研究推导待复核。** 取三维最近邻自由 XY 的非高斯磁共形列 M，$1/2<h=\Delta<1$，另取 $B_J>0$。这一输入可由[计数判据](density.md)等给出，也可直接检验磁四点。本页不取标准柱曲率上界、应力四点 $B>0$ 或径向谱离散。采用[荷曲率](../../../ising-to-o-n/work/xy-cft/surface/curvature.md)的记号，$Z=(\Phi^1+\mathrm i\Phi^2)/\sqrt2$，$q=2h$，$L_k$ 为荷 $k$ 的径向谱底。

## 结论

若两枚普通磁腿的**中性对称**通道不能制备自旋二、初级维数恰为四的非零投影，则
$$
                \boxed{\qquad 0< L_{k+1}+L_{k-1}-2L_k\le1
                                    \qquad(k\ge1).\qquad}           \tag{1}
$$
因而各荷底层为单重标量初级，余谱至少高出该二阶差。这里只排除一个点谱读数，允许连续谱经过四、允许维数四的其它自旋、也允许与磁对无配对的同类初级。若已有[两个可见守恒流](../../../ising-to-o-n/work/xy-cft/surface/curvature.md)，则该页直接给出 (1)，无需此排除。下文还给出若曲率取等，所迫使的维数四系数的精确差。

## 取等时的近对

[可见内部流](../../../ising-to-o-n/work/xy-cft/pole/atom.md)给全部荷的谱底原子，[单重性](../../../ising-to-o-n/work/xy-cft/surface/simple.md)和[相邻转移](../../../ising-to-o-n/work/xy-cft/surface/adjacent.md)给所需端态。$L_2>2h$，见[实色近对 (1)](../../../ising-to-o-n/work/xy-cft/surface/color.md#近对实色端给任意共形子列的荷三严格谱隙)。若出现首次二阶差为零，记该荷为 $k\ge2$，三端态 $P,M,T$ 的荷依次为 $k-1,k,k+1$，能量公差为 $d$。

沿用[取等时的一阶形式 (2)](../../../ising-to-o-n/work/xy-cft/surface/curvature.md#取等时的一阶形式)的第一行。它由同一列的[两层实色消去](../../../ising-to-o-n/work/xy-cft/surface/color.md)得到，用到原子、单重性和相邻转移，没有用应力系数。令
$$
     z=e+\rho n,\quad w=e-\rho n,\quad |e|=|n|=1,
         \quad c=e\cdot n,\qquad 0<\rho<1/8 .
$$
以 $G(z,w)=|z-w|^{-q}$ 为单位，写
$$
      f_R=\langle R;Z(z)\bar Z(w);R\rangle/G(z,w)
                              \quad(R=P,M,T),\qquad
      u=(f_P+f_T)/2,\quad v=(f_P-f_T)/2,
$$
$$
      A=\frac{\langle P;Z(z) Z(w);T\rangle}
                            {\sqrt2 G(z,w)(|z||w|)^d}.
$$
上标 $\mathrm e,\mathrm o$ 表在 $c$ 变量的偶、奇部分。恒等式为
$$
        (f_M^{\mathrm e})^2-(u^{\mathrm e})^2+(v^{\mathrm e})^2
              -(f_M^{\mathrm o})^2+(u^{\mathrm o})^2-(v^{\mathrm o})^2
                                      = A^2 .                        \tag{2}
$$

使用[短边的外向量及球谐](../../../ising-to-o-n/work/xy-cft/surface/curvature.md#对称短边与有界外向量)。其中有界性可直接对两端的纯磁近似用[全同四簇](../../../ising-to-o-n/work/xy-cft/surface/congruent.md)和[两张切面](../../../ising-to-o-n/work/xy-cft/surface/buffer.md)；在本页只需已经取到的端态，不需要应力提供通量。对固定 $c$ 有
$$
      f_R^{\mathrm e}=1+g_R(\rho)+O(\rho^3),\qquad
      f_R^{\mathrm o}=\rho^2 J_R c+o(\rho^2),\qquad
      A=g_*(\rho)+O(\rho^3),
                                                               \tag{3}
$$
其中 $g_R,g_*=O(\rho^q)$。此处 $\mathrm e$ 部只须把角无关标量和非标量分开。荷零去真空及荷二的谱底至少 $q>1$，自旋二至少三。$A$ 分母的额外因子是 $1+O(\rho^2)$，所以没有在 $\rho^3$ 前增添角依赖。$J_R=4B_J k_R$ 使用[曲率页 (6)](../../../ising-to-o-n/work/xy-cft/surface/curvature.md#唯一两种临界角项)的内部流通量一条，不用该页给应力的另一条。$k_R$ 表 $R$ 的荷。特别
$$
                          J_M=J_u,\qquad J_v=-4B_J .
$$

## 四次的角差

由 (2) 与 (3)，$f_M^{\mathrm e}-u^{\mathrm e}=o(\rho^2)$。再取 $c_1^2\ne c_2^2$，以 $\delta f=f(c_1)-f(c_2)$ 表两角差。偶部中任意两份扣去真空后的乘积作角差都只有 $O(\rho^{q+3})=o(\rho^4)$，$\delta(A^2)$ 也如此。因此
$$
             \delta(f_M^{\mathrm e}-u^{\mathrm e})
                  =\tfrac12 J_v^2(c_1^2-c_2^2)\rho^4+o(\rho^4).
                                                               \tag{4}
$$
此处没有把 $o(\rho^2)$ 的奇部余项误用于五次，四次只需每份各自的 $o(\rho^2)$。

说明如何从该式读出精确能量四，即使有连续谱。固定 $0<\rho_0<1/8$，令 $s=\rho/\rho_0$。$f_R^{\mathrm e}$ 是关于 $s^D$ 的固定两向量配对，即一份有限实测度的积分 $\int s^a d\mu(a)$。若这种配对为 $O(s^p)$，则测度在 $[0,p)$ 为零。确实把 $e^{-a}$ 记为 $x$，在 $s=e^{-n}$ 取整数矩，Cauchy 变换 $\int(z-x)^{-1}d\mu$ 的无穷远级数便在 $|z|>e^{-p}$ 收敛。在实段 $x>e^{-p}$ 上延拓值为实，取虚部的 Poisson 核极限知该段无测度。若还有 $s^{-p}$ 乘原配对的极限，支撑已知后它正是 $p$ 处原子。

因此 $f_M^{\mathrm e}-u^{\mathrm e}$ 在精确维数二的标量系数为零。又由 (4)，$\delta(f_M^{\mathrm e}-u^{\mathrm e})$ 在精确能量四必给右端所示系数。该能量的非恒定偶角只能是自旋二。下面从中去掉可能的后裔。

* 自旋一及其他奇自旋初级的中性对称双腿配对都为零，由初级三点只依赖差和交换偶性。整个后裔块也为零。自旋二初级的一级后裔在此中心对称点裂中不出现。确实球心空间反演对可见自旋二初级为偶，对其每枚平移为奇。偶对的投影必须保持偶。
* 因非真空能量严格大于一，唯一余下的是维数二标量初级的二次平移。对每个这样的标量 $S$，配对 $\langle R; S(e);R\rangle=b_R(S)$ 在移动到 $x$ 时为 $|x|^{-2}b_R(S)$，由端态的等维标量律。后裔只对这个形状求导。双腿制备每份标量后裔的系数也等于初级的系数乘通用常数张量，由[后裔微分](harmonic.md#形式点裂为什么可随维数变化)即可。这里仅用标量维数二的前两级，Gram 逆存在，因二次平移的标量和无迹张量在两点核 $|x-y|^{-4}$ 上都不为零。也可直接注意，双腿所见维数二标量重数方向只有一个，因任意初级配对均为同一差幂乘一个线性泛函。所以 $M$ 与两端平均在标量系数上相等时，所有这些后裔的系数差也为零。

记 $C_R^{(4)}$ 为维数四**初级**在 $f_R^{\mathrm e}$ 中给出的 $\rho^4 P_2(c)$ 系数。由于 $P_2(c)=(3c^2-1)/2$，由 (4) 得必要条件
$$
      \boxed{\qquad
            C_M^{(4)}-\tfrac12(C_P^{(4)}+C_T^{(4)})
                      =J_v^2/3=16 B_J^2/3>0 .
                      \qquad}                                     \tag{5}
$$
若无该初级，或该原子对三个端态的系数差不为正，即得矛盾。于是所写的排除条件下 (1) 的严格下界成立。上界及各荷底层的谱隙由[二阶行列式 (3)](../../../ising-to-o-n/work/xy-cft/surface/determinant.md#谱底与第二个能量)给出。

本页不从各荷底层的间距反推应力或完整原流的初级律。它只用了一次已有磁模板的通量及双磁点的谱投影；这两者并不控制一般原流真空向量在正 Casimir 上的量。
