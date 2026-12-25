# 用任意多个小窗排除三块分割

**研究推导，待复核。** 继承[分块估计](copies.md)的全部假设及记号。对任一非负非零 $\phi\in C_c^\infty(B(0,1))$，置
$$
    w_r(x)=r^{-3}\phi(x/r),\qquad
    c_\phi=\liminf_{r\downarrow0}
                 \mathcal K(w_r)/\mathcal C(w_r)\in[1,2].
$$
这里两型用平移不变核在全空间定义。上下界由[磁链 (3)](../../tensor/apply.md#结论)。则
$$
 \boxed{\quad
       m>c_\phi\quad\Longrightarrow\quad
       \lim_{\delta\downarrow0}\limsup_R
                   \Pr(A_m(\epsilon,\delta))=0\quad(\epsilon>0).
       \quad}                                                       \tag{1}
$$
故在 $N=3,4$、W 及可积二荷纪录下，总能排除三块。当存在两块瓶颈时，对**每一个**这样的 $\phi$ 都必须有 $\mathcal K(w_r)/\mathcal C(w_r)\to2$。不假设二荷核径向。

## 有限图上乘积的方向

固定非负测试 $w_1,\ldots,w_k$。在余图上有
$$
 \prod_i K_a(w_i)\le
       \left\langle\prod_i |Q(w_i)|^2\right\rangle_a .
$$
事实上先给定一个二维块的平方振幅。条件 XY 中每个因子是非负系数的整荷余弦之和，乘积也有同样形式。Ginibre 给出乘积下界及各条件均值对本块振幅的不减性，随后由[振幅格条件](../../../os/vector/cluster.md#振幅单调差与正链权)完成。半径表是确定的，故互补块半径按总平方半径减去该振幅计算即可。将平面取在场轴正交补，平均旧桥后恢复带场初图的横向矩。因互补块的条件场配分比随该振幅不增，按[两块反序](../weight/pole.md#与纵向场正交的两根轴)的同一证明，
$$
    \mathbb E_{\mathcal B_s}\prod_i K_a(w_i)\le
         \left\langle\prod_i |Q(w_i)|^2\right\rangle_0 .           \tag{2}
$$
这里必须对整个乘积用一次反序。

## 初图分离小窗的首项

在 $D$ 内取互异的固定点 $z_1,\ldots,z_k$，$w_i=w_r(\cdot-z_i)$。先送格距，再送 $r\downarrow0$。证明
$$
   \lim_R\left\langle\prod_i|Q(w_i)|^2\right\rangle_0
                    \le (1+o_r(1))\mathcal K(w_r)^k.               \tag{3}
$$
对固定 $r$，[联合矩与可积性](../../polar/moment.md#极限的乘积)允许对 $2k$ 个互异点的极限积分。记 $x_i,y_i$ 在第 $i$ 个球内，$G_{ij}=G(x_i-y_j)$，$K_i=K(x_i-y_i)$。异球 $G_{ij}$ 一致有界，同球 $G_{ii}\gtrsim 1/r$。用[同号卫星](../../frequency/permanent.md#同号卫星)的 $P=Z/\sqrt{g_R}$、$D_2=Z^2/b_R$ 记分离位置的场。取所有负二荷 $\bar D_2(y_i)$，所有正因子
$$
             P(x_i)+t a_i D_2(x_i),\qquad a_i=2\alpha G_{ii}^2/K_i .
$$
各组卫星只用权 $u/n$，每组 $n$ 颗。正因子和卫星的权可以分开选，因为两族中各自只作正数倍的变量代换。总次数 $k$ 的实稳定多项式 $\sum c_j t^j u^{k-j}$ 给
$$
                  c_k\le c_0[c_1/(k c_0)]^k .
$$
只需在右边依次取分离极限、同组卫星靠拢、$n\to\infty$，与引文一样。记 $A_i=2\alpha G_{ii}^2$，则
$$
     c_0=(1+o_r(1))\prod_i A_i,\qquad
     c_1=(1+o_r(1))\sum_i a_i K_i\prod_{j\ne i} A_j .
$$
确实在零次项中，每个负二荷换成 $\alpha\bar P^2$。完全同球的缩并要求各组恰一枚卫星，总系数一，每球两种接法。在一次项选中的球里可用两根磁腿作 Wick 缩并，另加与一枚负二荷的余核 $K-2\alpha^2 G^2$。完全同球时两者合为 $K_i$，其余各球仍各一枚卫星。一切跨球项在至少一个负端少一因子 $G_{jj}$，外来的磁线有界，跨球余核也有界。各负端至多两根磁线，余核计两根，$a_i$ 有正上下界，项数只依赖 $k$。因此相对误差对球内互异位置一致趋零，不需要同球点对的最小距离。

因 $a_i K_i=A_i$，有 $c_1/(kc_0)\to1$。左端 $c_k$ 恰为所求 $2k$ 点二荷矩乘 $\prod_i a_i$，故该矩至多 $(1+o_r(1))\prod_i K_i$。积分得 (3)。

## 极限顺序

令 $P_m$ 为 (1) 左侧概率的两次上极限。固定 $k,r$，对 $k$ 个测试同时用[分块下界 (1)](copies.md)，例外概率相加。由 (2)、(3) 并在固定 $r$ 时令下界误差趋零，
$$
             P_m[m\mathcal C(w_r)]^k
                      \le(1+o_r(1))\mathcal K(w_r)^k .
$$
沿取到下极限的半径送 $r\downarrow0$，得到 $P_m\le(c_\phi/m)^k$。最后才令 $k\to\infty$，证得 (1)。以上均允许 $s$ 在固定正紧区间任取。
