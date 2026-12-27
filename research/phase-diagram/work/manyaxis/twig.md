# 换边树上任意实二次型的最优能量界

**研究推导，待复核。** 取[单列判据](column.md)中的 $d\ge3$。从有限树出发，每条树边可以独立换成一张有限零场铁磁两端图，内点与其余部分不共用。只在原树点上取实对称矩阵 $A$，不要求逐项非负或半正定。则
$$
 \boxed{\qquad
    \frac{d-1}{d}\operatorname{Var} C
            \le r_d^* E\|S-C I/d\|_{\rm HS}^2,\qquad
             r_d^*=\frac{2(d-1)}{d^2-2}<1 .
       \qquad}                                                      \tag{1}
$$
常数在普通三点树上已最优。各点真实半径可吸收进边和测试矩阵。本页依赖[任意两端图的角核对数凹性](../../../ising-to-o-n/work/longitudinal-zero/terminal.md)，与[换边树的有号矩阵界](../inequality/matrix.md)同样先压缩各个两端图，只需前两阶传递系数。这里同时允许 $A$ 的两个指标变化。

## 两端图的纵向方差

给定父点的单位向量 $p$，记子点向量为 $x$，$t=p\cdot x$。定义
$$
 \begin{gathered}
     g=Et,\qquad v=\operatorname{Var}t,\qquad
     u=E(1-t^2)/(d-1),\qquad h=1-du,\\
     E x=g p,\qquad E xx^{\mathsf T}=h pp^{\mathsf T}+u I.
 \end{gathered}
$$
其中 $g,h$ 是一、二阶球谐传递系数，$0\le g,h<1$。有
$$
                  \boxed{\quad
       v\le \frac{(d-1)u^2}{2-(d+2)u}.
                    \quad}                                         \tag{2}
$$
因 $u\le1/d$，分母为正。

两端测度是球面内积先验乘角核 $K(t)$。由上引对数凹性，与有相同 $g$ 的单边 $e^{Jt}$ 比较，前者的方差不大于后者。确实 $J\ge0$ 可由单边均值严格递增至一选出。两份归一化密度的差为正的集合是区间；若两者不同，由质量与均值一致，正区间两侧都须有负的部分。将密度差乘以在两端交点取零的首一二次多项式后积分，得到二阶矩差非正。固定 $g$ 时由 $1-g^2=v+(d-1)u$，$v$ 减小时 $u$ 增大，故只须对单边证明 (2)。

在单边上对 $t$ 的先验密度 $(1-t^2)^{(d-3)/2}$ 作分部得 $g=J u$。于是
$$
       g'=v=1-(d-1)u-g^2,\qquad J u'=v-u.
$$
令 $F(u)=(d-1)u^2/[2-(d+2)u]$。在 $J=0$ 有 $v=u=1/d<F(u)$。若在正点 $v=F(u)$，此处
$$
 \begin{aligned}
  J(v-F(u))'
    &=(u-v)(d-1+F'(u))-2g^2 v/u\\
    &=\frac{u^2(d-1)\,[3(d+1)(d+2)u^2-6(d+2)u+4]}
                        {((d+2)u-2)^3}<0 .
 \end{aligned}
$$
方括号的判别式是 $12(d+2)(2-d)<0$。故不可能从下方第一次到达等号，证得 (2)。

## 去掉一片叶子

根定树后，叶点 $x$ 在给定其余树点时服从上节的律，只依赖父点 $p$。考察 $S$ 中涉及该叶的部分，写成
$$
              x b^{\mathsf T}+b x^{\mathsf T}+\alpha xx^{\mathsf T},
$$
$b$ 为其它树点的确定线性组合，$\alpha=A_{xx}$。该部分条件均值是
$$
       g(p b^{\mathsf T}+b p^{\mathsf T})
                      +\alpha h pp^{\mathsf T}+\alpha u I .
$$
最后一项的迹是确定常数，无迹部分为零。故取条件均值后仍可在去叶树上使用同类实对称矩阵。

对矩阵 $B$ 记 $B^0=B-I\operatorname{tr}B/d$。令 $\xi=x-gp$，$b_\parallel=b\cdot p$，$b_\perp=b-b_\parallel p$，并写
$$
             a=E|\xi|^2=v+(d-1)u,\qquad
             H=E(\xi\cdot b)^2=v b_\parallel^2+u |b_\perp|^2.
$$
本节期望均给定其余树点。迹的条件方差为 $4H$。无迹部分的条件方差是
$$
 \begin{aligned}
  &E\left\|(\xi b^{\mathsf T}+b\xi^{\mathsf T})^0
                 +\alpha(xx^{\mathsf T}-E xx^{\mathsf T})\right\|_{\rm HS}^2\\
  &\qquad=2a|b|^2+(2-4/d)H
           +4\alpha g(d-1)u b_\parallel
           +\alpha^2(d-1)u(1+h).
 \end{aligned}
$$
交叉项用 $E[(xx^{\mathsf T}-E xx^{\mathsf T})\xi]=g(d-1)u p$。对 $\alpha$ 取极小后，$|b_\perp|^2$ 的系数至少为
$$
            2(d-1)u+(2-4/d)u=2(d^2-2)u/d.
$$
$b_\parallel^2$ 的系数为
$$
         \frac{4(d-1)}d v+
                2(d-1)u\frac{2v+(d-2)u}{1+h}
                            \ \ge\ 2(d^2-2)v/d .
$$
最后一步化为
$$
      v[2(d-2)-(d^2-2)u]\le(d-1)(d-2)u^2,
$$
由 (2) 即得。合起来，无迹部分的条件方差至少为 $2(d^2-2)H/d$，这就是条件波动的 (1)。再用方差分解，将条件均值的部分交给剩余树，逐叶消去即得。只剩一个点时迹为常数。

## 尖锐性

取父点 $p$ 和两个子点 $x,y$，普通单边均为 $J$，令
$$
    \xi=x-gp,\quad \eta=y-gp,\qquad
    S=\xi\eta^{\mathsf T}+\eta\xi^{\mathsf T}.
$$
这是原三点上的确定矩阵测试。给定 $p$ 后两增量独立且均值为零。故
$$
    \operatorname{Var} C=4H_*,
    \qquad E\|S^0\|^2=2a^2+(2-4/d)H_*,
    \qquad H_*=(d-1)u^2+v^2.
$$
当 $J\to\infty$，$u=g/J\to0$，由 (2) 有 $v=O(u^2)$，故 (1) 两侧去掉 $r_d^*$ 后的比值趋于 $2(d-1)/(d^2-2)$。

去叶时条件均值仍为确定系数的二次型，关键在于只经过一个父点。如果在一般图中逐点给定其余自旋，同一个条件方差比较仍成立，$p$ 此时取合场方向。但 $g,u,h$ 会依赖合场的模，条件均值的系数不再确定，上述归纳没有覆盖这种情况。
