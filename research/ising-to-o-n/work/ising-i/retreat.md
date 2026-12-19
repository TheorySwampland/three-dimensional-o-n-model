# 重配后的开迹能否离开标记窗口

本节把[同址严格损失](pin.md)与[反射切面](../embedding/screen.md)放在同一个有限图上。先给出适用于任意固定格步数窗口的严格退避，再说明若极限高斯，哪些宏观退避必须消失。两种尺度尚未接上。

## 标记后的精确单访

取非负 $f$，写 $m_x=G_{fx}$，$G_{uv}=\langle z_u\bar z_v\rangle$。对[双副本两端开迹](trace.md)的端头 $a,c$ 用 $f_af_c$ 求和。给定端头和无向总图后独立抽两次均匀平衡定向及相容配对，得到 $P,Q$。总质量为 $G_{ff}$。用 $\mathbb P_x$ 表示条件于 $x\in P$ 的概率，要求 $m_x>0$。则

$$
\boxed{\quad m_x^2\,\mathbb P_x(y\in Q)=
G_{xy}\langle z_f^2\bar z_x\bar z_y\rangle.\quad} \tag{1}
$$

由[定向计数](../switch/identity.md)即得。更确切地，给定 $a,c$ 的两层定向原来都是电荷 $a-c$。第一层在 $x$ 切开使电荷变成 $a+c-2x$，第二层开迹及其配对不变。若也在第二层的 $y$ 处切开，解回原角变量就给 (1)。若保留第二层配对，$\mathbb P_x$ 可直接从两份带源流 $a-x,c-x$ 生成。第二份反向再与第一份合并，按均匀配对抽取 $a\to c$ 的唯一开迹即为 $Q$，在 $x$ 不加多余端头。在给定 $a,c$ 时条件质量为 $G_{ax}G_{cx}$。

## 任意有限割集的下界

将顶点分为两部 $L,R$，令 $a,c\in L$、$x\in R$，先不对端头求和。记 $G^L,G^R$ 为删掉全部跨边后的两侧自由二点函数，$b$ 为全部跨边耦合的和。对每条跨边 $uv$ 取 $u\in L,v\in R$，设 $J_{uv}>0$。则

$$
\begin{aligned}
&G_{ax}G_{cx}\,\mathbb P^{a,c}_x(Q\subset L)\\
&\qquad\ge e^{-2b}
\sum_{u\in L,v\in R}\frac{J_{uv}^2}{4}
G^L_{au}G^L_{cu}(G^R_{vx})^2\,
\mathbb E_{a-u,c-u}^{L}\frac{1}{k_u}.
\end{aligned} \tag{2}
$$

这里 $\mathbb E_{a-u,c-u}^L$ 取两份自由有向流，仅用 $L$ 上的边，$k_u$ 是加回两份所指定的跨边和 $a,c$ 两个外腿后，在合并层 $u$ 点的配对数。零质量项取零，不必定义条件概率。

证明在两份流中各只允许一个跨边副本，且都沿同一个 $u\to v$。在 $L$ 中分别剩 $a-u,c-u$，在 $R$ 中均剩 $v-x$，事件的未归一化质量是相应四个带荷配分函数乘 $J_{uv}^2/4$。合并层的两份跨边在 $u$ 处反向，配为一对的条件概率为 $1/k_u$。此后从 $a$ 出发的开迹不能使用任何跨边。不同跨边选法的事件互斥。总配分函数 $Z\le e^b Z_L Z_R$ 即给 (2)。

在最大度和耦合上界一致的图上，$\mathbb E k_u\le C$，于是期望的倒数读数至少为 $C^{-1}$。一种直接证明是按邻边次数求和，用[有界电荷的单边估计](../embedding/energy.md)处理 $|q|_+\le1$ 的每一份流。这里也可对固定统一正耦合先用该文的局部电荷移位，再对配分函数作边微分。所有常数无需依赖 $a,c$ 与 $R$ 的距离。

