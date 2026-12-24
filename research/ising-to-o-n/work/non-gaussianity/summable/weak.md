# 把真空二荷的小指数矩传给任意远的一根磁腿

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，取[偶周期磁化率端点](../../continuity/endpoint.md)的平移不变态，先送热力学极限。固定有限 $N\ge3$，$z=s^1+\mathrm i s^2$，$V(u,v)=\langle z_u\bar z_v\rangle$，$g_l=V(0,l e_1)$，$b_l^2=\langle z_0^2\bar z_{l e_1}^2\rangle$。取
$$
            b_l\le C_0(s/l)^\rho b_s,\qquad 1\le l\le s,
                         \qquad 1<\rho<3/2 .                        \tag{1}
$$
用 $g=g_s,\ b=b_s$。由[普通比较 (1)](../twoplane/regular.md#结论)得 $g_l\lesssim(s/l)^\rho g$。具体在该式第一项用任一大于 $3/2$ 小于三的固定包络指数，所取包络在 $l$ 处由 (1) 至多 $C_0(s/l)^\rho b$。

## 结论

非负磁窗 $f$ 和非负二荷权 $h$ 支在 $Q_s$，设
$$
   f_i\le D/(s^3\sqrt g),\qquad h_i\le D/(s^3 b),\qquad
   Q=\sum_i h_i z_i^2,\qquad \sigma=\|Q\|_2,\qquad D\ge1 .
$$
$W$ 是[辅助反端的比较](../plateau/relay.md)中的远窗，按 $V(W,0)=\sqrt g$ 规范。设对所有非负权 $a$ 及 $p\ge2$ 有
$$
   \left\|\sum_i a_i z_i^2\right\|_p
               \le C_* p\left\|\sum_i a_i z_i^2\right\|_2 .          \tag{2}
$$
$N=3,4$ 时这由[两根轴的削弱](../radiallaw/pressure.md#结论)给出，因为 $\Re z_i^2,\Im z_i^2$ 均为两倍的旋转非对角元。$N\ge5$ 暂以 (2) 为条件。

取整数 $n\ge2$。有与 $D,n,s$ 及内外尺度之比无关的 $C$，使
$$
 \boxed{\qquad
 0\le\langle z_W\bar z_f |Q|^{2n}\rangle
        \le (C n)^{2n} D
              \big[\sigma^{2n}+D\sigma^{2n-1}+D^2\sigma^{2n-2}\big].
                  \qquad}                                          \tag{3}
$$
常数可依赖 (1)、(2) 及远窗的固定比较常数。尤其 $D$ 可随所选测试改变而不缩小指数半径。证明只使用 (2) 估计不含远腿的物理矩。

## 一次交换的三个输出

把 $\bar Q^n$ 的位置记为 $J=(y_1,\ldots,y_n)$，各付 $h_{y_j}$，允许位置重合。置 $P=z_W\bar z_f Q^n\prod_{j=1}^n\bar z_{y_j}^2$。记
$$
      d_j=\max\left(1,\min\left\{s,\min_{k\ne j}
                                      |y_j-y_k|_\infty\right\}\right).
$$
用[辅助反端](../plateau/relay.md)的 $u=\sum_j U_j$。第二表为 $z_u^n\prod_j\bar z_{y_j}$，在两表中各冻结每个 $j$ 的一枚共同反腿。对第一表的 $W$ 用[多标签交换](../reconnect/exchange.md#结论)，平方后用 Cauchy。若 $Q^n$ 尚未展开，先在每个单项式上作此操作，再用系数非负求和。用第二表新旧比值的三个上界后，$\langle P\rangle$ 至多为下列各项之和乘 $C^n$，编号的多项式也可并入该常数。

* 与第二表一枚 $u$ 交换，留下
  $$
           \left\langle z_{U_j}\bar z_f Q^n
                                    \prod_k\bar z_{y_k}^2\right\rangle
             \quad(1\le j\le n),\qquad
       0\le U_j\le \frac{C^n}{s d_j^2\sqrt g}\,\mathbf1_{y_j+Q_{d_j}} .
  $$
* 带走 $\bar z_f$，留下 $D\langle Q^n\prod_k\bar z_{y_k}^2\rangle$。
* 带走尚未冻结的 $\bar z_{y_j}$，留下
  $$
         \frac b{\sqrt g}(s/d_j)^{\rho-1}
              \left\langle\bar z_f Q^n\bar z_{y_j}
                                    \prod_{k\ne j}\bar z_{y_k}^2\right\rangle .
  $$

第二项已可直接对 $J$ 求和。另两项的尺度费用各只付一次，且同一个 $j$ 在其最近距离较小时必有另一枚反二荷靠近。

## 一对近邻的可和性

令 $I$ 是半径至多 $C_1 l$ 的盒，$1\le l\le s$，$C_1$ 固定。记 $a_i^I=\mathbf1_I(i)/(s^3\sqrt g)$，$Q_I=\sum_{i\in I}h_i z_i^2$。由轴值上界及 (1) 求和，再用磁矩和 (2)，对 $p\ge2$ 有
$$
 \begin{aligned}
    \|z_{a^I}\|_p&\lesssim\sqrt p\,(l/s)^{3-\rho/2},&
                \|z_f\|_p&\lesssim D\sqrt p,\\
    \|Q_I\|_p&\lesssim Dp(l/s)^{3-\rho},&
                  \|Q\|_p&\lesssim p\sigma.
 \end{aligned}                                                       \tag{4}
$$
这里二荷须 $2\rho<3$，普通磁窗用[实色 Wick 上界](../../continuity/real-wick.md)。对 $d_j$ 在 $s/2$ 以上的项，第一类直接把 $U_j$ 放至 $C^n a^{Q_{2s}}$，第三类把 $b h_{y_j}/\sqrt g$ 放至 $D a^{Q_s}_{y_j}$。由逐项非负可撤位置限制，再用 (4) 及 Hölder 即得 (3) 相应的前两项。

对其余位置取二进 $l$ 使 $l\le d_j<2l$。选一枚 $k\ne j$ 使 $|y_k-y_j|_\infty\le 2l$，可对所有这样的编号求和。用 $O((s/l)^3)$ 个半径 $O(l)$ 的盒 $I$ 覆盖，使 $y_j,y_k$ 及 $U_j$ 的支撑在同一盒。对第一类在盒内取 $U_j\le C^n (s/l)^2 a^I$，再去掉位置限制，局部两枚反二荷各用 $\bar Q_I$。对第三类取 $b h_{y_j}/\sqrt g\le D a^I_{y_j}$，只余一枚 $\bar Q_I$。所有这些放大先在非负展开中完成。于是除去 $C^n$ 和盒数，每盒的贡献至多分别为
$$
 \begin{aligned}
    &(s/l)^2
       \left|\left\langle z_{a^I}\bar z_f Q^n\bar Q^{n-2}
                                             \bar Q_I^2\right\rangle\right|,\\
    &D(s/l)^{\rho-1}
       \left|\left\langle \bar z_{a^I}\bar z_f Q^n\bar Q^{n-2}
                                              \bar Q_I\right\rangle\right| .
 \end{aligned}
$$
用共同阶数 $2n+2$ 的 Hölder 和 (4)，补回盒数后两行均至多
$$
      (Cn)^{2n}D^3\sigma^{2n-2}(l/s)^{4-5\rho/2}.
$$
这里至多多出 $n$ 的固定次幂，已吸收到 $C^{2n}$。按 (1) 指数严格为正。对 $l$ 求和即得 (3)，也包括 $d_j=1$ 的重合。

## 小实剂量和真实时间

记 $M=\Re Q$，$T(h)=\sum_i h_i T_i$，$q_*$ 为实际桥后余图，余图上的 $M$ 用实际半径。对 $t\ge0$，
$$
 \begin{aligned}
     \langle z_W\bar z_f e^{tM}\rangle
       &=\sum_{n\ge0}\frac{t^{2n}}{4^n(n!)^2}
                            \langle z_W\bar z_f |Q|^{2n}\rangle\\
       &=\int \cosh(tT(h))\langle e^{tM}\rangle_{q_*}\,d\mu_{Wf}.
 \end{aligned}                                                       \tag{5}
$$
第一行按平面旋转，第二行按[真实时间切口](../traceaxis/field.md#两个符号)。也可先对有限图逐阶积分再取极限。常数项由 $V(W,f)\lesssim D$ 控制。$n=1$ 时在固定 $y_1$ 仍用上面三类交换，取 $d_1=s$，或者在 (5) 的第二行用 $n=2$ 的系数控制二阶。后法中余图均值为零，四阶系数同时控制时间四次和余图四次，Cauchy 即可。因而当 $t\sigma$ 低于固定正常数时，(5) 有只依赖 $D,t,\sigma$ 上界和所留收敛裕量的统一上界。右边两因子都至少为一。这同时控制 $\int e^{tT(h)}\,d\mu_{Wf}$ 和余图指数项。
