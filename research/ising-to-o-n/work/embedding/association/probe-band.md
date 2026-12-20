# 荷二的凸序比较与中间频带

本页先给任意有限零场铁磁 XY 的两个估计。由此可将[同轴高通扰动](probe-heat.md)的输入噪声进一步投影到一段中间频带。高斯候选下，横纵谱的负迹补偿也必须发生在这段频带。末节给出一个仅用零场四点核的判据及树上的限制。以下为研究推导，待独立复核。

## 从中性能量到荷二

任取实对称逐项非负的系数矩阵 $B$。记 $z_i=e^{\mathrm i\theta_i}=x_i+\mathrm i y_i$，令
$$
 U=x^{\mathsf T} B x,\qquad V=y^{\mathsf T} B y,\qquad
 E=U+V=z^* B z,\qquad D=U-V=\operatorname{Re}(z^{\mathsf T}Bz).
$$
对任意实值凸函数 $\phi$，有
$$
 \boxed{\quad
 \left\langle\phi\!\left(\frac{U-\langle U\rangle}{2}\right)\right\rangle,
 \quad
 \left\langle\phi\!\left(\frac{E-\langle E\rangle}{4}\right)\right\rangle
       \ \le\ \langle\phi(D)\rangle .
 \quad}                                                              \tag{1}