特别地，在三维立方格统一正耦合上令 $R$ 为 $x$ 周围格步半径 $s$ 的立方体，整个半径 $s+1$ 的立方体在自由盒内。对所有 $a,c$ 在 $R$ 外，都有

$$
\mathbb P^{a,c}_x(Q\cap R=\varnothing)\ge c_s>0.
$$

事实上由[首次越界](../infrared/scale.md)从 $a$ 向 $x$ 展开，

$$
G_{ax}\le \tfrac12\sum_{u\in L,v\in R}J_{uv}G_{au}^{L}G_{vx}
\le\tfrac b2 \max_{u\in\partial_{\rm out}R}G_{au}^{L}.
$$

$L$ 内的立方体外壳连通且直径 $O(s+1)$，对任一固定跨边的 $u$，用 $G^L_{au}\ge G^L_{aw}G^L_{wu}$ 及壳内单路径下界即可把最大值换为 $G^L_{au}$ 的常数倍。$c$ 端同理。$G^R_{vx}$ 也有单路径正下界。代回 (2) 即证。所用乘性下界可直接由 Ginibre 不等式 $G_{au}+\langle z_a z_u\bar z_w^2\rangle\ge2G_{aw}G_{wu}$ 与[定向单访](../switch/identity.md)给出的 $\langle z_a z_u\bar z_w^2\rangle\le G_{aw}G_{wu}$ 合并得到。该结论也对任意支撑避开 $R$ 的非负同权或不同权求和成立。式 (2) 的常数含面积的负指数，远不足以给出固定物理尺寸的退避。

## 宏观退避的必要条件

另取反射对称自由盒，令 $L$ 为左半，$R$ 为右半，$f$ 支撑在 $L$，$x\in R$。取右侧任意非负权 $w$ 且 $\sum_y w_y=1$。写 $y^*$ 为镜像，设

$$
d(x,y)^2=G_{x^*x}+G_{y^*y}-2G_{x^*y},\qquad
L_{ff;ww}=G_{fw}^2-\tfrac12\langle z_f^2\bar z_w^2\rangle .
$$

则

$$
\boxed{\quad
m_x\sqrt{\mathbb P_x(Q\subset L)}
\le\sqrt{L_{ff;ww}}+\sqrt{G_{ff^*}}\sum_y w_y d(x,y).
\quad} \tag{3}
$$

由[反射切面式 (2)–(3)](../embedding/screen.md)，左边等于某个向量 $B_x$ 的范数，且 $\|B_x-B_y\|\le\sqrt{G_{ff^*}}d(x,y)$。平均向量的范数平方至多 $L_{ff;ww}$，故三角不等式即给 (3)。

例如对一列几何，在每个固定 $\epsilon>0$ 能取同一相对形状的 $w^{(\epsilon)}$，使

$$
\limsup\frac{\sqrt{G_{ff^*}}\sum_y w_y^{(\epsilon)}d(x,y)}{m_x}\le\epsilon.
$$

若这些窗的 $L_{ff;w^{(\epsilon)}w^{(\epsilon)}}/m_x^2$ 逐个趋零，则 $\mathbb P_x(Q\subset L)\to0$。这一前提在有相应二点尺度比较的高斯候选极限下，可由分离窗混合四阶矩收敛和 Wick 分解验证。无需取极限和选窗同时进行。若同时满足[钉扎点引理](pin.md)的度数及耦合条件，则

$$
\liminf\mathbb P_x(Q\cap R\ne\varnothing,\ x\notin Q)\ge c.
$$

更一般地，每个固定格步立方体都可用 (2) 给出的 $c_s$ 替换此处的 $c$。因而高斯候选要求条件重配开迹进入标记所在的宏观半区，同时允许它以固定正概率绕开标记的微观邻域。这不是矛盾。尚缺的是对某个固定正比例窗口给出一致退避，或从临界几何排除上述尺度行为。
