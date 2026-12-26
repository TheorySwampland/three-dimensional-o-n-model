# 单份带源叠一份真空的合并开迹具有磁化率时间指数

**研究推导，待复核。** 用[稀疏壳](probe.md)的假设和记号。先在有限自由盒取两份独立物理有向流，第一份带源 $a-b$，第二份无源，各按自己的总质量归一。把第二份箭头反向后合并，在每点均匀配对入出半边，计入 $a,b$ 的两枚标号外腿，唯一开迹记为 $\gamma$。第二份也可不反向，律不变。整格读数先取盒穷竭。该开迹的[一访概率](../../infrared/sharpness/flow.md#通行点及其矩)是 $G(a-x)G(x-b)/G(a-b)$，不同于单份普通桥。

给每个点的每对接合以及一个空位分配参数全一的 Dirichlet 份额，各点独立。令 $\ell_x$ 为 $\gamma$ 在 $x$ 的接合份额和，$T=\sum_{x\in Q_R}\ell_x$，$N$ 为开迹在 $Q_R$ 中访问的不同点数，$L_\gamma$ 为其中的访问次数，首末位置均计入。对每个 $\delta>0$ 有
$$
 \boxed{\quad
       \Pr\{T\le R^{3-q-\delta}\}
                       \le C_\delta\exp[-c_\delta(\log R)^{1/3}] .
 \quad}                                                            \tag{1}
$$
这里 $R=|a-b|_\infty$，$q=2\Delta$。因 $T\le N\le L_\gamma$，(1) 亦给不同点数和访问次数的下尾。另一方面，对每个 $\delta>0$，
$$
       \Pr\{L_\gamma> R^{3-q+\delta}\}
                           \le C_\delta R^{-c_\delta}.                \tag{2}
$$
所以在 $Q_R$ 内三者取对数再除以 $\log R$ 均依概率趋于 $3-q$。下尾亦适用于全程，且可只计算 $R^\theta$ 与 $R^{\theta'}$ 之间的占据，只要 $\theta(3-q)>3-q-\delta$。

## 单次壳观测中的负号

令
$$
              T_j=\frac1{S_j}\sum_{x\in A_j}\ell_x .
$$
在每条闭圈上独立取一个公正符号，每点的空位独立取一个反正弦变量。以 $Z_j$ 记壳内闭圈及空位的份额乘相应变量后求和，再除以 $S_j$。给定所有轨道和份额，$Z_j$ 的每个混合单项式期望均非负。对多项式或指数检验 $F$ 有
$$
  \frac{\langle X_a(X_b\pm X_b')F(V_1,\ldots,V_m)\rangle}{K(a,b)}
              =\mathbb E_\gamma F(\pm T_1+Z_1,\ldots,\pm T_m+Z_m).
                                                                         \tag{3}
$$
左侧两份自旋独立。按[层间反对称二点](../../infrared/sharpness/short.md#两层的反对称二点函数)和[单纯形表示](../arm/segment.md#局部积分)，令 $\theta=\psi+\varphi,\theta'=\psi-\varphi$。两层交换把实坐标插入变成 $\frac12(X_a\pm X_a')(X_b\pm X_b')$。加号取 $\psi,\varphi$ 的余弦，减号取两者的正弦。$\psi$ 整体旋转后两种读数相同，$\varphi$ 各接合按实色配对，标号开迹必须是第一或第二色，闭圈独立公平选色。$s_x\cdot s'_x=\cos(2\varphi_x)$ 的各阶矩正是所述份额表示。两种符号取 $F=1$ 时总质量都是 $K(a,b)$，故归一得到 (3)。在有限盒先用同样的盒内归一，固定观测后取极限。固定两端时整格轨道没有无穷段，见[双真空及固定中性荷](../../embedding/association/alpha-prefix.md#轨道的两个速度)。

取 $0<\epsilon=c/\sqrt m$，$c$ 为足够小的固定正数。以 $\mathbb E_Z$ 表示只平均闭圈符号和空位，定义
$$
       Q_\gamma=\mathbb E_Z\prod_j(1-\epsilon T_j+\epsilon Z_j),
       \qquad D=\{\max_j\epsilon T_j>1/2\}.
$$
在 $D^c$ 上，由混合矩正性，
$$
             Q_\gamma\ge\prod_j(1-\epsilon T_j)
                               \ge e^{-2\epsilon\sum_j T_j}.
$$
在任意事件上，仍由同一正性，
$$
 |Q_\gamma|\le\mathbb E_Z\prod_j(1+\epsilon T_j+\epsilon Z_j)
                    \le\mathbb E_Z e^{\epsilon\sum_j(T_j+Z_j)} .
$$
第二步逐项展开，指数还保留每壳更高次的非负项。若 $\epsilon T_i>1/2$，再把第 $i$ 壳的指数系数增加 $c_0/2$，其中 $c_0$ 取自[指数检验 (2)](probe.md#两种检验)。条件期望至少放大 $\exp(c_0/(4\epsilon))$ 倍，因 $Z$ 的指数矩也只会增加。因此用 (3) 的加号与指数检验，
$$
      \Pr(D)+\mathbb E[|Q_\gamma|\mathbf1_D]
        \le C m\exp[-c_0/(4\epsilon)+C m\epsilon]\le C e^{-2\sqrt m}.
$$
这一步处理了 $1+\epsilon V_j$ 可能有负值的问题。

由 (3) 的减号及[壳间相消 (1)](probe.md#两种检验)，$\mathbb E Q_\gamma\le e^{-\epsilon m}+C e^{-2\sqrt m}$。于是
$$
          \Pr\!\left(\sum_j T_j\le m/4\right)
                                     \le C e^{-c'\sqrt m}.           \tag{4}
$$
取 $\theta<1$ 充分接近一，使 $\theta(3-q)>3-q-\delta$。由 $\min S_j\ge R^{\theta(3-q)-o(1)}$ 和 $T\ge(\min S_j)\sum_j T_j$ 即得 (1)。

## 步数上尾

对 $|z|\le U$ 且 $U\ge 2R$，访问次数的期望至多为一访概率乘固定常数。确实在 $z$ 取消配对，按[一访换源](../../infrared/sharpness/flow.md#通行点及其矩)反转一段，图的合计度数保持，换源后由[有限腿数重数矩](../../switch/visit/mark.md#余荷固定时的边占用矩)可多乘该点度数。按位置求和，给出
$$
    \mathbb E\big[\#\{k:\gamma_k\in Q_U\}\big]
             \lesssim G(a-b)^{-1}\sum_{Q_U}G(a-z)G(z-b)
             \le R^{q+o(1)}U^{3-2q+o(1)}.
$$
最后用 Cauchy 和 $q<3/2$。取 $U=2R$ 再用 Markov 不等式，得 (2)。这里没有给整条双流桥在远大于端距的盒外的步数上尾。
