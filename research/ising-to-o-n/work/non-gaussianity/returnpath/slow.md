# 二荷时间慢时初图算子与普通时间的不等式

**研究推导，待复核。** 三维零场最近邻铁磁单位球面，固定有限整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)取[周期热力学极限](../../continuity/sphere.md)。记
$$
 \begin{gathered}
     z=s^1+\mathrm i s^2,\qquad X_R=\sum_{j\in Q_R}\langle z_0\bar z_j\rangle,
     \qquad g_R=\langle z_0\bar z_{Re_1}\rangle,\quad
                 b_R^2=\langle z_0^2\bar z_{Re_1}^2\rangle,\\
        x=\limsup_R\log_R X_R,\qquad p=\limsup_R\log_R(R^3 b_R).
 \end{gathered}
$$
在不要求磁上指数二的情形，[初图算子](initial.md)和[反向下界](../newton/trace.md)给出
$$
                 \boxed{\quad p<12/11
                    \quad\Longrightarrow\quad x\le2p-3/4 .\quad}   \tag{1}
$$
不需要 W。下文固定 $R$ 后取偶周期热力学上极限，$\lesssim_*$ 表允许乘任给正幂 $R^\epsilon$。

## 逐处只用二荷的分离代价

设 $p<12/11$，$\beta=3-p>21/11$。对[逐边逐处界](pair.md#结论)中一处有 $q\ge2$ 枚外接腿的分离标记，取分离半径 $h$，令 $a_h=X_h/h^3,\ B_h=\max_{l\le h}(l/h)^3 b_l,\ \theta_h=B_h/a_h$。每条磁边的权重在两端分摊后，该处收取
$$
             a_h^{q/2}\theta_h^{q-1}
                   \lesssim_q B_h^{q/2}\lesssim_* h^{-d_q},
                   \qquad d_q=q\beta/2 .                          \tag{2}
$$
若它与半径 $l$ 的另一处隔距为 $D\gtrsim\max(h,l)$，则在这条边上仍能多付 $C\sqrt{hl}/D$，因为 $a_D\lesssim (h/D)a_h$ 及对 $l$ 的同一式。所有这些估计在任意固定多项式大小盒内成立。

现在对[真迹初图算子 (1)](initial.md#结论)只改以下两个输入。

* [薄片位移](slab.md)用 $(4d_3+d_4)/5=8\beta/5>3$。两条角桥公共点的局部维数只须用 $3-4\beta/3<1$，由[分离矩的直接替换](asymmetric.md#顺接触列选择)得出。
* [按符号字取初末混合迹](../splice/word.md#混合迹)用 $(6d_3+d_4)/7=11\beta/7>3$。具体地，在该文 (6) 先用[末图方向的几何平均](mixed.md#先合末图的方向)，未乘初图七次的积分对每个分离点用 (2) 的 $d_3$，并保留逐条跨胞的额外比值。乘初图七次的积分用 $d_4$，另在辅助处用 $d_2=\beta$，故每次调号仍只付删步距离的 $2-\beta$ 次幂。该文 (7) 的选字和极大子胞抽样只用这些费用。由于 $11\beta/7>3$，调号率和掺入 (6) 的比例可先取小，保证抽取后的衰减幂严格大于三，跨距上仍有 $\rho^{c\sqrt m}$，$c>0$ 固定，$\rho=\min(1,\sqrt{hl}/D)$。

由此两项均对每个充分大的尺度成立，不需先找更大的历史纪录。对任意固定 $L,M,\epsilon>0$，在 $Q_{R^L}$ 内预定点端，给定平面平方振幅 $a$ 后在它的条件角图上读未归一普通桥 $P$。在 $P$ 留于此盒且 $V$ 为不同访问点的集合时，除去对 $a$ 平均后的联合质量 $O(R^{-M})$，有
$$
                 \|G_a|_{V\times V}\|_{\rm op}\le R^\epsilon .     \tag{3}
$$
这里 $G_a$ 为含实际半径的初图二点。应用所引[初图证明](initial.md#在另一条桥上选一条游程)时直接取 $S=R^K,\ K>10M+100L+100$ 即可。只在位移与混合迹使用了 $S$ 的分离估计，第二条角桥逃至盒外的部分仍付 $O(1/S)$。

## 在普通磁纪录上比较

取 $X_R\lesssim R^3g_R,\ X_R=R^{x+o(1)}$ 的[磁历史纪录子列](../newton/axis.md#指数)。若 $x\le p$，因 $p\ge1$ 已有 (1)。以下设 $x>p$，并取
$$
       A=\sqrt{a_R},\qquad y=0,\qquad
         F=\frac{1}{R^3 A}\mathbf1_{Q_{\lfloor R/4\rfloor}
                                          \setminus Q_{\lfloor R/8\rfloor}} .
$$
于是 $G(y,F)\asymp A$，下界由[转到最大坐标的反射](../onset/radial.md#最大坐标上的反射)及 $g_R\gtrsim a_R$ 给出。取 $P$ 为 $F\to F$，$\mathbb E_{\rm br}$ 为含 $a$ 的未归一积分，$b=a-T(P)$，设
$$
             f_j=G_b(j,y)/(b_j b_y)\quad(j\ne y),\qquad f_y=0 .
$$

有
$$
             A^2\lesssim_* \limsup_{\rm vol}
                     \mathbb E_{\rm br}\sum_{j\in V\cap Q_{R^{10}}} f_j^2 .
                                                                     \tag{4}
$$
确实[当前图与末图比较 (2)–(4)](../newton/trace.md#从当前角图向两侧比较)的证明可直接在本列用。这里说明各项余量。在 $F\to y$ 桥上，对初始 $G_a(y,F)$ 的积分留在 $Q_{C_0 R}$ 内仍至少为 $c A^2$，因为整条出盒的质量至多 $C g_R/(C_0 A)$，取 $C_0$ 足够大后用 Jensen。末值和显式端点项至多 $C B_R=o(A^2)$，只用该列的 $X_R\lesssim R^3g_R$ 及 $x>p$。于是同样切换为一条 $F\to F$ 桥上的 (2)。把该桥限于 $Q_{R^{10}}$，出盒质量 $O(R^{-10}/A^2)$，乘原时间积分的 $O(R^3)$ 后为 $o(A^2)$。在其余路径上用所引 (4) 及本页 (3)，最大对数可截为 $O(\log R)$，两种例外质量先取任意大的负幂。例外仍按原时间积分上界并入余量。就得到 (4)。

## 窗外直到多项式大盒

对 $j\ne y$，写 $P_n(j)=\langle z_j^{n+2}\bar z_y^n\bar z_F^2\rangle$，仍由[访问点换元 (6)](../newton/trace.md#去重访问点上的末图平方和)有
$$
      \mathbb E_{\rm br}\mathbf1_{\{j\in V\}} f_j^2
                             \lesssim P_1(j)^{2/3}P_2(j)^{1/3}.
$$
在 $|j-y|_\infty\le 4R$ 时，$D=|j-y|_\infty\wedge R$，用[同号点腿与窗腿 (6)](../newton/forward.md#物理表上的几种同号腿)上控两项。这里使用幂二包络也仍不超过 $C_* D^{-\beta}$，因为 $\beta<2$。由 $G(j,y)\gtrsim (R/D)A^2$，合计至多
$$
     C_*\sum_{D\le R\ {\rm 二进}}
          D^3 R^{-\beta} D^{-5\beta/3}
                      (D/R)^{1/3} A^{-2/3}
          \lesssim_* R^{3-8\beta/3} A^{-2/3}.
$$

对 $|j-y|_\infty\asymp D>4R$，$j$ 的全部 $n+2$ 根腿跨到 $D$ 量级的距离。$y$ 与窗位置至少相隔 $R/8$。按[逐边逐处 (1)](pair.md#结论)仅在 $j,y$ 两处计多荷，在 $j$ 取分离尺度 $cD$，在 $y$ 取 $cR$，有
$$
 \begin{aligned}
       P_n(j)&\lesssim_* A^{-2} a_D^{n+2}
                             \theta_D^{n+1}\theta_R^{n-1}\\
              &\lesssim_* (R/D)D^{-(n+1)\beta}
                                 (R^{-\beta}/A^2)^{n-1}.
 \end{aligned}
$$
这里 $a_D\lesssim (R/D)A^2$。因此外档之和至多
$$
       C_*\sum_{R\le D\le R^{10}\ {\rm 二进}}
             D^3 (R/D) D^{-7\beta/3}
                                R^{-\beta/3} A^{-2/3}
                   \lesssim_* R^{3-8\beta/3} A^{-2/3}.
$$
由 (4)，$A^{8/3}\lesssim_* R^{3-8\beta/3}$。代入 $A^2=R^{x-3+o(1)}$ 得 $4x\le 21-8\beta=8p-3$，即 (1)。
