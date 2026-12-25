# 端点半径可以补满，且可只留最小直达线数

**研究推导，待复核。** 任意有界度、边强有界的有限零场铁磁球面图，$3\le N<\infty$。各点实际自旋 $s_x=\sqrt{q_x}\sigma_x$，$\sigma_x$ 是单位方向，$0<q_x\le1$。边强为 $J_{xy}$。固定异点 $i,j$，固定正整数 $m$，写 $z(P)=P^1+\mathrm i P^2$。置
$$
      A=\sum_{h\ne i,j}J_{ih}s_h,\qquad B=\sum_{h\ne i,j}J_{jh}s_h,
                 \qquad J=J_{ij} .
$$
下标 $0$ 表删去 $i,j$ 两点后的图。令 $P_k=\langle z(A)^k\overline{z(B)}^k\rangle_0$，$P_0=1$。有
$$
 \boxed{\quad
 U_m(q)=\frac{\langle z(s_i)^m\overline{z(s_j)}^m\rangle_q}{(q_i q_j)^m}
        \ \asymp\ \sum_{k=0}^m J^{m-k}P_k .
        \quad}                                                       \tag{1}
$$
零次幂一律为一。常数只依赖 $N,m$ 及耦合度 $\sup_x\sum_y J_{xy}$ 的上界。特别，$U_m$ 一致有界。任意改变两处端点的平方半径，$U_m$ 至多改变固定倍数。公式不需要给正边强设下界。其它点平方半径任意固定。

## 保留相同的两端接合

设 $r=\sqrt{q_iq_j}$，先把两处的单位方向固定为 $a,b$，写 $t=a\cdot b$。除以删图配分后的核为
$$
    Z(t)=e^{Jrt}
        \left\langle e^{\sqrt{q_i}\,a\cdot A+\sqrt{q_j}\,b\cdot B}\right\rangle_0
                =\sum_{l\ge0} c_l t^l .
$$
各 $c_l$ 非负。$Z(t)$ 在 $[-1,1]$ 上与一可比。按[未接两点的直达线 (5)](../../replica/through.md#零方向同时看到两边的平均)，
$\sum_{l\ge m}c_l\le Z(1)c_m/Z(0)$。
所引定理直接对吸收半径后的非负边强使用。对两份独立均匀方向，积分
$$
       \int z(a)^m\overline{z(b)}^m(a\cdot b)^l\,d\omega(a)d\omega(b)
$$
非负，至多一，$l<m$ 时为零，$l=m$ 时严格正。这可逐项展开内积再用同一实单项式的复矩和其共轭配对。零值由 $z$ 的平面总荷得出，正值可取第一坐标的 $m$ 次幂。计入外腿的 $r^m$ 和方向归一化后，左式的 $U_m(q)$ 与 $c_m/r^m$ 可比。

记 $d_k$ 为 $Z(t)$ 中除去直接边指数后的 $t^k$ 系数。只须证
$$
                          d_k\asymp_k r^k P_k .                      \tag{2}
$$
展开两颗星的作用，$A$ 有 $k+2u$ 个编号，$B$ 有 $k+2v$ 个编号。删图上的零场实配对展开把这些腿配成对。每个 $A$ 到 $B$ 的对产生 $t$，同侧配对产生一。因而 $d_k$ 只计恰有 $k$ 对跨侧的项。

固定具体的 $k$ 个 $A$ 编号和 $k$ 个 $B$ 编号，仅保留跨侧配对恰好使用它们的项。以两根复零向量 $e_1\pm\mathrm i e_2$ 分别读选中的两组，其余都用第三根实轴 $e_3$。选中腿与非选中腿因正交不能相配，选中腿同侧也不能相配。非选中腿还可能跨侧，给出额外非负项。因此所保留的系数和至多为
$$
     2^{-k}\left\langle z(A)^k\overline{z(B)}^k
                              (A^3)^{2u}(B^3)^{2v}\right\rangle_0
                        \le 2^{-k} C^{2u+2v}P_k .
$$
$A^3,B^3$ 在此表示第三分量。最后一步先给定第一平面以外的所有坐标，条件角图的任意平衡正负荷矩均非负，两处第三分量绝对值有统一上界。$u=v=0$ 时第一步恰为等式。正是这根空轴允许留下任意多的同侧返回而不损失 $P_k$。

选编号有 $\binom{k+2u}k\binom{k+2v}k$ 种，与指数阶乘相除，故
$$
 \frac{r^k P_k}{2^k(k!)^2}
 \le d_k \le
 \frac{r^k P_k}{2^k(k!)^2}
       \sum_{u,v\ge0}\frac{(C^2q_i)^u(C^2q_j)^v}{(2u)!(2v)!}.
$$
由此得 (2)。将 $c_m=\sum_{k=0}^m d_k (Jr)^{m-k}/(m-k)!$ 代回即可。空轴的使用需要 $N\ge3$。

## 两个幂次推论

在余图上有
$$
      \boxed{\qquad U_1(q)^4\lesssim U_2(q),\qquad
                    U_2(q)^{5/2}\lesssim U_3(q).\qquad}             \tag{3}
$$
由 (1) 同时把两端平方半径换成一，再用[同表一荷、二荷、三荷的比较](../response/all.md#两臂以后的二荷矩)，即在条件角图用双角比较并对振幅作 Jensen。最后用 (1) 换回。这比在原半径上直接用角矩不等式少了小余量的逆幂。它不允许改变两端以外的半径。
