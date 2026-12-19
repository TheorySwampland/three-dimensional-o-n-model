# 镜面一侧的匹配路径

以下给出有限体积、零外场的反射正性估计。适用于[圆自旋的二分匹配近似](../matching.md)。其右端只用未删路图的读数。它不需要删路前后保持关联单调性。

## 图与镜面

设有限二分图 $H$ 带非负边权，完美匹配配分函数为 $Z>0$。有无固定点的保权反射 $\vartheta$，交换正负类。取一侧 $L$ 和另一侧 $R=\vartheta L$，要求跨面矩阵

$$
C_{ij}=W(i,\vartheta j),\qquad i,j\in L
$$

是实对称半正定的。每一侧的点集均包含正负两类点。三维最近邻自由盒的对称切面可取两格层之间。空间镜像再交换克隆的正负号，跨面矩阵就是按格点和符号分块的非负常数块，故符合假设。跨面边不必只连接同标克隆。

对侧内删点集 $A,B\subset L$ 记

$$
K(A,B)=\frac{Z(H\setminus(A\cup\vartheta B))}{Z}.
$$

此核半正定。确实，固定左右两侧各自所有内部匹配，左侧删 $A$ 后剩余的未匹配点记 $I\subset L$，右侧相应记 $\vartheta J$。跨面补全总权为 $\operatorname{per} C_{I,J}$，当 $|I|\ne |J|$ 时置零。对每个共同阶数 $k$，写 $C_{ij}=\langle v_i,v_j\rangle$，则此积和是对称张量 $\sqrt{k!}\operatorname{Sym} \bigotimes_{i\in I}v_i$ 的 Gram 核。求和遂得所需正性。下文用 $|A\rangle$ 表示相应的 Gram 向量。

## 折叠计数

取同在左半的两点 $a,c$，先设二者都是正点，允许 $a=c$。对所有完全位于 $L$ 的简单偶长路径 $\pi:a\to c$，约定相同端点只取零长路径。有

$$
\sum_{\pi\subset L}w_\pi K(\pi,\pi)\le G_{a,\vartheta c}.
\tag{1}
$$

这里 $K(\pi,\pi)$ 用路径的全顶点集作删点集，$w_\pi$ 为边权积。给定删去 $\pi\cup\vartheta\pi$ 的一套完美匹配，把 $\pi$ 的偶数序号边加回左半，把奇数序号边的镜像加回右半，序号从 $a$ 的出边开始取 $1$。得到恰缺 $a,\vartheta c$ 的匹配，权增加因子为 $w_\pi$。从 $a$ 起交替查看镜半、原半的匹配边，一旦遇到跨面边就不是像集中的情形，否则唯一恢复路径，故为单射。零长路径同理。若 $a,b$ 分属正负类且均在左半，奇长路径 $\gamma:a\to b$ 用完全相同的补边法得到

$$
\sum_{\gamma\subset L}w_\gamma K(\gamma,\gamma)\le G_{ab}.
\tag{2}
$$

后一情形两洞都留在左半。两式均可在各自允许的路径子集中使用。

## 同号开路

令 $x$ 为右侧负点，定义

$$
q_\pi(x)=\sqrt{w_\pi}\, Z(H\setminus(\pi\cup\{x\}))/Z
$$

并约定若 $x\in\pi$ 则为零。此定义对不限于半侧的路径也适用。对任意实权 $v$ 支持在右侧负点，$q_\pi(v)=\sum_x v_x q_\pi(x)$。由 (1) 和 Gram 核的 Cauchy–Schwarz 得

$$
\boxed{
\sum_{\pi\subset L} q_\pi(v)^2
\le G_{a,\vartheta c}\sum_{x,y}v_xv_y G_{\vartheta x,y}.}
\tag{3}
$$

确实，$q_\pi(v)$ 是 $\sqrt{w_\pi}|\pi\rangle$ 与 $\sum_x v_x|\{\vartheta x\}\rangle$ 的内积。更强地，正算子

