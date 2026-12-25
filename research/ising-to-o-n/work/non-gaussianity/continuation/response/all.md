# 条件角度合并与任意分量的两桥矩

**研究推导，待复核。** 以下三组估计对任意固定有限整数 $N\ge3$ 成立。尤其在[定量的首达反证](bridge.md)中，共同终点质量的四阶矩和两种二荷权矩均不需要振幅格条件。关于 $\log H$ 的异点混合导数仍缺比较，最后说明它与其它尚缺的输入。

## 一条桥以后的一根探针

在有限零场铁磁单位球面图上，度数及边强有统一上界。$z=s^1+\mathrm i s^2$，$G$ 是复磁二点，$K_m$ 为 $m$ 荷二点。窗读数按非负权线性求和，$z_v^m$ 指窗读数的 $m$ 次幂。$\mu_{wh}$ 是[绝对时间普通桥](../../traceaxis/active.md#普通链的绝对时间)，$h$ 是一个点，起窗 $w$ 非负。余图平方半径为 $p$，在它上面读数均含实际半径。置 $C_h(v)=G_p(h,v)/p_h$。对另一个非负窗 $v$ 有
$$
 \boxed{\begin{aligned}
 \int C_h(v)\,d\mu_{wh}
    &\lesssim G(h,w)G(h,v),\\
 \int C_h(v)^4\,d\mu_{wh}
    &\lesssim G(h,v)^2
       [G(h,w)G(v,v)+G(h,v)G(v,w)] .
 \end{aligned}}                                                     \tag{1}
$$
后一式比[三、四分量单桥界](../beyond/thin.md#单桥上的两个矩)多一种配对。

先在任一给定的余图上证
$$
     G_p(h,v)^4\le
            p_h\langle z_h^2\bar z_v^2 |z_v|^2\rangle_p .            \tag{2}
$$
固定平面各处的振幅，角度为铁磁 XY，条件角平均用帽标。由[双角不等式 (1)](../../slow/angle.md#有限图)的条件版本，
$$
 (\widehat{z_h\bar z_v})^4
 \le \widehat{z_h^2\bar z_v^2}\ \widehat{|z_h|^2|z_v|^2}
 \le p_h\widehat{z_h^2\bar z_v^2}\ \widehat{|z_v|^2}
 \le p_h\widehat{z_h^2\bar z_v^2 |z_v|^2}.
$$
末步是条件 XY 的余弦 Ginibre。不妨把两个表都逐项取实部，第二表中两端互换后权相同，故乘积的和荷与差荷在求和后相同。现在才对振幅平均，并对最左端用 Jensen。这里不比较两个条件矩作为振幅函数的协方差。

把 (2) 除以 $p_h^4$，只需积分单表除以 $p_h^3$。把 $w\to h$ 桥的 $h$ 端也染作正荷，$w$ 端染作负荷。先略去逆幂，按[指定配对的切口](../../tensor/cut.md#原格点恒等式)拼回，放开指定配对，只增大非负的和。得到上界
$$
                    \langle z_h^3 z_v\bar z_v^3\bar z_w\rangle .
$$
插入 $p_h^{-3}$ 后仍由该表的常数倍控制。确实给定整份配对表，余量中至少含其余两枚 $z_h$ 的两次接合和参数 $N/2$ 的空槽，两枚同号腿不能互配。$2+N/2>3$，故 Dirichlet 逆三阶矩至多为总重数加一的三次多项式界，放大 $h$ 所在各边再用[平衡荷表的局部重数界](../../replica/through.md#两处剩余半径也可除去)复原即可。对一阶矩同理，只需一次接合加空槽，所得表为 $\langle z_h^2\bar z_v\bar z_w\rangle$。最后用[真空抽对](../../../large-charge/labelexchange.md#多标签交换)。四阶上界中，$\bar z_w$ 可配到 $h$ 或 $v$，分别产生 (1) 右边两项。证明容许 $h$ 落在任一个窗内。

## 同一个终点集合

给出 (1) 可直接用于两桥估计的形式。在所涉盒子内有
$$
         G(x,y)\le C(1+|x-y|)^{-\lambda},\quad
         G(w,x)\le Ca,\qquad 0<\lambda\le2,\quad a>0 .
$$
用三维最大模，取 $E$ 满足 $1+|i-z|\asymp d,\ 1+|j-z|\asymp D$，$z\in E,\ 1\le d\le D$。以 $\mathsf E_i,\mathsf E_j$ 表各自普通桥积分除以 $a$，$\mathsf E$ 表两者的独立乘积。$c_i(z)=C_i(\delta_z)$，$c_j(z)$ 类似，$M=\sum_{z\in E}c_i(z)c_j(z)$。则
$$
 \boxed{\quad
 \mathsf E M\lesssim d^{3-\lambda}D^{-\lambda},\qquad
 \mathsf E M^4\lesssim D^{-2\lambda} d^{12-4\lambda}
     \begin{cases}1&\lambda<2,\\ 1+\log(2d)&\lambda=2.\end{cases}
 \quad}                                                             \tag{3}
$$
常数允许依赖 $\lambda$。一阶由 (1) 直接求和。对 $h=i,j$ 写 $s_i=d,s_j=D$，$v$ 支在 $E$ 内，则
$$
 \mathsf E_h C_h(v)^4\lesssim s_h^{-2\lambda}\|v\|_1^2
           [ G(v,v)+s_h^{-\lambda}\|v\|_1^2 ] .
$$
特别对 $E$ 与边长 $O(u)$ 的盒之交取示性函数，$1\le u\lesssim d$，上界至多 $C s_h^{-2\lambda}u^{12-\lambda}$。取 $A_i=\sum_E c_i$，$B_i=\sum_{z,z'\in E}c_i(z)c_i(z')G(z,z')$，在第二条路上取 $v=c_i\mathbf1_E$ 后，
$$
       \mathsf E M^4\lesssim D^{-2\lambda}
              \mathsf E_i (A_i^2 B_i+D^{-\lambda} A_i^4).
$$
新增项由 $D^{-\lambda} d^{12-3\lambda}\le d^{12-4\lambda}$ 控制。原项按 $1+|z-z'|\asymp u$ 分档，用 $O((d/u)^3)$ 个放大盒覆盖该档点对。对每盒的和的平方与 $A_i^2$ 使用 Cauchy，至多
$$
      C(d/u)^3u^{-\lambda}d^{-2\lambda}
                  u^{6-\lambda/2}d^{6-\lambda/2}
$$
每档。将 $u^{3-3\lambda/2}$ 二进求和得 (3)。


## 两臂以后的二荷矩

仍设 $i\ne j$，从 $w,f$ 向 $i,j$ 读同表两臂，用 $\Pi_{ij}$ 表该测度。$q$ 为两臂后的余图，$r=q_i q_j$，$g=G_q(i,j)$，$k=K_{2,q}(i,j)$，$k_3=K_{3,q}(i,j)$。如果 $G(w,h),G(f,h)\le Ca$ 于 $h=i,j$，则
$$
 \boxed{\quad
     \int k/r\,d\Pi_{ij}\lesssim a^2 G(i,j)^2,\qquad
     \int(k/r)^{5/2}\,d\Pi_{ij}\lesssim a^2 G(i,j)^3.
 \quad}                                                             \tag{4}
$$
首先在每张余图上有
$$
                         k^{5/2}\lesssim r k_3.                      \tag{5}
$$
固定平面振幅，以 $\widehat g,\widehat k,\widehat k_3$ 表该条件角矩。由[双角 Gram 公式](../../stair/outer.md#不截中段的一个额外因子)的条件版本，$\widehat k^2\widehat g\le r\widehat k_3$。而 $\widehat k\lesssim\widehat g^2$ 是在给定振幅的 XY 图上与真空抽对，显式振幅配平。故先取 $\widehat k^{5/2}$ 再用 Jensen 即得 (5)，无需把 $\widehat k^2$ 与 $\widehat g$ 分开取均值。

现在[两个顶点的直达线比较 (6)、(8)](../../replica/through.md#另一组指定桥全部连同一对点)给出
$$
 \int K_{m,q}(i,j)r^{-t}\,d\Pi_{ij}
 \lesssim K_m(i,j)
      \sum_{h,l\in\{i,j\}}\langle z_h z_l\bar z_w\bar z_f\rangle
 \lesssim_m a^2 G(i,j)^m,\quad 0\le t\le m .
$$
后一不等式用与真空抽对。代 $(m,t)=(2,1),(3,3/2)$ 及 (5) 得 (4)。同理能以稍低的幂估计不限制中段的正项，
$$
 \int g k/r^2\,d\Pi_{ij}
                  \lesssim a^2 G(i,j)^{13/6}.                       \tag{6}
$$
事实上 $g^4\le r k$，故 $g k/r^2\le k^{5/4}r^{-7/4}$。写成 $k/r^2$ 的 $5/6$ 次幂与 $k^{5/2}/r^{1/2}$ 的 $1/6$ 次幂之积，后一底数不超过 $C k_3$，用 Hölder 即得。此处没有使用平均后的 $k^2g\le r k_3$。

## 首达下界中的另一个四阶矩

[定量首达下界 (4)](bridge.md#留出一段路后的四阶矩)也对任意分量成立。取该处记号，去掉 $L_m$ 上截并保留同表密度，删去最后一步 $y'\to y$，放开首达与留盒限制，得到外臂从 $w,f$ 分别到 $y',v$，另有两条 $y\to u$，后两条有两种指派。这里 $y'\sim y,\ v\sim u$ 且最近邻强度为固定正数。可以把前两臂分别延长一步到 $y,u$，只损失固定常数。于是上节 $(m,t)=(2,0)$ 直接给出 $C a_R^2 G(y,u)^2$ 的逐组上界，求和即得所需的 (4)。

说明延长的方向。在带指定配对的边副本展开中，用一条新边从原端接到新端，原端的外腿槽换成新半边，在新端新添一次接合配其余半边与新外腿。新副本取本边最后的编号，删去它和新接合便可复原。每次延长时，新权与旧权之比为
$$
                \frac{J_e}{(n_e+1)(N+2d)},
$$
其中 $n_e$ 为该边原重数，$d$ 为新端原接合数。闭圈不变，同样的已指定链颜色因子也不变。于是在新表上以边重数、接合数加一的固定次多项式为代价即可上控旧表。放开指定末步，按[固定配对的局部重数](../../reconnect/edgecount.md#有限颗星)吸收该多项式。若两外窗有重叠或在上述点取值，固定有编号的外端逐项使用同一证明即可。

## 哪一步还依赖分量数

以下归约针对 $x\le 1+1/225$ 的反设。用[定量稿](bridge.md)中的两窗、$S_R$ 和 $L_m$，以 $H(q)=Z(q)\prod_x q_x^{N/2-1}$。若在所用余图上有
$$
 \big(-\partial_i\partial_j\log H(q)\big)_+
                       \lesssim K_{2,q}(i,j)/(q_iq_j)^2,\quad i\ne j, \tag{7}
$$
则 $S_R\lesssim_* R^{9/10+3\varepsilon}$ 的整个上界对任意固定有限 $N\ge3$ 都成立。确实 (3)、(4) 给出定量稿 (6)，(7) 与 $K_{2,q}\lesssim G_q^2$ 给出其近端拼合所需的平方根上界。删步后只含平衡角荷表，按本页所引的局部重数界恢复各二点。其余的单点命中用[时间分布 (5) 至 (7)](../../traceaxis/slope.md#同一点的时间分布)和真空抽对，层与盒的高矩用[奇数次标记](../next/arrival.md#一用大阶时间标记控制依首达点选出的盒)。这些都没有 $N$ 的上限。

因此若再有下列正质量条件，也得到定量稿的矛盾。只需在所用无穷多次宽纪录中，取 $m=\lceil C_2 R^{\varepsilon/\tau}\rceil$，$\tau=31/200$，有
$$
 \frac1R\sum_{|h|\le R/4}\int_{\text{留盒}}
                 \mathbf1_{\{L_m\le 1\}}\,d\mu_{wf}\ge c>0 .         \tag{8}
$$
上节证明从 (8) 到 $S_R$ 下界已不要求格条件。对 $N\ge5$ 尚缺 (7) 和 (8)。尤其 (6) 没有保留中段远游的条件，不能替代[中段删一步 (3)](../excursion.md#在保留下来的中段删掉一步)中的衰减。此处列出的输入只为排除很慢的盒和上增长，不能仅由此排除 Wick 四点。