$$
特别地，这控制 $E$ 在正、负两方向上的中心化指数矩。只取二阶矩时可用[能量协方差比较](../energy.md#精确比较)的更好常数。

事实上，给定全部 $r_i=x_i^2$，$U,V$ 条件独立，且
$u=\langle U\mid r\rangle$ 递增，$v=\langle V\mid r\rangle$ 递减，振幅律满足 FKG，见[条件符号](../gram.md#条件符号)。记 $m=\langle U\rangle=\langle V\rangle$。由条件 Jensen，
$$
 \langle\phi(U-v)\rangle\le\langle\phi(U-V)\rangle .
$$
取 $\phi$ 的右导数作次梯度，利用 $v$ 与 $-u$ 同为递减函数，有
$$
 \langle\phi(v-u)\rangle\ge
 \langle\phi(v-m)\rangle+\langle\phi'_+(v-m)(m-u)\rangle
                         \ge \langle\phi(v-m)\rangle.
$$
左端又至多为 $\langle\phi(V-U)\rangle=\langle\phi(D)\rangle$。合并
$U-m=(U-v)+(v-m)$ 得 (1) 的第一项，再用 $U,V$ 同分布得到第二项。这段证明也允许把 $U,V$ 换成两组同构读数，只要具有所用的条件独立性和相反的单调性。

## 近对角取样

记 $G_{ij}=\langle z_i\bar z_j\rangle$，
$K_{ij}=\langle z_i^2\bar z_j^2\rangle$。令 $b_i\ge0$，
$Z_i=b_i z_i$，$Q=\sum_i Z_i^2$。取任意实对称矩阵 $P$ 满足
$$
             \sum_j |P_{ij}|\le1,\qquad
        G_{ij}\ge\delta>0\quad\text{在 }P_{ij}\ne0\text{ 处}.
$$
则有
$$
 \boxed{\quad
     \langle |Z^{\mathsf T}P Z|^2\rangle,\qquad
       2\operatorname{Var}(Z^*P Z)
                   \ \le\ \delta^{-2}\langle |Q|^2\rangle .
 \quad}                                                              \tag{2}
$$
确实，以 $C(p)$ 表示归一的整数电荷取值。由[逐荷几何平均](../../center-plane/radial-cut.md#逐荷的几何平均)，
$C(p+q)C(p-q)\ge C(p)^2C(q)^2$。先取 $p=a+b-c-d$、$q=a-b$，再对两项分别以 $q=c-d$ 使用一次，得到
$$
     C(a+b-c-d)\le
        \frac{(K_{ac}K_{ad}K_{bc}K_{bd})^{1/4}}{G_{ab}G_{cd}} .
                                                               \tag{3}
$$
乘 $b_a b_b b_c b_d |P_{ab} P_{cd}|$ 求和。对四个 $K$ 先按
$(ac,bd)$ 与 $(ad,bc)$ 分组作 Cauchy–Schwarz，再在每组中作一次。例如 $ac$ 项最终为
$\sum_{a,b,c,d}|P_{ab}P_{cd}|b_a^2 b_c^2 K_{ac}\le\langle |Q|^2\rangle$。
这给出 (2) 第一项，第二项用能量协方差逐项非负且至多为 (3) 左端的一半即可。

还需一个小指数矩界。置 $G_b=\operatorname{diag}(b)G\operatorname{diag}(b)$，若 $\|G_b\|_{\rm HS}\le M$，则
$$
      \langle |Z^{\mathsf T} P Z|^{2m}\rangle\le (2m)!\,M^{2m}.
                                                               \tag{4}
$$
这不需 $G_{ij}$ 的下界。展开后取 $|P|$ 逐项模，用[复 Wick 比较](../../sector/matching.md#二洞与四洞)。每个配对得到若干圈，每圈交替经过 $G_b$ 和 $|P|$，至少各两次。$|P|$ 的算子范数至多一，故每圈可用两份 $G_b$ 的 Hilbert–Schmidt 范数和其余算子范数控制。总共经过 $2m$ 份 $G_b$，得到 (4)。当 $P$ 逐项非负时，(1) 与 (4) 还给出 $Z^*P Z-\langle Z^*P Z\rangle$ 的一致小指数矩。常数只依赖 $M$。

## 中间频带的扰动

采用[同轴高通场](probe-heat.md#设置)的归一化和三个候选假设。下文 $G$ 仍为未加权点积，$G_b=2A_R$，$A_R\to A$ 于 Hilbert–Schmidt 范数。取粗网格投影 $P_k$，再取一个细得多的分块均值投影 $P_{*,R}$，记作 $P_*$。要求对于每个固定 $k$，当 $R$ 足够大时
$$
  P_kP_*=P_k,\qquad P_*\to I\ \text{强收敛},\qquad
  \delta_R=\min_{(P_*)_{ij}>0}G_{ij},\qquad
             \|\ Q\ \|_2/\delta_R\to0 .
                                                               \tag{5}
$$
前两个要求均按格胞嵌入理解。三维最近邻临界自由态的通常方窗可用格点边长 $l_R\to\infty$、$l_R/R\to0$ 的细块，令 $l_R$ 增长充分慢。固定格点距离上 $G$ 有严格正下界，且通常的二进分割能保证嵌套。此处只要 (5) 的数值关系。

把噪声投影到
$$
                       D=P_*-P_k .
$$
则[同轴高通场 (1)](probe-heat.md#去掉低频的同轴场)仍成立，按新 $D$ 扣除相应的 $\operatorname{tr}(D A_R)$，参数的小球可以缩小。若改用 $D=I-P_*$，则相应结论为**没有任何剩余扰动**，即极限配分和热矩均取该文 $c=0$ 的值。这第二个结论直接取格距极限。

**证明。** 沿用该文的 $V=(X,Y),\,U_c=c_1X+c_2Y,\gamma=c_1^2+c_2^2$。由 (2)
$$
     U_c\cdot P_* U_c-\gamma\operatorname{tr}(P_* A_R)\to0
                  \qquad\text{于二次均值}.
$$
事实上 $X^{\mathsf T}P_* X+Y^{\mathsf T}P_*Y=Z^*P_*Z$，
两个坐标平方之差及两倍交叉项为 $Z^{\mathsf T}P_*Z$ 的实虚部。由 (1)、(4) 得到一致小指数矩。故同轴高通场证明中 (2) 的 $Q_c$ 可以换成这个趋零的量。又
$\|(I-P_*)A_R(I-P_*)\|_{\rm HS}\to0$，故两独立副本在 $I-P_*$ 上的每种交叉重叠均依二次均值消失。对 $P_*$ 上的重叠使用 (4) 的同一圈估计，每份副本各有 $m!$ 种配对，仍有一致小指数矩。由此，只须在原证明里将自配对和两份的交叉配对同时替换即可，其余高斯极限不变。$I-P_*$ 的情形则连自配对余项和交叉重叠都趋零，故得到无扰动的结论。

## 负迹所在的带

对 $D=P_*-P_k$ 加同轴高通场，固定实 $0<|h|<\epsilon$。仍令
$L_h=\operatorname{Cov}_h(Y)-\operatorname{Cov}_h(X)$，则按上面的两步极限依概率有
$$
 \boxed{\quad
 \operatorname{tr}(P_k L_h)\to\delta_h,\qquad
 \operatorname{tr}((P_*-P_k)L_h)\to-\delta_h,\qquad
 \operatorname{tr}((I-P_*)L_h)\to0,\quad
 \delta_h=h^2\operatorname{tr}(A^2(I+h^2 A)^{-1})>0 .
 \quad}                                                            \tag{6}
$$
第一式的投影秩随 $k$ 增大，不能只引用 Hilbert–Schmidt 收敛。这里直接在同轴场的[两份公式](probe-heat.md#证明)里分别插入 $Z^{\mathsf T}P_k Z$ 及其副本共轭，单份公式只插入前者。固定 $k$ 时它们是有限组线性测试的二次多项式。由 (4) 得到小指数矩。送入高斯端后，$k$ 增大时这些读数依每个固定阶矩收敛，因为它们是两个分量的中心化平方差加上两倍交叉项乘 $\mathrm i$，白化矩阵均由 $A^{1/2} P_k A^{1/2}$ 给出并收敛于 Hilbert–Schmidt 范数。故相同的两份计算给出读数在倾斜高斯律下的均值作为热平均的概率极限。该均值的实部是
$\operatorname{tr}(A(I+h^2 A)^{-1}-A)=-\delta_h$，而热磁化向量范数趋零，得到第一式。将 $P_k$ 换为 $P_*$ 或 $I$，由 (2) 和同样的一致可积性，读数的热均值趋零。相减即得另两式。

这意味着 $P_*-P_k$ 上的压缩矩阵必须有总绝对值至少为 $\delta_h-o_{\mathbb P}(1)$ 的负谱，尽管这些负特征值的平方和趋零。后一个结论由[负部的平方范数估计](probe-heat.md#横纵协方差的谱)及压缩不增范数得到。

## 零场的矩阵条件

用加权自旋 $Z$，写
$$
 \begin{aligned}
 J(ij;xy)&=\tfrac12\left[
     (G_b)_{ix}(G_b)_{jy}+(G_b)_{iy}(G_b)_{jx}
                   -\langle Z_i Z_j\bar Z_x\bar Z_y\rangle\right],\\
 J(P;T)&=\sum_{ijxy} P_{ij}T_{xy} J(ij;xy).
 \end{aligned}
$$
对任意实对称 $P,T$，
$$
 J(P;T)=\operatorname{tr}(P G_b T G_b)
             -\tfrac12\langle Z^{\mathsf T}P Z\,
                                  \overline{Z^{\mathsf T}T Z}\rangle.
                                                               \tag{7}
$$
若 $P$ 逐项非负且 $T\succeq0$，则 $J(P;T)\ge0$，由[同侧 Gram 表示](../gram.md#一条跨色开迹给出的-gram-表示)即知。

在三条候选假设和 (5) 下有更直接的必要条件。令 $D=P_*-P_k$，按格距和 $k$ 的两步极限，
$$
 \boxed{\qquad
 J(I;D)\longrightarrow0,\qquad
 J(P_k;D)\longrightarrow 4\operatorname{tr}(A^2)>0 .
 \qquad}                                                       \tag{8}
$$
这里不使用外场。事实上对 $I$ 或 $P_*$，(7) 的荷二项与任一所用投影配对都趋零，这是 (2)、(4) 和第三个候选假设的结果。对于 $J(P_k;P_k)$，先固定投影秩，取格距极限，有限维复高斯 Wick 等式给出零。各迹项用 $G_b\to 2A$ 的平方范数收敛及投影的强收敛即得 (8)。

因此，只需在所选投影序列上证明 $J(P_k;D)\le C J(I;D)$，允许与格距及 $k$ 无关的任意常数 $C$，就可以排除这种高斯候选。甚至将右端换成在零处连续且值为零的函数也足够。若不需区分微观尺度，取 $P_*=I$ 同样成立。此判据与[有符号高通方差](../../dimer-hit/highpass.md)的收缩顺序不同。

## 两点强化在树上失败

一个会推出 (8) 所需比较的强化是，对任意混号 $f$ 要求
$$
       J(ij;ff)\le C\big[J(ii;ff)+J(jj;ff)\big].
                                                               \tag{9}
$$
这里右侧各项均非负。若成立，对 $D$ 取正交基展开，再按 $P_k$ 的行列求和即给出比较。下面证明一般有界度树上连对一条 $f$ 在 $i,j$ 上作分块平均的算子比较也不成立。

取未加权的零场 XY 树，每条边强度 $\beta>0$ 一致。以 $o$ 为根，生出一棵 $d$ 叉树直到第 $m$ 层，$d\ge2$。另从 $o$ 接出两片叶 $a,b$。写
$$
      r=I_1(\beta)/I_0(\beta),\qquad s=I_2(\beta)/I_0(\beta).
$$
有 $s<r^2$。直接按修正 Bessel 级数计算，
$I_1^2-I_0I_2$ 中 $(\beta/2)^{2n+2}$ 的系数是
$$
   \frac{\binom{2n+2}{n+1}-\binom{2n+2}{n}}{n!(n+2)!}>0 .
$$
$r$ 由零连续增至一，因它是单边余弦的期望，导数为方差，强耦合时相角集中到零。可取固定 $\beta$ 使
$d r^2>1>d s$，先取 $dr^2=1$ 再略增即可。

令 $f=e_a-e_b$。树边角增量独立，对主树中的每个点 $i$ 都有 $(Gf)_i=0$，且
$\langle(z_a-z_b)^2\bar z_o^2\rangle=2(s-r^2)$。故若 $i$ 距根为 $l$，
$$
       J(ii;ff)=(r^2-s)s^l .
$$
若 $i,j$ 是主树末层且在根的两个不同子树上，则
$$
       J(ij;ff)=(r^2-s)r^{2m}.
$$
这已否定 (9)。令 $P$ 在末层取均值，在 $\{a,b\}$ 取均值，其余点作单点块。则 $P f=0$，
$$
 \sum_i J(ii;ff)=O(1),\qquad
 \sum_{ij}P_{ij}J(ij;ff)\ge(1-1/d)(r^2-s)(d r^2)^m\to\infty .
$$
第一式是几何级数，另两片叶贡献有界。第二式只保留不同子树的末层点对。这个例子否定逐方向的算子控制，未否定三维格点上 (8) 中所需的整带迹比较。
