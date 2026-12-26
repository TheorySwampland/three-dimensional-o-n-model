# 一种纯一次无迹作用产生的二荷热扰动

**格点构造，研究推导待复核。** 取三维最近邻自由 XY，临界点 $\beta_\chi$。存在一枚实三角多项式 $F_x$，只读 $x$ 和六个近邻，齐次依赖平移，属于[空间二类](../../ward/parity.md#三类块)，在内部同时反号及角反射下不变，满足
$$
                 E F_x=0,\qquad
         E F_x F_y=0\quad (|x-y|_\infty>1).
$$
记 $B_N=[0,N)^3$，$F_B=\sum_{x\in B}F_x$，$Z_B=\sum_{x\in B}\cos 2\theta_x$。对 $B=B_N$、所有充分小的实 $u$，有
$$
 \boxed{\begin{aligned}
   \log E e^{c u^2 Z_B}-C |B|u^4
       &\le \log E e^{u F_B}-\tfrac12u^2 E F_B^2\\
       &\le \log E e^{C u^2 Z_B}+C |B|u^4 .
 \end{aligned}}                                                     \tag{1}
$$
这两项比较本身不依赖标准柱曲率或全格距极限。$F_x$ 保持内部半周反号，**未要求**它在任意内部共同旋转下不变。因此下述例子不确定内部旋转不变的近邻无迹改强所能达到的幂次。

若有原标准柱曲率界，令 $l=\min\{r:\ u^4r^3Y_r\ge1\}$，$Y_r$ 为原二荷盒和。写 $p_F$ 为与 $F$ 对应的每点热力学对数配分，$\chi_F=\sum_y E F_0 F_y$，则
$$
         p_F(u)-p_F(0)-\tfrac12\chi_F u^2\asymp l^{-3}.             \tag{2}
$$
再假设非零全格距磁极限时，右侧为 $|u|^{6/(3-D_2)+o(1)}$。因此[无迹参数的压强界](balance.md)即使限于一枚**无二次附加作用的齐次三角多项式**，所给幂次的上确界也不能提高。

## 一个局部换元

记 $H=\beta_\chi\sum_{ij}\cos(\theta_i-\theta_j)$，以下只对有限指标求导，可先在任意包住 $B$ 与相邻点的有限自由盒中计算。写 $Z_x=\cos2\theta_x$，
$$
     A_x=\frac{Z_{x+e_1}+Z_{x-e_1}-Z_{x+e_2}-Z_{x-e_2}}4,\qquad
     q_l(a)=\frac{\int_0^a(1-t^2)^l\,dt}{\int_0^1(1-t^2)^l\,dt}.
$$
先选充分大的整数 $l$，再选充分大的偶整数 $k$，这两个数最终固定。置
$$
      b_x=\frac{\sin(k\theta_x)}k\,(1+Z_x)q_l(A_x),\qquad
      F_x=\partial_x b_x+b_x\partial_x H .                           \tag{3}
$$
$\partial_x$ 为单点角导数。因为 $A_x$ 对两张交换前两轴的面对角反射都为奇、对各坐标反射为偶，(3) 是空间二类。内部反号与反射性质由 $k$ 为偶数直接得到。分部积分给
$$
                  E F_x G=-E b_x\partial_x G
$$
对光滑柱函数成立，故有开头的两个矩等式。

将 $b$ 在 $B$ 外的分量改为零，$J_b=(\partial_y b_x)_{x,y\in B}$。作坐标变换
$$
                       T_u(\theta)=\theta+u b(\theta).
$$
固定外角后，这是 $B$ 的角环面微分同胚。事实上 $J_b$ 的最大绝对行和有一致界，在实提升上可由压缩迭代解逆，且与每圈的整数平移相容。令
$$
 \begin{aligned}
    A_2&=\tfrac12\nabla^2H[b,b]-\tfrac12\operatorname{Tr}J_b^2,\\
    A_3&=\tfrac16\nabla^3H[b,b,b]+\tfrac13\operatorname{Tr}J_b^3 .
 \end{aligned}
$$
由逐键 Taylor 及对数行列式幂级数，
$$
    H(T_u\theta)-H(\theta)+\log\det(I+uJ_b)
                        = u F_B+u^2 A_2+u^3 A_3+O(|B|u^4).
$$
行列式尾项用 $|\operatorname{Tr}J_b^j|\le |B|\|J_b\|_\infty^j$，矩阵范数取最大绝对行和。于是原配分 $E e^{u F_B}$ 在新坐标下恰等于
$$
           E\exp\{u^2 U+u^3 V+R_u\},\qquad
           U=-A_2,\quad V=\nabla A_2\cdot b-A_3,\quad
                        |R_u|\le C |B|u^4 .                        \tag{4}
$$
确实 $T_u^{-1}(\theta)=\theta-u b(\theta)+O(u^2)$ 逐点一致，$A_2,A_3$ 是 $|B|$ 项有界固定范围读数之和，所用有限阶导数也一致有界。公式可乘任意不读 $B$ 的可积测试。$\nabla A_2\cdot b$ 只在 $B$ 上求和。

对 $B_N$ 在前两轴间作空间交换，$U$ 不变，$V$ 变号。$U,V$ 均为内部同时反号偶，$E V=0$。对 (4) 展开二次项得到 $E U=\tfrac12 E F_B^2$。这些等式也可在全格直接按有限个角的 Gibbs 内核取换元。

## 二次项的低频部分

按首个指标 $x$ 将 $U$ 写成 $\sum_{x\in B}U_x$。有
$$
     U_x=\frac12(1+Z_x)^2 q_l(A_x)^2\cos^2(k\theta_x)
                                         +O_l(k^{-1}).              \tag{5}
$$
事实上对角 $\partial_x b_x=(1+Z_x)q_l(A_x)\cos(k\theta_x)+O(k^{-1})$，非对角每项 $O_l(k^{-1})$，$b_x=O(k^{-1})$。余项是模有界的固定范围半周偶项，允许在 $B$ 内沿不同位置保留不同邻项。

将 $U_x$ 与
$$
              U_x^0=\tfrac14(1+Z_x)^2
                   =\tfrac38+\tfrac12 Z_x+\tfrac18\cos4\theta_x
$$
比较。差可分成[低频替换 (2)](sensitivity.md#允许模大而条件平均小)允许的三种误差。

1. (5) 的余项模至多 $C_l/k$。
2. $\cos^2(k\theta_x)$ 中的非常数部分给一项 $A\,(1+Z_x)^2\cos(2k\theta_x)$，$A=q_l(A_x)^2/4$ 只用邻点。给定邻角时其条件均值与二荷场导数至多 $C/k$。
3. 剩下 $(q_l(A_x)^2-1)U_x^0$ 对七个自旋的独立 Haar 一阶绝对矩趋零，因为 $|q_l|\le1$，且 $q_l(a)\to\operatorname{sgn}(a)$ 于 $a\ne0$，$\Pr_{\rm Haar}(A_x=0)=0$。

由此对 $E_t$ 表示只加 $t Z_B$ 时，先定 $l$、再定 $k$，可使
$$
       |(E_t-E)(U_x-U_x^0)|\le \tfrac14 E_t Z_x
                         \quad(0\le t\le1).
$$
二荷场中 $E_t\cos4\theta_x\ge0$，见整荷余弦的非负展开。故
$$
                   (E_t-E)U\ge \tfrac14 E_t Z_B.                   \tag{6}
$$
同样，对任意 $w_{ij}\ge0$，各 $i,j$ 都距 $B$ 至少四格，令 $H_w=\sum w_{ij}\cos(\theta_i+\theta_j)$。在原图 $\cos4\theta_x$ 与 $H_w$ 正交，由整体转角不变性。用[同号二腿 (4)](sensitivity.md#允许模大而条件平均小)可在前述常数选择中同时保证
$$
                  E[(U-EU)H_w]\ge \tfrac14 E[Z_B H_w].             \tag{7}
$$

## 压强两侧

对 (4) 的 $V$ 用前两轴交换，有 $E e^{u^2 U+u^3 V}\ge E e^{u^2 U}$。取 $t=u^2/4$ 由 Jensen 和 (6)，
$$
    \log E e^{u^2(U-EU)}
      \ge \log E e^{tZ_B}+u^2(E_t-E)U-t E_t Z_B
      \ge \log E e^{t Z_B}.
$$
上界对 $U+uV$ 中每个中心的固定范围半周偶函数用[全阶二荷支配 (1)](double.md)。结合 (4) 就有 (1)。

令 $N\to\infty$，三项压力均由有限范围性存在，接触项按有限行和收敛。假设标准柱曲率有界，由[二荷场的增压 (3)](nematic.md)及 $Y_l\to\infty$ 知
$$
             P_2(c u^2)\asymp P_2(C u^2)\asymp l^{-3}
                                    \asymp u^4 Y_l\gg u^4 .
$$
固定倍数下的可比性直接从 $Y_l$ 单调及定义 $u^4 l^3Y_l\asymp1$ 得到，$Y_l$ 的发散见[二荷盒和下界](../drift/root.md)。故 (2) 成立。再加全格距前提，由[严格真二荷指数](../endpoint/coincidence.md)与正规变化得所称的幂。
