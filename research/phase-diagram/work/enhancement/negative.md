# 冻结平面的正矩转负矩

研究推导，待复核。沿用[被动平面减键](passive.md#不动活动平面的上尾比较)的有限图，实际抽表温度 $\beta$，第二块减键 $q$，抽表时的单点势 $s X_i^2$ 不动。无孤立点，最大度和普通键上下界固定。抽到 $a_i=|P_i|^2$ 后，在不必连通的固定子图 $D$ 上用
$$
   \sum_{ij\in D} J_{ij}\sqrt{a_i a_j}\cos(\theta_i-\theta_j)
    +\sum_{i\in D}(u_i a_i\cos^2\theta_i+h_i\sqrt{a_i}\cos\theta_i).
$$
系数非负有界，$J$ 不必同抽表温度一致。记 $X_i=\sqrt{a_i}\cos\theta_i$。$g(a)$ 取 $\langle X_x\rangle$ 或 $\langle X_xX_y\rangle$，后一种这里取零场。只要求 $g$ 在开方盒内严格正。

## 结论

对 $0\le q_0<q_2$，比较段在固定参数范围内，有 $c>0$，使 $0<d\le c(q_2-q_0)$ 时
$$
      \boxed{\qquad
        \lambda_{s,q_2}(g^{-d})\,\lambda_{s,q_0}(g^d)\le 1 .
                   \qquad}                                           \tag{1}
$$
常数不读图的大小、$x,y$ 的位置和距离、非零场的下界。下文的证明也适用于给定抽表图外任意两块半径后，两次比较在同一外半径上、每个受比较的点至少有一条内边的情形。此时 $q$ 只需减弱全部内边的被动块。条件密度的导数照常在全图上取，外半径始终固定。

## 对数的坐标代价

由圆周 Ginibre，$g$ 递增。还具有
$$
   0\le a_i\partial_i\log g\le C_0,\qquad
   0\le \partial_r g(r,w)\le C\partial_b g(b,w)
                    \quad (0<r\le1/4,\ 1/3\le b\le 1/2).            \tag{2}
$$
第二式中 $a_i=r$，其余表记为 $w$。[单步标记 (3)](../disorder/band.md#读一条带标记的路)给一腿的第一式，另加显式半径导数即可。两腿时标记 $x,y$ 相连路上的一条有向步 $j\to k$，除原二点后的费用至多
$$
    C K_{jk}\,G_{xj}G_{ky}/G_{xy}\le C' ,
$$
其中 $K_{jk}=J_{jk}\sqrt{a_j a_k}$，$G$ 是单位角纵向二点。确实前段与后段的分割和配分比导数与所引一腿证明相同。$G_{ab}G_{bc}\le G_{ac}$ 来自 Ginibre 对 $\cos\theta_a\cos\theta_b$ 和 $\cos\theta_b\cos\theta_c$ 的正关联，以及给定绝对余弦后用符号相关非负去掉 $\cos^2\theta_b$。又 $G_{jk}\ge c K_{jk}$。自环令 $j=k$ 即可。每点只有有界多项。第二式由[局部正系数 (4)](../disorder/sprinkle.md#辅助的径向权)，两腿的显式半径同样使乘回配分平方后的导数只有整数次幂。

## 低端的幂测试

置 $L=\log g$，$F=\operatorname{sgn}(z)g^z$，$0<|z|\le z_0<1$，其中 $C_0 z_0\le1/2$。对 $\lambda=\lambda_{s,q}$ 有
$$
  0\le\operatorname{Cov}_\lambda(F,L)
           \le C\sum_i\operatorname{Cov}_\lambda(F,\log a_i)
           \le C'\sum_e\operatorname{Cov}_\lambda(F,-H_e).            \tag{3}
$$
第一步上界是 (2) 与格条件，因为 $C_0\sum\log a_i-L$ 递增。有限图上 (2) 和单坐标条件密度界保证这些矩及一阶导数可积。下文处理第二步。

只列出补充[辅助权比较](../disorder/sprinkle.md#辅助的径向权)所需的细节。设 $P_r$ 为固定 $a_i=r$ 的其余表分布，$f(r)=P_r F(r,w)$ 递增。$a_i$ 边缘 $\xi$ 与均匀律密度一致可比，
$$
      \operatorname{Cov}(F,\log a_i)
       =\int_0^1 k(r) f'(r)\,dr,\quad
       k(r)=\operatorname{Cov}_\xi(\mathbf1_{a_i>r},\log a_i).
$$
在 $r\ge1/4$ 时 $k(r)\le C\operatorname{Cov}_\xi(\mathbf1_{a_i>r},a_i)$，在 $r<1/4$ 有 $k(r)\le C r(1+|\log r|)$。小端的 $f'$ 分成 $P_r\partial_r F$、活动配分导数的条件协方差、各被动边导数的条件协方差。所引证明把第二项界成 $C[f(1/2)-f(r)]$，只需 $F$ 递增，第三项积分后至多为 $C\sum_{e\ni i}\operatorname{Cov}(F,-H_e)$。这两步仍有效。第二项积分由 $C\operatorname{Cov}(F,a_i)$ 控制。

对第一项，固定 $w$，写 $g_*=g(1/2,w)$ 和 $\Delta=g_*-g(1/3,w)$。由 (2)，$r<1/4$ 时 $\partial_r g\le C\Delta$。还需 $g(r,w)\ge g_*-C_1\Delta$，对 $1/4\le r\le1/3$ 也用同一非负幂级数比较即可。若 $C_1\Delta\le g_*/2$，则
$$
     \partial_r F\le C|z|g_*^{z-1}\Delta
                      \le C[F(1/2,w)-F(1/3,w)] .
$$
否则由 $g(r,w)\ge (2r)^{C_0} g_*$ 及 (2)，
$$
     \partial_r F\le C|z| r^{-3/2} g_*^z
            \le C r^{-3/2}[F(1/2,w)-F(1/3,w)] .
$$
这个代价对 $k(r)\,dr$ 在零端可积。$P_r$ 与 $P_{1/3}$ 密度一致可比，后者对方括号取均值至多为 $f(1/2)-f(1/3)$。故第一项的积分仍由 $C\operatorname{Cov}(F,a_i)$ 控制。最后用[被动边的协方差 (2)](passive.md#不动活动平面的上尾比较)，得到 (3)。

## 穿过零阶矩

写 $K(q,z)=\log\lambda_{s,q}(g^z)$，$B(q)=-\lambda_{s,q}L$ 非负且不增。由 (3) 有某个 $c_1>0$ 使
$$
 \begin{cases}
    (\partial_q-c_1\partial_z)K(q,z)\ge c_1 B(q),& 0<z\le z_0,\\
    (\partial_q-c_1\partial_z)K(q,z)\le c_1 B(q),& -z_0\le z<0.
 \end{cases}
$$
取 $q_1=(q_0+q_2)/2$，$d=c_1(q_2-q_0)/2\le z_0$，必要时减小 $c_1$。沿直线 $z=c_1(q_1-q)$ 在两个半段积分，因 $K(q_1,0)=0$，
$$
        K(q_2,-d)\le d B(q_1)\le-K(q_0,d).
$$
这证明 (1)。较小 $d$ 亦可用 Hölder。
