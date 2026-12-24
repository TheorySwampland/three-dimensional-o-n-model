# 整个坐标面的易轴线性响应

研究推导，待复核。三维零场最近邻铁磁 XY 的全格自由态记为 $\mu$，固定 $0<\beta<\beta_c$。这里的平面 $\Pi=\mathbb Z^2\times\{0\}$ 是加扰动的位置集，面外仍有三维耦合。设 $A_n=\{1,\ldots,n\}^2\times\{0\}$，
$$
 X_i=\cos\theta_i,\quad D_i=\cos 2\theta_i,\quad
 C(x)=\mu(X_0X_x),\quad
 B=\sum_{x\in\Pi} C(x)^2,\quad
 V=\sum_{x\in\Pi}\mu(D_0 D_x).
$$
由[内壳和](../../../ising-to-o-n/work/os/temperature.md#结论)得 $B<\infty$，由[倍荷比较](tilt.md#易轴与双层的压强不等式)得 $V\le2B$。对 $h,u\ge0$ 记
$$
 F(h,u)=\lim_{n\to\infty}\frac1{n^2}\log
           \mu\exp\Big(\sum_{i\in A_n} (hX_i+uD_i)\Big),
$$
即单点项中 $D_i$ 的系数为 $u$，对应前页 $X_i^2$ 的系数 $2u$，常数已去掉。以下同类面压强都可由 Ginibre 在不交方块上相乘取下界，按正方形铺砌得极限等于有限正方形的上确界。记 $M(h,u),Q(h,u)$ 为全平面分别加 $hX_i+uD_i$ 后面内一点的 $X,D$ 均值。它们可从自由盒单调取极限，在内点用固定小盒夹逼也可取面平均后送极限，故各自介于相应压强的左右导数之间。

## 结论

$$
 \boxed{\quad
 F(h,0)=o(h^{4/3}),\qquad
 F(0,u)=\tfrac12 V u^2+o(u^2),\qquad
 Q(0,u)=V u+o(u).
 \quad}                                                          \tag{1}
$$
这里精确到平面二荷方差系数。还有联合作用的结论，对任意固定 $A>0$，$0\le h\le A u^{3/2}$ 时一致有
$$
            F(h,u)=\tfrac12 V u^2+o(u^2),\qquad
            Q(h,u)=V u+o(u),\qquad M(h,u)=o(\sqrt u).               \tag{2}
$$
这些结论也适用于 $\beta_\chi\le\beta<\beta_c$ 中的温度。该条件下平面内的一荷磁化率无穷，在开区间内例如由[轴向二点下界](../../../ising-to-o-n/work/infrared/inverse.md#结论)即可看出。对 $\beta_\chi$ 本身，在这一假定下用 $G(x)\gtrsim(1+|x|)^{-2}$ 的[首次越界下界](../../../ising-to-o-n/work/infrared/scale.md)。

## 面场压强与体压强

以 $P(t)$ 表示各向同性全空间加齐次纵场 $t$ 的每点增压。对整数 $R\ge1$，
$$
                  F(h,0)\le \tfrac R2 P(2h/R)+C_\beta h^2 R .     \tag{3}
$$
把面场拆为从 $\Pi$ 到第 $R-1$ 层的均匀场 $h/R$ 和差额，取 Cauchy–Schwarz。对前项，有限集上齐次加场 $t$ 的对数增压至多是该集大小乘 $P(t)$，因为场导数在每点至多为全空间场下的磁化，积分即可。对差额，用各竖线上的最近邻一阶差分表示，流量绝对值至多 $h$，非零键至多 $n^2 R$。用[周期高斯支配](../../../ising-to-o-n/work/continuity/endpoint.md#周期盒的穿越)的实梯度源版本，任意实有限支撑键流 $f$ 有
$$
 \log\mu \exp\Big(\sum_{ij} f_{ij}(X_i-X_j)\Big)
               \le (2\beta)^{-1}\sum_{ij} f_{ij}^2.
$$
每键固定一个方向。这里在偶环面上先用高斯支配，再送边长到无穷，因无磁化时平移不变 Gibbs 态唯一，局部极限即自由态。除以面积即得 (3)。

由[体场五次方上界](../../../ising-to-o-n/work/xy-threshold/field.md#结论)有 $P(t)=o(t^{6/5})$。取 $R=\lceil\delta h^{-2/3}\rceil$，对每个固定 $\delta>0$，(3) 除以 $h^{4/3}$ 后的上极限至多为 $C_\beta\delta$。送 $\delta\downarrow0$，即得第一条，并有 $M(h,0)=o(h^{1/3})$。

## 面上的双层重叠

对两个独立副本置 $U_i=\cos(\theta_i-\theta'_i)$，记
$$
           P_2(t)=\lim_n n^{-2}\log\mu^{\otimes2}
                          \exp\Big(t\sum_{i\in A_n}U_i\Big).
$$
则
$$
                          P_2(t)= B t^2+o(t^2).                    \tag{4}
$$
确实 $\mu^{\otimes2}(U_0 U_x)=2C(x)^2$。在任意固定正方形内先二阶展开，再取正方形上确界，给出所需下界。

上界用[双层开路分段](tilt.md#只保留末两段的双层界)，但现在竖边只放在 $A_n$，两层的正场 $h$ 也只放在 $A_n$。记 $m=M(h,0)$，$\chi=m/h$。有限自由图内任意削弱历史中，水平段从 $x\in A_n$ 出发到 $y\in A_n$ 的单层权仍至多为 $C(x-y)$。乘终点削弱因子后只在 $A_n$ 求和，得到的行和仍至多为 $\chi$，因为这正是单层加场集合，适用该文所引的单层 Ward 公式。削弱图的场均值由 Ginibre 至多为 $m$。因此竖边强度为 $v$、$v\chi<1$ 时两端磁化至多为 $m/(1-v\chi)$。从一端至另一端的横向二点，无需换根，在最后两段及之间的竖边直接付 $v B$，其余成对的水平段及竖边各付 $(v\chi)^2$，得到横向二点上界 $vB/(1-(v\chi)^2)$。竖边点积随非负场递增，其正场值至多为两端磁化乘积加两倍横向二点。积分得
$$
              P_2(t)\le \frac{tm^2}{1-t\chi}
                            +2B\int_0^t\frac{v\,dv}{1-(v\chi)^2}.
$$
取 $h=t^{3/2}$。由第一节 $m=o(\sqrt t)$ 且 $t\chi=o(1)$，得到 (4)。

## 每一小块只保留一次插入

直接对 $D_i$ 用双层比较只会得到 $F(0,u)\le B u^2+o(u^2)$。为了取回 $V/2$，固定整数 $L\ge1$，将 $A_n$ 分成边长 $L$ 的方块，令 $n$ 沿 $L$ 的倍数趋于无穷。记
$$
 S_A=\sum_{i\in A}D_i,\quad T_A=\sum_{i\in A}U_i,
 \qquad b_L=\tfrac12\mu^{\otimes2} T_{A_L}^2,\qquad
 v_L=\tfrac12\mu S_{A_L}^2 .
$$
这里 $A$ 遍历各小块。则
$$
 \limsup_{u\downarrow0}\ \limsup_{n\to\infty}
  \frac1{n^2u^2}\log\mu\prod_A(1+u S_A)\le B-\frac{b_L}{L^2}.        \tag{5}
$$
证明先把每个 $S_A$ 换成 $T_A$，期望换成 $\mu^{\otimes2}$。由[任意整数荷上界](tilt.md#易轴与双层的压强不等式)，全部乘积逐项只增不减。另一方面在双层的指数里每块保留常数、一次和二次三项，所有乘积的期望均非负。给定取一次项的块集合后，由 Ginibre 把其余块的二次项单独取平均作为下界，因为各项都是非负系数的余弦和。由此
$$
 \mu^{\otimes2}\exp\Big(t\sum_{i\in A_n}U_i\Big)
 \ge (1+t^2b_L)^{n^2/L^2}\,
    \mu^{\otimes2}\prod_A\Big(1+\frac{t T_A}{1+t^2 b_L}\Big).
$$
取 $t/(1+t^2 b_L)=u$ 的小解，$t/u\to1$。由 (4) 即得 (5)。在 $L\to\infty$ 时 $b_L/L^2\to B$，故右端趋于零。

最后在原模型精确补入各块二阶项。固定 $0<\eta<1$，用
$$
       u S_A\le\log(1+u S_A)+\tfrac12 u^2 S_A^2+C_L u^3
$$
及 Hölder，分别取指数 $1+\eta$ 和 $q=(1+\eta)/\eta$。第一因子利用
$$
       (1+x)^{1+\eta}\le(1+(1+\eta)x)e^{C\eta x^2}
       \qquad(|x|\le1/4).
$$
该式直接从两边对数之差的二阶导数为 $O(\eta)$ 得到。用 (5) 后，第一因子在对数除以 $n^2u^2$ 下的两重上极限至多为 $(1+\eta)(B-b_L/L^2)+C_L\eta$。

第二因子满足
$$
 \limsup_{u\downarrow0}\ \limsup_{n\to\infty}
 \frac1{q n^2 u^2}\log\mu\exp\Big(\tfrac12 q u^2\sum_A S_A^2\Big)
                      \le \frac{v_L}{L^2}.
$$
事实上 $S_A^2$ 仍为有限的非负系数余弦和。加正参数 $w$ 后，各块的导数由三维全格上在每个格点都加 $w S_{A_L+x}^2$ 时的该块均值控制，直接用增项单调性。后一均值在 $w\downarrow0$ 时趋于 $2v_L$，因固定 $L$ 后齐次作用有限程，始终可取平移不变的自由极限，任何 $w\downarrow0$ 的聚点都是原作用的平移不变 Gibbs 态。对 $w$ 积分至 $q u^2/2$ 即可。此步固定 $q,L$，不要求平面扰动后的 Gibbs 态唯一。

先令 $\eta\downarrow0$，再送 $L\to\infty$，并用 $v_L/L^2\to V/2$，即得 $F(0,u)$ 所需的上界。下界与 (4) 相同，在任意固定小块内先做二阶展开即可。

## 联合场

对任意固定 $r>1$，取共轭指数 $r'$。由单调性与 Hölder，
$$
 F(0,u)\le F(h,u)\le r^{-1} F(0,ru)+(r')^{-1} F(r'h,0).
$$
在 $0\le h\le A u^{3/2}$ 上，最后一项是 $o(u^2)$，送 $r\downarrow1$ 即得 (2) 的压强式。用 $(1\pm\delta)u$ 处的割线夹住 $Q(h,u)$ 后再送 $\delta\downarrow0$，用 $h+u^{3/2}$ 处割线控制 $M(h,u)$，得到 (1)–(2) 的均值式。这里没有证明易轴只加在一个平面时，$M(0+,u)$ 有与 $\sqrt u$ 同阶的下界。全空间[易轴有序下界](../disorder/axis.md)的探索算法会访问面外振幅，不能直接删掉这些参数的导数。
