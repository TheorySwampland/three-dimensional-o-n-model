# 换掉一条被动场路，把键差与被动场的关系改用二荷定标

研究推导，待复核。沿用[被动场的真实图](torque.md)，三、四分量，$h>0$，$t=0$，$\gamma=\kappa+q$。令 $z=X+\mathrm iY$，$\Sigma$ 表格点全一权。先在偶环面。这里不取[实际减键仍无序](../enhancement/interior.md)作前提。

## 一个保留长度的等式

记
$$
       H_L(q,h)=E[z_0 z_{e_1}\bar z_\Sigma^2].
$$
在带四枚实标签 $X_\Sigma X_0 Y_{e_1}Y_\Sigma$ 的真实配对图上取归一化概率，两个 $\Sigma$ 各自对全环面求和。记 $D_Y$ 为从 $Y_{e_1}$ 走到 $Y_\Sigma$ 的普通键副本步数，允许零步。则有
$$
 \boxed{\qquad
      h\chi_L(q,h)-m_L(q,h)
           = \frac34\, qh H_L(q,h)
                    E_{\rm pair}\left[(\kappa/\gamma)^{D_Y}\right].
       \qquad}                                                     \tag{1}
$$
由[带方向的 Ward 式 (3)](torque.md#带有方向的-ward-式)，只差核对
$$
      E[X_\Sigma X_0 Z_{e_1}]
          =h E[X_\Sigma X_0 Y_{e_1}Y_\Sigma]\,
                       E_{\rm pair}[(\kappa/\gamma)^{D_Y}] .
$$
在左侧实配对图，$Z_{e_1}$ 所在的路必到一枚被动场腿。抽出该腿，原格点留一个有标号端，将这一条开路全改成 $Y$ 色。其余场腿和闭圈不动。这正好与右侧两枚 $Y$ 标号间的路互逆。普通边先给总副本编号再指定颜色，颜色变化只改变每步系数。所在点抽出场腿的选择数恰抵消相应阶乘。每一点配对数不变，所以无径向费用。这是[厚层换色](../passage/belt.md)的单腿精确式。活动平面的共同转动与反号使
$8 E[X_\Sigma X_0 Y_{e_1}Y_\Sigma]=H_L$，按四阶张量的三种缩并直接得到。再对六方向求和即为 (1)。

## 允许两种键强和被动场的外腿估计

在各向同性零场 $\beta_*$ 取[二荷包络](../fieldpower/outer.md)的 $X_r,B(r),\theta_r=r^3 B(r)/X_r$，$3/2<\rho<3$ 固定。对充分小的 $u>0$ 设
$$
                 \Theta(u)=\min\big(\{1\}\cup
                         \{\theta_r:1\le r\le c u^{-\eta}\}\big),
$$
其中 $c,\eta>0$ 取充分小的固定常数。若
$$
        |\kappa-\beta_*|+q+h+L^{-1}\le u ,
$$
则
$$
                  H_L(q,h)\le C\Theta(u)\,\chi_L(q,h)^2 .            \tag{2}
$$

列出[外腿移入 (2)](../fieldpower/outer.md#两次使用同一枚外腿)在此采用的各处条件。把 $w=\Sigma$ 固定在**真实易面图**，不用引入共同被动鬼点。有限图对活动荷保持总荷平衡，且所有平衡矩有正展开。

* [多标签交换](../../../ising-to-o-n/work/large-charge/labelexchange.md#多标签交换)仍成立。三轴时原证明已容许任意纵场和弱于活动面的纵向键。四轴时在[逐点线段定位](../../../ising-to-o-n/work/large-charge/labelexchange.md#从一般分量定位到三分量)中，投到两根实轴的相互作用只给纵向键 $\kappa r_i r_j d_i\cdot d_j$ 与实场，满足绝对值不超过 $\gamma r_i r_j$，外场 $h$ 也只增加实纵场和常数。故三角与多标签式均保持。普通开路的各阶时间切口可在固定全部被动坐标后的条件圆周图上做，再以原边缘积分。时间在各点用实际剩余活动半径平方，故一访和奇数次切口的双荷都带实际半径幂，系数与[普通链的绝对时间](../../../ising-to-o-n/work/non-gaussianity/traceaxis/active.md#普通链的绝对时间)相同，单点总时间仍有固定上界。
* [一根弱腿的时间矩](../../../ising-to-o-n/work/non-gaussianity/twoplane/weak.md#从外端交换时保留小比例)只在不含 $w$ 的表用临界局部输入。这里在平移盒上与 $\beta_*$ 的参考态比较，每点相对熵上界仍为 $C u$，因为实际各键和被动场的变化量满足上面的条件。由[整盒输运](../sampling/sparse.md#结论)，直径 $O(r)$、标签数有界的这些局部矩，误差可取任意预定的 $\epsilon r^{-J}$，先按原文固定阶数及 $J$ 再缩小 $\eta,c$。故[弱腿一次矩的适用范围](../fieldpower/outer.md#弱腿一次矩的统一范围)中的所有局部估计都保留。含 $w$ 的矩只作标签交换和普通腿抽取，用的是原图的值。给定两份外腿时的近邻比较可照[实标签移动 (2)](../../../ising-to-o-n/work/non-gaussianity/twoplane/current.md#移动单个实标签)，仅多每处非负的 $Z$ 场，给普通符号加场后 Griffiths 仍成立，读数点的场腿数在给定奇偶后与普通边同样有一致一阶矩。
* 因此写 $f=E[z_i\bar z_\Sigma]=2\chi_L$，$H_{ab}(i)=E[z_i^2\bar z_a\bar z_b]$，三角式与弱腿一次矩仍给
$$
        H_{\Sigma\Sigma}(0)\,X_r/2
           \le4f\sum_{y\in Q_r}H_{\Sigma y}(0)
           \le C f^2 r^3 B(r).
$$
移一枚实标签回到原点可付 $H_L\le C H_{\Sigma\Sigma}(0)$。不使用 $\theta_r$ 时，同号两标记上界由[两荷稳定性](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)给 $H_{\Sigma\Sigma}(0)\le2 f^2$。取最小值得 (2)。

## 以二荷比扩大无序参数

取 $|\kappa-\beta_*|+q+h\le u/2$，令
$$
                  a=C q\Theta(u) S(h).
$$
$C$ 为充分大的固定常数。若 $a\le1/8$，则
$$
 \boxed{\begin{aligned}
       & S(h)\le\liminf_L\chi_L(q,h)\le\limsup_L\chi_L(q,h)
                                              \le(1+4a) S(h),\\
       & (1-4a)m(h)\le\liminf_L m_L(q,h)
                            \le\limsup_L m_L(q,h)\le m(h),\\
       & M_P(q,h)=0,\qquad M_P(q,0)\le 2m(h).
 \end{aligned}}                                                     \tag{3}
$$
确实对 $0\le q'\le q$，取大周期使 $L^{-1}\le u/2$，用 (1)、(2) 和 $m_L(q',h)\le m_L(h)$，得到
$$
      1\le x=\chi_L(q',h)/S_L(h)
              \le 1+a_L x^2,\qquad a_L=C q\Theta(u)S_L(h).
$$
$0\le a_L<1/4$ 时，从 $q'=0$ 的 $x=1$ 连续出发，不能到达 $x=2$。故 $x\le1+4a_L$。由 (1) 还有 $m_L(q,h)\ge h\chi_L-C qh\Theta(u)\chi_L^2$。取极限及[压强割线](torque.md#保留被动场和撤去被动场)即得 (3)。

例如 $m_*(\kappa)=0,\ |\kappa-\beta_*|\le q$ 时，可取 $u=8q$，
$$
                h=C_d[q\Theta(8q)]^{d/(d-1)} ,\qquad d>135/7 .
$$
则 $M_P(q,h)=0$ 且 $M_P(q,0)\le C_d[q\Theta(8q)]^{1/(d-1)}$。特别当 $\Theta(u)\to0$，(3) 的可用区域允许 $qS(h)$ 无界。这里没有假设或证明 $\Theta(u)$ 必趋于零，也没有把非零被动场的无序当作零场无序。
