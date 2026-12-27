# 真实势差模平移差可在真二阶只付三次行和互距

**研究推导，待复核。** 取[完整行递推](register.md)及[一格压缩](delayed.md)，在两侧有同一固定倍对数时间的适用窗口，取到足以同时使用[局部加权](weighted.md)及[外圈真二阶](truth.md)。强调两端都是实际律，允许任意物理荷。以 $U=|a_0|+\delta$，$\delta=d^{\min(1,\rho/2)}$。有支撑半宽及模皆为 $d^{-o(1)}$ 的中心化实对称报告势 $T$，满足
$$
 \boxed{\qquad
     \|T\|_{2,q}+m_{r_*}(|T|)\le d^{-o(1)} U,\qquad
          r_*=d^{-o(1)} .
       \qquad}                                                      \tag{1}
$$
$T$ 仍具[全部低行及有号传播](canonical.md)，与 $\widehat V_0$ 之差由局部平移差、常数及一份可任意高次的真实一阶误差给出，原函数半宽 $d^{-o(1)}$、模至多 $d^{-C}$。原势模只在报告层上计，不声称每个归一程序在自由二阶中也有相同上盖。

## 取出一只可能过大的局部事件

任给充分小的 $\epsilon>0$，先取[同号组](lump.md)在参数 $\epsilon$ 下的 $T$。以下证明
$$
                         W=\max\{U,\|T\|_{2,q}\}
                                      \le d^{-5\epsilon} U .
$$
反设沿一列违反。由于 $U\le d^\kappa$，$q|T|\le d^{-o(1)}U$、$\|T\|_\infty\le d^{-o(1)}$，二阶按正负及二进高度分段，可以取
$$
          V=\{\pm T\in[u,2u)\},\qquad \pi=q(V),\qquad
            W d^{o(1)}\le u\sqrt\pi\le W .
                                                                    \tag{2}
$$
在这里第一项表示 $\log(W/(u\sqrt\pi))=o(L)$。只需 $u$ 介于 $W/4$ 与模上盖之间的层，较低处的二阶可直接舍去。尤其 $u>4 U d^{-2\epsilon}$，$\pi\le d^{4\epsilon}$ 且 $\pi\ge d^3$，均在足够晚时成立。

令 $H=\lfloor\pi^{-1/4}\rfloor$，$l$ 为 $L^2$ 的向上整取值，
$$
          C=B_{2H},\qquad I=B_{3H+2l},\qquad
            \Lambda=B_{8H},\qquad \mathcal O=\Lambda\setminus C,
             \qquad S=\sum_{i\in I}\tau_i T .
$$
以 $W\ge\delta$、(2) 和 $u\le d^{-o(1)}$，有 $H\le d^{-o(1)} W^{-1/2}$。故[整盒求和 (1)](shellsum.md)给 $\|S\|_{2,q}\le H^{3/2}W d^{-o(1)}$，并可在任意预定幂的小质量外给 $S$ 任意小负幂的模界。

