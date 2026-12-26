# 弱观测段的高精度切分只需固定半径比

**条件推导，待复核。** 在[单盒精度归约](reduced.md)的第二项里，高表的[有号加法](../exit/leaf.md#保留余差自身的因子)用到 $\Lambda=\log(1/D)$ 的正幂作为两端的半径比。若低精度的自然盒长 $R$ 已接近高表盒宽 $h$，这样的比例会挤掉低精度屏蔽的空间。以下在这段改用另一种加法。其高表误差只在严格低于二阶的范数中估计，经过真实的低剂量通道后恢复二阶且有严格高阶余量。

## 从小于二阶到二阶

在一张有限平坦表上，$X$ 是有界重叠的单位真磁窗，$Y=X+Z$，$Z$ 是标准高斯。低表为
$$
          W=T Y+(I-T^2)^{1/2}\xi,\qquad
                   T_{ii}=\sqrt{t_i},\quad 0\le t_i\le t .
$$
$\xi$ 独立标准高斯。设 $1<q=2\Delta<3/2$、$\beta=3-q$，标准柱曲率一致有界。若表在宽度 $h$ 的盒中，$m=1+h^3t^{3/\beta}$，则对任意固定 $1<p<2$、$2\le s<\infty$，只要 $t\le c_{p,s}$ 充分小，就有
$$
             \boxed{\quad
          \|\mathbb E[F(Y)\mid W]\|_s
                                 \le e^{C_{p,s}m}\|F\|_p .
              \quad}                                                \tag{1}
$$
右边只用高表的真实概率，允许 $F$ 依赖全部高精度坐标。$W$ 也可只保留确定的分量，由条件 Jensen 即得。

说明[任意秩后验平均](../exit/resample.md#处理大量弱报告)在此的指数。选固定偶数 $b>s$，令 $M=T X$，写 $\gamma$ 为低表的标准高斯参考，$P_T$ 为相关系数 $T$ 的高斯平均。条件于 $X$，记 $F_X(z)=F(X+z)$。分子和分母为
$$
      N(y)=\mathbb E_X
           \big[e^{y\cdot M-|M|^2/2}(P_T F_X)(y-M)\big],
                        \qquad f=d\mathcal L(W)/d\gamma .
$$
给任意向量 $a$，
$$
              \|(P_T g)(\,\cdot+a)\|_{b,\gamma}
                           \le e^{C_p|Ta|^2}\|g\|_{p,\gamma}.
$$
事实上取 $1<r<p$，平移条件高斯中的均值 $Ta$ 并用 Hölder，逐点上盖为 $e^{C_p |Ta|^2}(P_T|g|^r)^{1/r}$。再用 $p/r$ 到 $b/r$ 阶的高斯超收缩，只需 $t\le(p-r)/(b-r)$ 以及 $t\le1/2$。

取 $b$ 份独立的 $X$，分别用上标 $a$ 记。先对乘积完成高斯平方，再在高斯参考上用 Hölder 和上式，
$$
       \int |N|^b d\gamma
           \le \mathbb E\left[
             \exp\Big(\sum_{a<c}\langle M^a,M^c\rangle
                            +C_{p,b}\sum_a |T M^a|^2\Big)
                                  \prod_a\|F_{X^a}\|_{p,\gamma}\right].
$$

对最外层用 $p,p/(p-1)$ 的 Hölder。测试的 $p$ 次矩因独立性正好给 $\|F\|_p^b$。交叉内积的任意固定指数矩由[低剂量盒 (1)](../exit/chamber.md#自然尺度盒数)中放大精度的密度二阶矩上盖为 $e^{C m}$。另有
$$
                     \mathbb E e^{A |T M|^2}\le e^{C_A m}
$$
对每个固定 $A$ 成立。确实将表分为 $C m$ 个直径 $C t^{-1/\beta}$ 的盒，在一盒中 $t^2 t^{-3/\beta}\le1$，按[额外一次低振幅](../exit/resample.md#自然盒中的使用)取固定外部及逐色乘积即可。于是 $\|N\|_{b,\gamma}\le e^{C m}\|F\|_p$。由同一低剂量盒的负矩，
$$
      \int |N/f|^s f\,d\gamma
           \le \|N\|_{b,\gamma}^s
                     \left(\int f^{-(s-1)b/(b-s)}d\gamma\right)^{1-s/b}.
$$
证得 (1)。关键是 $p$ 可任意固定在一与二之间，所需的最大 $t$ 只依赖 $p,s$。

## 在弱观测段降阶

假定 $m=o(\Lambda)$，$t\to0$。$S=L\cup B\cup R$ 是高精度切分。采用[固定比例的高表条件 (1)](divide.md#固定比例的一次切分)，$B_\nu$ 为该文两份确定密度。对 $\nu=p,q$ 中任一份，记报告的高精度交错和为
$$
         Z_\nu=B_{\nu,S}-B_{\nu,LB}-B_{\nu,BR}+B_{\nu,B}.
$$
对任一固定 $1<r<2$ 有
$$
           \|Z_\nu\|_{r,\nu}
                 \le C \Lambda^C D^{2/r}+C D^{1+c}.                 \tag{2}
$$
确实[加法展开](divide.md#固定比例的一次切分)的有号部分给
$$
 |\ell-\ell_{LB}-\ell_{BR}+\ell_B|
         \le |\ell-\widetilde\ell|+
                           C(\ell_{LB}^2+\ell_{BR}^2+\ell_B^2).
$$
第一项二阶至多 $C D^2$，每份平方项含整表自身的平方在 $r$ 阶均至多 $C(\Lambda^C D)^{2/r}$，因为有界似然绝对值至多一。$p$ 侧另用 $v$ 的加法误差。这一证明没有把两个不同端点的有界似然当成独立变量。

因此按各自单场降精度，对某个 $c'>0$，
$$
                \boxed{\quad
       \|\mathbb E_\nu[Z_\nu\mid W_S]\|_2\le C D^{1+c'} .
                 \quad}                                             \tag{3}
$$
直接用 (1) 及 $e^{Cm}=D^{-o(1)}$。对 $q$ 一侧甚至整个 $B_{q,S}=\ell_S^2$ 在降精度后都有此界。用[对数幂阶数控制](logarithm.md)可立即在任意固定阶坐标导数上使用 (3)。由于邻近精度比例在固定范围内时 $m$ 仍是 $o(\Lambda)$，也可用[精度的短步差商](../exit/coarse.md#精度微分也保留同样的替换)。

## 两段几何

取 $0<\varepsilon<1/3$，$R=t^{-1/\beta}$。在[低表根替换](../exit/coarse.md#保留二阶的替换)中用半径 $c h$ 的短盒 $K$，$c>0$ 是充分小的固定常数。

* $h/R\ge\Lambda^\varepsilon$ 时，内切 $I$ 的半径可取 $c h\Lambda^{-\varepsilon/2}$，$IB$ 的半径取 $c h\Lambda^{-\varepsilon/4}$，$B$ 中再取两个分开的高精度子环。子环间的半径比至少为 $\Lambda$ 的固定正幂，而两种低精度投影增量中的间隙都含至少 $c'\Lambda^{\varepsilon/2}$ 个自然宽度。故原有高表加法和有距离衰减的投影条件可同时使用。
* $h/R\le\Lambda^\varepsilon$ 时，$m\le 1+\Lambda^{3\varepsilon}=o(\Lambda)$。内切和 $IB$ 半径都取 $h$ 的固定小倍数，使 $I, B, K\setminus IB$ 三段厚度都与 $h$ 可比。对整表 $S$ 和短盒 $K$ 各用 (3) 即可。确实原证明中高端加法余项只通过各自投影 $\Pi_J Z_\nu$ 出现，从未单独把 $Z_\nu$ 乘另一测试。因此高表的半径比可以固定，而[两项低表预测](../exit/coarse.md#参数和单场输入)各有 $c' h/R$ 个自然宽度。

上述选择只对 $S$ 内半盒的中心根使用，$h$ 的对数幂足够大时所有高精度子环都留有 $\Lambda^{H_0}$ 以上的宽度。若两场磁维数不同，分段可以按每份真实场分别取。这样当投影增量具有 $C h^C\exp(-c(h/R)^\rho)$ 级的估计，$\rho>0$，只须做到 $h/R=(\log\Lambda)^P$，$P>1/\rho$，便已得到[末段原函数](late.md)之前所需的任意固定对数负幂。这里指数估计在第一段须按实际的最小间隙与 $R$ 之比使用。投影及末段逐样本空间条件仍未由原格推出。