$$
T_{ac}^{L}=\sum_{\pi\subset L}w_\pi |\pi\rangle\langle\pi|
$$

的迹至多为 $G_{a,\vartheta c}$。在 $v=\delta_x-\delta_y$ 处，(3) 只需同号镜面二点函数的三个读数。

由[两副本换色](../matching.md)的同号配对再删去这条正正开路，所有路径的 Gram 核满足

$$
\sum_{\pi:a\to c}q_\pi(x)q_\pi(y)=J(ac;xy).
\tag{4}
$$

这里先有红洞 $a,x$，蓝洞 $c,y$。在 $a$ 连到 $c$ 的事件中，删路后余图的两份匹配各缺一个负点。分母始终是原图 $Z$，故这一步无稀疏图问题。

特别地，取任意非负权 $f$ 支持在左侧正点，$v$ 支持在右侧负点，定义 $\mathcal Q_x=(\sqrt{f_a f_c}q_\pi(x))_{a,c,\pi\subset L}$，$\mathcal Q_v=\sum v_x\mathcal Q_x$。则

$$
\boxed{
\|\mathcal Q_x\|\le
\sqrt{J(ff;vv)}
+\sqrt{G_{f,\vartheta f}}\,
\sqrt{G_{\vartheta x,x}-2G_{\vartheta x,v}+G_{\vartheta v,v}}.}
\tag{5}
$$

只需对 $\mathcal Q_x-\mathcal Q_v$ 用 (3)，对 $\mathcal Q_v$ 用 (4)。取同一原格点所有负克隆的和代表 $x$ 时，(5) 仍成立，因为 (3) 允许有符号测试。与此相对，不限制 $\pi$ 留在 $L$ 时，单个克隆负点给出精确平方范数 $G_{fx}^2$，因同副本重复洞使 $F_{ff;xx}=0$。原格点负腿在全克隆极限有 $J(ff;xx)\ge G_{fx}^2/2$，见[圆周 Gram 表示](../../embedding/gram.md)。

## 异号开路

取右侧有符号删点组合 $Y=\sum_{A\subset R}\lambda_A |\vartheta A\rangle$，令

$$
V_\gamma(Y)=\frac{\sqrt{w_\gamma}}Z
\sum_{A\subset R}\lambda_A Z(H\setminus(\gamma\cup A)).
$$

则由 (2) 得

$$
\sum_{\gamma\subset L}|V_\gamma(Y)|^2\le G_{ab}\langle Y,Y\rangle .
\tag{6}
$$

典型情形是 $A$ 为异号两点，加减真空读数构成[残余核](polarization.md)。当两点都在右侧时，可比较平移两个外腿前后的向量，以原图反射四点差控制其平方范数。

## 结论边界

式 (5) 将高斯候选的测试窗缺损和非接触镜面二点连续性变成受限制路径的单点读数上界。具体地，若一列模型与测试使 $J(ff;vv)=o(G_{fx}^2)$，且 $v$ 可取为逼近 $x$ 的宽窗使式 (5) 第二项相对 $G_{fx}$ 任意小，则受限平方质量相对总质量可忽略。若能独立证明有固定比例的正正开路留在左半，就可排除这种高斯候选。式 (1) 是迹上界，单靠它不能给出所需的下界。尚须控制穿越镜面的路径。

## 对角跨面与边界模式

当 $C$ 为对角阵时，式 (1)、(2) 在取全部左半路径时为等号。折叠后的每条跨面边在两层占据同一个顶点。交替探索从一处已选内部边到达的点，另一层也只能走内部边，因此不可能遇见跨面边。