[同号组下界 (2)](lump.md#结论)给
$$
                            \pm q(\mathbf1_V S)\ge(1-o(1))u\pi .
                                                                    \tag{3}
$$
逐项核对。含 $rU$ 的误差除以 $u\pi$ 后是 $d^{-o(1)}U^2/W^2$，其它小值处只付 $d^{-\epsilon-o(1)}U/u$。对于 $1<h<3$，
$$
       \frac{\delta^{2-h/3} H^{3-h}}u
            \le C\frac{\delta}{W}
                        \delta^{1-h/3}\pi^{(h-1)/4}.
$$
因 $W\le u\sqrt\pi\,d^{-o(1)}$，上式容许再乘 $d^{-o(1)}$。故每项都可略去。此处并未对整盒中除核心外的个别小值逐个按模求和。

## 在同一外圈下双抽样

给 $\mathcal O$ 的 $q$ 边缘，按它的后验独立抽 $y,y'$，用 $\mathbb E$ 表所得表对。记 $g=g_\Lambda$。本节证明
$$
        \mathbb E\big[\mathbf1_{V(y)}
           \{S(y)-S(y')-2g(y)+2g(y')\}\big]
                                                 =o(u\pi) .         \tag{4}
$$
把本层以下两类失败的并记为 $J$。

* $|g|>1/4$。
* 对 $i\in I$ 的各个相关本地盒，$p/q$ 有超出 $[1/2,2]$ 的情形。本地盒包括原 $\sharp$ 的各个半宽直到其 $O(L^2)$ 截断、半宽 $3l$ 的单律势、[地方试验](../trial/color.md)的 $J_i$ 及用到的固定偏移。可取每处 $L$ 的固定次幂个；这个选择不检查整个半宽 $H$ 盒的中间所有半径。

有
$$
 \begin{aligned}
        q(J)+q(g^2)&\le d^{-o(1)} H^3\delta^2,\\
        q(\mathbf1_V(\mathbf1_J+g^2))
                      &\le d^{-o(1)}\sqrt\pi\,\delta .
 \end{aligned}                                                       \tag{5}
$$
第一式由[覆盖数的平方上盖](../equator/sparse.md#结论)对二阶使用，或直接用[平方的局部估计](weighted.md#把平方交给本地量)给整盒；相关本地盒坏概率均为 $d^{-o(1)}\delta^2$。第二式由[加权标签二阶 (1)](weighted.md)，证明其末项可吸收只需 $\pi H^3\le1$ 及 $\delta^2 H^3\le d^{-o(1)}$。对另一份记录用[外圈真二阶 (1)](truth.md)和条件独立，
$$
       \mathbb E[\mathbf1_{V(y)}
                     (\mathbf1_{J(y')}+g(y')^2)]
         \le \|E_q[\mathbf1_V\mid\mathcal O]\|_2
                         \,C d^{-o(1)} H^{3/2}\delta
         \le d^{-o(1)}\pi^{1/2+\sigma}\delta .                       \tag{6}
$$
由 (2) 及反设，$\sqrt\pi\,\delta d^{-o(1)}\le d^{4\epsilon}u\pi$。因此在 (4) 内删去任一边的 $J$，用 (5)–(6) 付概率、[整盒固定矩](shellsum.md#近位成组)付 $S$ 的模，费用是 $o(u\pi)$。具体先截到 $d^{-\epsilon}$，取足够高固定矩使两边尾的真实一阶均小于 $d^{10}$ 即可。

两边留在 $J^c$ 时，表对子测度各边缘在 $p_\Lambda$、$q_\Lambda$ 下同时有常数支配。按[地方试验的单向式 (2)](../trial/bound.md)，各律、两种方向都用，得
$$
       \ell_\Lambda(y)-\ell_\Lambda(y')
         =\sum_{i\in I}\delta_{y,y'}\tau_i
                        (\Pi_{3l}^p F_p-\Pi_{3l}^q F_q)+O(d^M)
$$
除质量 $O(d^M)$ 外，$\ell_\Lambda=\log(p_\Lambda/q_\Lambda)$。实际半宽 $H$ 在固定幂范围，$l$ 可付所有这些幂。在各处本地好集，$\sharp$ 不改所留各层；按各侧势的指数尾、截幅及[局部代表](canonical.md#局部代表)的误差，右边可在一阶中改为 $S(y)-S(y')$，损失小于任意所需幂。所有局部平移差在两表上相减后求和为零，因为 $I$ 在 $C$ 外留足 $H$ 量级的边，远大于全部原函数半宽。特别并未仅用根梯度来辨认两总和。将 $\ell_\Lambda$ 两处都改为 $2g$，误差至多 $C g^2$，仍按 (5)–(6) 收费，得到 (4)。

## 只对第一份的线性项投到本地

仍用 $\mu=(p+q)/2$。按 $q_\Lambda=(1-g)\mu_\Lambda$，
$$
 \begin{aligned}
          q(\mathbf1_V g)
              &= E_\mu[\mathbf1_V g_V]-E_\mu[\mathbf1_V g^2]
                    = O(d^{-o(1)}\sqrt\pi\,\delta).
 \end{aligned}
$$
$g_V$ 表在给定本地读数后的标签均值。第一项用本地距离、Cauchy 及 $\mu(V)\le d^{-o(1)}(\pi+\delta^2)$，第二项用[加权二阶的证明](weighted.md#小盒位置的求和)，其中在整个混合律上也有相同上盖。$W\gg\delta$ 保证 $\delta^2\ll\pi$。另一槽的线性项和外圈上的原势总和则有
$$
       \left|\mathbb E\big[\mathbf1_{V(y)}
                       (S(y')-2g(y'))\big]\right|
           \le d^{-o(1)}\pi^{1/2+\sigma}(W+\delta)
                  =o(u\pi)
$$
由[外圈真二阶](truth.md#另控制大值处的上盖)、(5) 和整盒二阶。代回 (4) 与 (3) 矛盾。

于是对任意固定 $\epsilon$ 得所需二阶上盖。令 $\epsilon$ 充分慢趋零，同时要求各固定空间幂、模界及概率余量在相应大集合上成立，即得 (1)。本结果中仍有三次行的大小 $|a_0|$，并没有把它当作已受互距上盖。
