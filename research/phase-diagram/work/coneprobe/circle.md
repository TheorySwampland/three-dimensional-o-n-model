# 少于一份圈权时的正多边形反号

后续的[正多边形分组](polygon.md)已在行列式幂为一时给出一般形式轴反例。局部判据、特殊情形和条件推论保留。

研究推导，待复核。[补槽检验](rank.md)对应两根物理活动轴，行列式幂为一。若把它改成任意 $0<\alpha<1$，仍保留两个空间方向和一个时间方向，则一般不稳定。这个例子不涉及相图所需的 $\alpha=1$。

## 正多边形

无被动列，$C=\mathbf1\mathbf1^{\mathsf T}$，槽数 $n$。设 $a_j=R\,e^{2\pi\mathrm i j/n}$，取 $s_j=\operatorname{Re}a_j,\ k_j=\operatorname{Im}a_j$。在 $x=s,\ y=-s$ 处的[多项式](delete.md#一根只供开路使用的空间轴与一对变量的检验)为
$$
 F_\alpha=[z]\,\det(I-CZ)^{-\alpha}
                    e^{s^{\mathsf T} R_C s+k^{\mathsf T} R_C k}.
$$
若 $x,y$ 的实稳定性成立，则 $F_\alpha\ge0$。确实改为 $x=t\mathbf1+s,\ y=t\mathbf1-s$ 得偶的实根多项式，最高项 $(-1)^n t^{2n}$。

取标准圆复高斯 $G$，记 $\mathbb E\prod_j(|G+a_j|^2+u)=\sum_l c_l u^l$。则
$$
                     F_\alpha=\sum_{l=0}^n c_l(\alpha-1)_l
$$
用上升阶乘。确实两份空间均值列的高斯积分产生行列式幂一，额外行列式幂 $\alpha-1$ 对 $\sum z_i$ 的 $l$ 阶导数给 $(\alpha-1)_l$。该式为多项式恒等式，不用负形状的概率分布。常数项
$$
                       c_0=n!+R^{2n}
$$
因为整份乘积是 $|G^n-(-R)^n|^2$。其它项由各个子集上复多项式的平方范数至少为其常数项平方，得 $c_l\ge\binom nl R^{2(n-l)}$。

所有 $l\ge1$ 的上升阶乘均为负，$l\ge2$ 时模至少为 $(1-\alpha)\alpha (l-2)!$。取 $R^2=n/4$，$n\ge5$，只保留 $l=n-3$，有
$$
  \frac{F_\alpha}{n!}
      \le 1+\frac{(n/4)^n}{n!}
              -\frac{\alpha(1-\alpha)(n/4)^3}{6(n-3)(n-4)}<0
$$
于充分大的 $n$，因第二项趋零，末项无界。若要求严格正定，可给 $C$ 添小正对角。它的逆仍为非对角非正的矩阵。故至少补一份完整圈权是这种全场论证的必要条件。