一般完全正跨面块 $C=\sum_\alpha s_\alpha s_\alpha^{\mathsf T}$，其中 $s_\alpha$ 非负并各只支持一个符号类，可以改用带辅助点的图，保留对角跨面性质。每一项添 $m$ 对互成镜像的两点链节。若其支持为左正点，每个左链节取 $p^-,p^+$，右为 $\vartheta p^-,\vartheta p^+$，各有内部默认边权 $1$。增添所有 $i^+\to p^-$ 权 $(s_\alpha)_i$ 的边及镜像边，跨面边 $p^+\to\vartheta p^+$ 权为 $1/m$。删除原跨面边。左负点情形交换正负。对于只涉及原顶点的完美及删点匹配读数，一条经此项的原跨面边使用一个链节，未用的链节取两条默认边。若 $k$ 条边选同一项，则分配不同链节的总权多出因子 $(m)_k/m^k$，$m\to\infty$ 时趋于一。故所有上述原顶点读数收敛。有限 $m$ 时每项均适用等号及 (3)–(6)。这里的左半路径可穿过链节内部的 $p^-$ 点并返回左边，不能将等号无条件传回原图的左半路径子集。

对角跨面图可给出缺损的另一个充分条件。令

$$
T_f=\sum_{a,c} f_a f_c T^L_{ac},\qquad f\ge0
$$

其中 $a,c$ 为左正点。则

$$
\operatorname{Tr} T_f=G_{f,\vartheta f},\qquad
\operatorname{Tr}(T_f^2)\le J(ff;\vartheta f\,\vartheta f).
\tag{7}
$$

第二式把迹展开成两条左半偶路 $\pi,\rho$。每项含
$w_\pi w_\rho Z(H\setminus(\pi\cup\vartheta\rho))^2/Z^2$ 乘外腿权。这正是红蓝叠加中正正路 $\pi$ 全在左半，负负路 $\vartheta\rho$ 全在右半的质量。无须两条路在左半的投影互不相交。故若 $G_{f,\vartheta f}>0$，归一化算子 $T_f/\operatorname{Tr}T_f$ 的纯度有正下界便足以比较对应分离窗的缺损。

细化到边界模式，令 $m$ 为使用的跨面边的集合，将每条所选边的平方根权放到各自半边。设 $u_m$ 为左半删一条 $f$ 腿的匹配权，$v_{m,\pi}$ 为左半删去 $\pi:a\to c$ 后的匹配权乘 $\sqrt{f_a f_c w_\pi}$，两者均再除以 $\sqrt Z$。记 $A_{mn}=\sum_\pi v_{m,\pi}v_{n,\pi}$。上述 Gram 空间可以等距嵌入以 $m$ 为坐标的空间，在此实现中 $T_f$ 就是矩阵 $A$。有 $A_{mm}=u_m^2$，因为边界删点模式相同，剩余两份半边匹配必使两条正腿配对。忽略 $u_m=0$ 的模式，置

$$
p_m=u_m^2/\operatorname{Tr} T_f,\qquad
q_m(\pi)=v_{m,\pi}^2/u_m^2,\qquad \bar q=\sum_m p_m q_m.
$$

于是

$$
\frac{\operatorname{Tr}(T_f^2)}{(\operatorname{Tr} T_f)^2}
=\sum_{m,n}p_m p_n\left(\sum_\pi\sqrt{q_m(\pi)q_n(\pi)}\right)^2
\ge e^{-2I},
\qquad I=\sum_m p_m D_{\rm KL}(q_m\Vert\bar q).
\tag{8}
$$

确实，$\sum_\pi\sqrt{q_m\bar q}\ge\exp(-D_{\rm KL}(q_m\Vert\bar q)/2)$ 由 Jensen 直接给出。在 $m$ 上再用 Jensen，对 $\sum_m p_m\sqrt{q_m}$ 与单位向量 $\sqrt{\bar q}$ 用 Cauchy–Schwarz，得到均值向量范数至少 $e^{-I/2}$。其范数平方为括号内亲和度的加权均值，再用均方下界即得 (8)。

这是一个条件性桥梁。尚未证明临界下边界模式和路径的互信息 $I$ 一致有界，尤其不能用边界模式的总熵代替这一要求。
