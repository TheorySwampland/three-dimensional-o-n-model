# 同轴实场下中心化重叠的指数矩

**研究推导，待复核。** 有限铁磁球面图，任意整数 $N\ge2$，允许各点自旋乘确定正系数 $Y_i=b_i s_i$。取外场在第一轴，系数实。以下矩阵都按普通计数测度。写
$$
       X_i=Y_i-\langle Y_i\rangle,\qquad
       G_{ij}=\langle Y_i^2Y_j^2\rangle .
$$
上标 $2$ 是第二坐标。$G$ 是横向二点矩阵，给定其余坐标后的符号图表明它逐项非负。以下只用平面荷源稳定性。给中心化标签作一次截取可以免去行和中的对角项。

## 中心化单腿

固定 $n$ 个有区别的标号，其位置记作 $i_1,\ldots,i_n$，允许重合。给任意正数 $w_1,\ldots,w_n$，对任一固定实轴坐标 $a$ 有
$$
 \boxed{\qquad
     \left|\left\langle\prod_{j=1}^n X_{i_j}^a\right\rangle\right|
       \ \le\ C^n\prod_{j=1}^n
            \left(\sum_{l\ne j}G_{i_j i_l}\frac{w_j}{w_l}\right)^{1/2}.
      \qquad}                                                       \tag{1}
$$
$C$ 是数值常数。只排除编号相同的项。两个不同标号即使在同一格点也要计入行和。

取任意包含第一轴的坐标平面，写 $z_i=(Y_i^1+\mathrm i Y_i^a)/\sqrt2$，$a\ne1$。每根腿独立取 $Z_j=z_{i_j}$ 或 $-\bar z_{i_j}$。则
$$
            \left\langle\prod_j (1+u_j Z_j)\right\rangle
$$
是上半平面实稳定多项式。确实在[平面源的逼近系数](../../continuity/cone-source.md#平面荷的逼近系数)中，原正荷源取上半平面，负荷源取下半平面，见[实同号与异号插入](../continuation/decay/one.md#两种荷源独立变化)。第一轴的场只作实平移。给每枚标签用独立变量，先沿其方向作一次截取，再将未动变量特化在实边界。具体地，上半平面稳定的一元多项式 $P$ 有 $\Im(P'/P)\le0$，故 $P(0)+u P'(0)$ 对 $\Im u>0$ 稳定或为零，边界取值用极限。对所有标号逐个应用并通过逼近，常数项一排除恒零。无穷体积的固定观测窗也可用矩收敛取限。

记 $m_j=\langle Z_j\rangle\in\mathbb R$，作实分式线性代换 $u_j\mapsto u_j/(1-m_j u_j)$ 并清分母，得到实稳定式
$$
          F(u)=\left\langle\prod_j(1+u_j(Z_j-m_j))\right\rangle .
$$
常数项一，一次项为零。二次系数均非正，且绝对值不超过 $G_{i_j i_l}$。确实同号和异号系数分别为 $(L-G)/2,-(L+G)/2$，$L$ 为纵向中心协方差，由反射符号和[直接路比较 (1)](../../continuity/real-wick.md#被标记的一条路)可知 $|L_{ij}|\le G_{ij}$。

取 $a_j>0$，分解 $F(ta)=\prod_{r=1}^n(1+t\lambda_r)$，其中 $\lambda_r$ 实，次数不足时补零。则
$$
       \sum_r\lambda_r=0,\qquad
       \sum_r\lambda_r^2\le 2\sum_{j<l}a_j a_l G_{i_j i_l} .
$$
取 $a_j^{-2}=\epsilon+\sum_{l\ne j}G_{i_j i_l}w_j/w_l$。由 $2 a_j a_l\le a_j^2 w_j/w_l+a_l^2 w_l/w_j$，右边至多 $n$。故最高次项的绝对值至多一。令 $\epsilon\downarrow0$，再把任一纵向或横向中心读数拆成两根上述复标签的线性组合，即得 (1)。

## 同一图或两份独立图上的重叠

给定两份等长点表 $i_r,j_r$，$1\le r\le m$，它们可位于同一图。例如可取已有竖直耦合的双层图。取
$$
        B=\sum_r X_{i_r}\cdot X_{j_r},\qquad
        H_{rl}=\sum_{x\in(i_r,j_r),\,y\in(i_l,j_l)}G_{xy},\qquad
        b_0=\sum_r G_{i_r j_r},\qquad
        D=b_0+\|H\|_{\rm F}.
$$
点表有重合时按重数求和。则有
$$
 \boxed{\quad
          \|B\|_p\le C N p D\quad(p\ge1),\qquad
          \left\langle\exp\{c |B|/(ND)\}\right\rangle\le2 .
        \quad}                                                       \tag{2}
$$
$D=0$ 时只取第一式。若两份表来自两张独立的图，$b_0=0$，且 $H$ 为两份横向核之和。此时允许外场轴不同，还可将第二份中心读数先作任意固定正交变换，或只取任意两根轴的乘积，常数可依赖 $N$。

先取一轴、偶数幂 $p$。取正向量 $w$ 使 $H w\le\Lambda w$，$\Lambda=\|H\|_{\rm F}+\epsilon$，可用非负预解级数。将 $B$ 的这一轴分量的 $p$ 次幂展开，求和编号写作 $r_1,\dots,r_p$。对第 $s$ 处的两根标签都在 (1) 中取 $w_{r_s}$，则它们的两份行和均至多
$$
       G_{i_{r_s}j_{r_s}}+
               \sum_{l\ne s}H_{r_s r_l}\frac{w_{r_s}}{w_{r_l}} .
$$
故只需将这些括号的乘积求和，另付 $C^{2p}$。独立图上可分图应用 (1)，故独立图上选不同轴也成立。

展开为 $p^p$ 个映射 $\sigma:\{1,\ldots,p\}\to\{1,\ldots,p\}$，$s\mapsto s$ 选第一项，$s\mapsto l\ne s$ 选第二项中的相应项。对每个映射，先求和所有无入边的编号，逐层删除。每条删去的边至多付 $\Lambda$，由对称性和 $Hw\le\Lambda w$。最后剩下不交的有向圈。长 $k\ge2$ 的圈权中 $w$ 抵消，求和得 $\operatorname{tr} H^k\le\|H\|_{\rm F}^k$，长一的圈恰付 $b_0$。所以每个映射至多付 $(D+\epsilon)^p$，让 $\epsilon\downarrow0$ 即得一轴的偶次矩结论。任意 $p$ 向上取偶数，坐标求和用三角不等式，展开指数得 (2)。

这里去掉行和中同一编号的自配很重要。如果直接对原指数作实场上界，再用一般极化提取不同腿，会在长一的圈上多付单层磁核的迹。即使两份完全独立也会有这项。磁核的 Hilbert–Schmidt 范数有界并不控制该迹。

同样对任意实权 $a$ 和任一坐标 $j$ 有
$$
              \left\|\sum_i a_i X_i^j\right\|_p
                 \le C\sqrt{p\|G\|_{\rm F}}\ \|a\|_2 .             \tag{3}
$$
确实取偶数 $p$，在位置展开和上先用 Cauchy，权的一份平方和为 $\|a\|_2^{2p}$，另一份为 $p$ 腿矩的平方和。用 (1) 平方后对 $G$ 重复上述映射求和，此时没有长一的圈。取 $p$ 次根并向上取整即得。因而 (2) 允许每张表的中心另加确定误差，若两误差的二范数都不超过 $L$，则在 (2) 中把 $D$ 换为 $D+L^2$ 即可，另改常数。这里两份横向核都是 $H$ 中逐项非负的部分。
