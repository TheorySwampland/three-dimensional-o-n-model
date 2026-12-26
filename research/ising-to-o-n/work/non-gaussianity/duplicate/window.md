# 余图分块事件在小窗中强制的全阶下界

**研究推导，待复核。** 取[余图一访行](../continuation/link/response.md)的三维偶周期端点态、$N=3,4$、W、可积二荷纪录和全部场路设定。极限顺序是固定连续窗取热力学、格距极限，随后缩小连续窗。场路剂量参数 $s$ 在任一固定正紧区间内。若对某个 $\epsilon>0$，[分块事件](../continuation/link/copies.md)
$$
     A_2(\epsilon,\delta)
       =\{\exists(S_1,S_2):\ \min_j r(S_j)\ge\epsilon,\
                        \gamma(S_1,S_2)+\gamma(S_2,S_1)\le\delta\}
$$
满足
$$
          \lim_{\delta\downarrow0}\limsup_R
                          \Pr(A_2(\epsilon,\delta))>0,               \tag{1}
$$
则[双副本比较](square.md#扩大微小窗)中对任意 $r_n\downarrow0,g_n>0$ 满足 $G(r_n\cdot)/g_n\le U\in L^2_{\rm loc}$，均有
$$
                   \boxed{\quad M_{n,k}-B_{n,k}\to0
                       \quad\text{于 }L^1_{\rm loc},\quad k\ge1 .\quad}    \tag{2}
$$
这里 $r_n$ 是连续窗的半径，与场路余图上新桥端点的边缘 $r$ 分开。$M_{n,k}$ 为初图零场在同一颜色平面上各 $k$ 枚正负二荷的分离矩，$B_{n,k}$ 为两份独立磁场的同号平方之和的对应矩，均按小窗重新定标。以下先在分块事件上给余图的全阶下界，再用多个分开窗口的平均值传回零场。此法只需正的偶矩比较。

## 有限图上的高次正测试

取宏观开立方体内非负光滑紧支窗 $v$，记
$$
    Q_R(v)=\frac1{R^3b_R}\sum_i v(i/R)z_i^2,\quad
    L_k(a,v)=\langle|Q_R(v)|^{2k}\rangle_a,\qquad
    T_k(v)=\mathbb E|D^\circ(v)|^{2k} .
$$
$z$ 在余图 $a$ 中含实际半径。$D^\circ$ 用[双副本](square.md#逐阶比较)，核仍为连续的 $G$。于是 $T_1(v)=4\alpha^2\int v(x)G(x-y)^2v(y)\,dx\,dy$。给定任意一列窗和整数 $k_i\ge1$，
$$
          \mathbb E_{\mathcal B_s}\prod_i L_{k_i}(a,v_i)
                 \le\left\langle\prod_i |Q_R(v_i)|^{2k_i}\right\rangle_0 .
                                                                    \tag{3}
$$
按[有限图上乘积的方向](../continuation/link/boxes.md#有限图上乘积的方向)，在余图给定一个横向平面的平方振幅。$|Q_R(v_i)|^2$ 由非负系数整荷余弦相加而成，取正整数幂仍如此。用条件 XY 的 Ginibre 及振幅正关联将乘积移进同一次余图平均。再用该平面正交于场轴，求回所有旧桥，整项用一次两块反序即得 (3)。

## 余图上一次投影保留各阶

沿 (1) 取 $\delta_R\to0$、$R\to\infty$ 的子列使 $A=A_2(\epsilon,\delta_R)$ 的概率始终至少 $\eta>0$，下文均沿此列。对固定窗 $v$ 和 $k\ge1$，在 $A$ 上有
$$
 \begin{aligned}
 L_1(a,v)&\ge T_1(v)-o_{\Pr}(1),\\
 L_k(a,v)&\ge T_k(v)-2k\sqrt{T_{2k-1}(v)}
                  \sqrt{(L_1(a,v)-T_1(v))_+}-o_{\Pr}(1).
 \end{aligned}                                                       \tag{4}
$$
第一行是[两块的投影代价](../continuation/link/copies.md#分别投影)。为证明第二行，若不成立，可在违背该式固定正量的事件上，照同篇选出一列确定余表和见证分割，且 $L_1(a,v)\to l$ 有界，后者用 (3) 和初图固定窗矩界。在该列的进一步子列上，分块后的复磁窗分别除以 $\sqrt{\lambda_j}$，其协方差收敛到两份独立圆复高斯场的协方差。各固定阶矩也如此，因[指定配对误差 (1)](../arrival/linear.md#结论)适用于任意固定条数，分块磁窗受主特征窗固定倍支配，且 $V_a(F_R,F_R)\to1$、$d_a\to0$。

令 $H$ 为两份磁场各自乘积的有限线性组合，$H_a$ 为按所选分块和相同系数在余图的读数。由[同一投影计算](../continuation/link/copies.md#分别投影)，
$$
 \langle Q_R(v)\overline{H_a}\rangle_a\to
                   \mathbb E[D^\circ(v)\bar H],\qquad
 \langle|Q_R(v)-H_a|^2\rangle_a\to l-T_1(v)+\|D^\circ(v)-H\|_2^2 .
$$
先对 $|\,\cdot\,|^{2k}$ 用支撑仿射函数，再用 Cauchy，
$$
  L_k(a,v)\ \ge\ \langle|H_a|^{2k}\rangle_a
          -2k\sqrt{\langle|H_a|^{4k-2}\rangle_a}
                         \sqrt{\langle|Q_R(v)-H_a|^2\rangle_a}.
$$
先送格距，再令 $H$ 在二阶均值逼近 $D^\circ(v)$。二次高斯多项式的二阶逼近在所有固定阶范数也成立，用[对角化及指数界](../frequency/residual.md#阶乘增长)即可。因此下极限至少是 $T_k(v)-2k\sqrt{T_{2k-1}(v)}\sqrt{l-T_1(v)}$，得矛盾。这证明了 (4)，不要求余图给定分割以后有统一的张量高矩界。

## 判定正概率事件中的典型小窗

固定任意非负 $\phi\in C_c^\infty(\mathbb R^3)$。取宏观立方体内部的 $m$ 个互异中心 $z_j$，对充分大的 $n$ 置
$$
     v_{j,n}(u)=r_n^{-3}g_n^{-1}\phi((u-z_j)/r_n),\qquad
     H_{n,k}=\lim_R\langle|Q_R(v_{j,n})|^{2k}\rangle_0,\qquad
     T_{n,k}=T_k(v_{j,n}).
$$
两个极限读数都不依赖 $j$。由[可积纪录去对角](../polar/moment.md#极限的乘积)，它们恰分别是 $M_{n,k},B_{n,k}$ 对所有端点取同一 $\phi$ 的积分。按[局部可积支配](square.md#扩大微小窗)，固定 $k$ 时这两列有统一上界。

记 $Y_{R,n,k}=m^{-1}\sum_j|Q_R(v_{j,n})|^{2k}$。对每个固定整数 $q\ge1$，
$$
        \lim_{m\to\infty}\limsup_n\limsup_R
              \langle |Y_{R,n,k}-H_{n,k}|^q\rangle_0=0 .           \tag{5}
$$
确实先固定 $m,n$ 取极限，因而可在初图的无限体积平移不变态计算。该态[纯且平移混合](../../continuity/sphere.md#定理)，有[坐标与面对角反射正性](../../continuity/glue.md)。对每对不同中心，由[块最大相关 (1)](../../continuity/maximal.md) 及统一的 $H_{n,2k}$ 界，在格距极限后相应两项协方差绝对值至多为 $C_{\phi,k}r_n/|z_i-z_j|_\infty$。对角项一致有界，故 $n\to\infty$ 后二阶中心矩的上极限为 $O(1/m)$。用 Jensen 和 $H_{n,2kq}$ 界插值即得 (5)。

用 $\mathbb E_{A,J}$ 表在事件 $A$ 中取余表并独立取均匀编号 $J\in\{1,\ldots,m\}$。由 Jensen、(3) 和 $\Pr(A)\ge\eta$，
$$
 \mathbb E_{A,J} L_k(a,v_{J,n})
     \le \eta^{-1/q}\langle Y_{R,n,k}^q\rangle_0^{1/q}.
$$
因此
$$
 \limsup_{m\to\infty}\limsup_n\limsup_R
          \big(\mathbb E_{A,J}L_k(a,v_{J,n})-H_{n,k}\big)\le0 .     \tag{6}
$$
这里先对固定 $q$ 用 (5) 去掉中心涨落，再令 $q\to\infty$，才消去条件事件的概率代价。

初图 $K\le4\alpha^2G^2$ 给 $H_{n,1}\le T_{n,1}$。又由 (4) 第一行，固定 $m,n$ 时 $A$ 上 $L_1$ 距 $T_{n,1}$ 的负部期望趋零，因该负部有确定上界。代入 (6) 的 $k=1$，得
$$
 \limsup_{m\to\infty}\limsup_n\limsup_R
                  \mathbb E_{A,J}|L_1(a,v_{J,n})-T_{n,1}|=0 .
$$
在 (4) 第二行取条件期望，余下的负偏差仍有上界 $T_{n,k}$，固定 $m,n$ 即可去掉。再用上式及 $T_{n,2k-1}$ 一致有界，得
$$
 \liminf_{m\to\infty}\liminf_n\liminf_R
              \big(\mathbb E_{A,J}L_k(a,v_{J,n})-T_{n,k}\big)\ge0 .
$$
和 (6) 合并即为 $\liminf_n(H_{n,k}-T_{n,k})\ge0$。这是[双副本比较 (3)](square.md#扩大微小窗)所需下界，故有 (2)。

本页的 $\eta$ 可以任意小。未将固定余表的角关联随半径单调提升为全自旋模型的一般增边单调性。超出三、四分量时，(3) 和[一访行](../continuation/link/response.md)的输入仍有限制。
