# 逐团只留一次时，零点前缀单调

**研究推导，待复核。** 取有限零场铁磁 XY 图或其自由耗尽。写 $Z(f)=\sum_x f(x)z_x$，$z_x=e^{\mathrm i\theta_x}$，$V(f,g)=\mathbb E Z(f)\overline{Z(g)}$。非负窗可任意分成有限和
$$
         f=\sum_i f_i,\qquad g=\sum_j g_j ,
$$
不要求各团支撑互斥。令 $w=t^2$，考虑两个函数
$$
  H=\mathbb E e^{t(Z(f)+\overline{Z(g)})},\qquad
  H_\pi=\mathbb E\prod_i(1+tZ(f_i))\prod_j(1+t\overline{Z(g_j)}) .
$$
每团在 $H_\pi$ 中至多出现一次。允许只对部分团替换，其余仍用指数。按[两荷源乘积](../source.md)记负实根的负倒数降序表为 $\lambda,\lambda^\pi$，计重数，补零。

## 格点定理

$H_\pi$ 也只有负实根。对任意细化 $\pi'$，即把各团进一步拆成非负和，有
$$
 \boxed{\quad
    \sum_{j\le m}\lambda_j\le
    \sum_{j\le m}\lambda^{\pi'}_j\le
    \sum_{j\le m}\lambda^\pi_j\qquad (m\ge1).
 \quad}                                                               \tag{1}
$$
在细化前后同一批团使用一次因子。写 $V=V(f,g)$、$v_i=V(f_i,g)$、$u_j=V(f,g_j)$。对任意拆分，
$$
 \begin{aligned}
 \|\lambda^\pi-\lambda\|_2^2
 &\le \|\lambda^\pi\|_2^2-\|\lambda\|_2^2=2[w^2](H-H_\pi)\\
 &\le \tfrac12\sum_i\mathbb E Z(f_i)^2\overline{Z(g)}^2
       +\tfrac12\sum_j\mathbb E Z(f)^2\overline{Z(g_j)}^2
 \le \sum_i v_i^2+\sum_j u_j^2 .                                    \tag{2}
 \end{aligned}
$$
各和只须取换成一次因子的团。特别是两端各拆到 $n$ 份二点行和相同，归一化首参数 $\lambda_1/V$ 的单侧误差至多 $\sqrt{2/n}$。可以同时让每端的团空间上有序，例如按一根坐标排序后逐点填满 $V/n$，必要时拆开边缘格点的权。

在三维最近邻自由态 $\beta_\chi$，若两组支撑的最小格距离 $L$ 趋于无穷且每团只含一个格点，另有
$$
                    \|\lambda^\pi-\lambda\|_2=o(V) .                 \tag{3}
$$
该小量对两组中的点数、权重及同组的内部几何一致。同一结论允许团的直径一致有界。

## 一团的一次截断

取[非负系数两荷源稳定多项式逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)，将不同团的振幅各自保留为一个变量。所得 $P$ 在所有变量实部正时无根，且每个单项式的正负总次数相等。实部可能为零的坐标用 Hurwitz，常数项为一。对变量 $z$ 只留常数和一次项的操作保持此性质。确实，固定其余变量在开右半平面中，$P(0)$ 不为零，$P'(0)/P(0)$ 是若干实部非负的数之和，故 $P(0)+zP'(0)$ 在右半平面无零点。这里 $P(0)$ 只把 $z$ 置零。

在任意阶段单独考虑正侧一团 $z$，其余正团统一振幅 $x$，负团统一振幅 $y$。取正侧总次数上界 $d$。如[双曲根](heat.md#两种独立称重)，
$$
                   Q(s,x,z)=s^d P(x,z,1/s)
$$
是关于 $(1,0,0)$ 双曲的齐次多项式。其在 $s,x,z$ 虚部均正时无根，由 $(x,z,1/s)\mapsto(-\mathrm i x,-\mathrm i z,\mathrm i/s)$ 即得。按[三变量 Lax 定理](https://people.orie.cornell.edu/aslewis/publications/05-lax.pdf#page=2)，有实对称矩阵
$$
                  Q(s,x,z)=\det(sI+xA+zB).
$$
$A,B$ 都半正定，因为 $Q(s,1,0),Q(s,0,1)$ 在 $s>0$ 均为正。取基使 $A$ 对角，令 $b_i=\sqrt{B_{ii}}$。在 $z$ 中只留一次就是将 $B$ 换成 $bb^t$。两式的常数与一次项相同，而替换后次数至多一。故截断前后的参数表分别是 $A+B$ 和 $A+bb^t$ 的特征值表。

有实半正定矩阵 $C$ 满足 $C_{ii}=1$、$C_{ij}b_i b_j=B_{ij}$，零行处补独立单位向量即可。逐项积映射 $T(X)=C\circ X$ 保正，固定单位阵，保持迹且关于迹配对自伴。于是
$$
       A+B=T(A+bb^t).
$$
取任意秩 $m$ 正交投影 $E$，$0\le T(E)\le I$ 且 $\operatorname{tr}T(E)=m$。故 $\operatorname{tr}(E(A+B))$ 至多为 $A+bb^t$ 的前 $m$ 个特征值之和。对 $E$ 取上确界证明一次截断的主序。只用了两组振幅与一个待截断团，无须多于三变量的确定性行列式表示。

负侧截断交换角色即可。若将若干子团并回一团，先令其振幅相同，再作一次截断，结果与直接合并相同。逐次应用上述论证，送多项式逼近及体积极限，紧一致收敛和局部零点计数给 (1)。同一证明适用于非负绝对可和窗，或磁场极限上的非负光滑紧支窗。

## 代价只读四阶

将 (1) 的前缀差对递减权 $\lambda_j$ 作分部求和，得 $\langle\lambda,\lambda^\pi-\lambda\rangle\ge0$，即 (2) 首个不等式。两函数的一次项均为 $V$，故二次对数系数给等式。二次项丢失的每个单项式至少保有某个正团的两次或某个负团的两次。按非负系数取并界，再用[复荷配对](../../dimer-hit/chain.md#xy-的单层界)，即得余式。若只有一个正团被换，四阶式中只留该正团一项，且相应并界也是等式。

最后，每个单点正团满足
$$
      \mathbb E Z(f_i)^2\overline{Z(g)}^2
                    \le \epsilon(L) v_i^2,\qquad \epsilon(L)\to0
$$
由[固定同号两腿的消失](../../xy-threshold/zero.md#定理)直接得到。团直径一致有界时，用[固定格盒的有限移荷比较](entrance.md#一组原格近腿)得到同式。负侧相同。因 $\sum_i v_i^2,\sum_j u_j^2\le V^2$，得 (3)。该结论用的是原格上的同号融合，因此即使某一连续极限在[再次点裂](collision.md)时保有非零的高荷矩，(3) 仍成立。

(1) 是细化时的全前缀单调性。取不同格距且将所有位置同步伸缩时，格点间的二点与高阶矩也在变化，尚不能只用 (1) 判定这一方向的符号。
