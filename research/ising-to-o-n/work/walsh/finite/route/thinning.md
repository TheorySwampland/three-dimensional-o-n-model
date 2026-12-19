# 奇绕圈的独立稀释和固定分位数判据

在任意有限铁磁零场 XY 图上，取[普通单层配对圈](../../../lee/circuit.md)。给每条边指定 $b_e\in\mathbb F_2$，沿圈按经过次数相加。令 $\mathcal O$ 为 $b$ 总和奇的圈构成的随机点集，保留同一几何圈的重数。这里几何圈包含经过的顶点、边和次序，忽略展开时临时使用的副本编号。记 $N=|\mathcal O|$。由[反射与双盖](torus.md)知 $\mathbb P(N=0)=\Theta_b$ 是这组边插入同一个单分量反射的配分比。

## 独立稀释

**定理。** 存在有限随机圈族 $\mathcal K$，使 $\mathcal O$ 的分布等于对 $\mathcal K$ 的每个圈独立以概率 $1/2$ 保留后的分布。写 $K=|\mathcal K|$，则

$$
G(z)=\mathbb E z^N=\mathbb E\left(\frac{1+z}2\right)^K,
\qquad
G(-1)=\mathbb P(K=0)=\frac{Z(\pi b)}{Z(0)}>0.\tag{1}
$$

这里 $Z(\pi b)$ 是按 $b$ 插入转角 $\pi$ 的配分，作用于两个分量。$\mathcal K$ 是下文给出的辅助圈族，不是普通双盖上的圈。

**证明。** 对有序互异的 $k$ 个奇圈 $L=(\ell_1,\ldots,\ell_k)$，按副本区分是否互异。对任意非负有界函数 $f(L)$，有

$$
\mathbb E\sum_L f(L)(-1)^{N-k}\ge0.\tag{2}
$$

事实上，用[标记删除公式](../../../lee/circuit.md#单圈与全体)逐个删除这 $k$ 个圈。各次被标记圈的几何和删弱参数的积分权非负，余圈构成某个 $J'_e=p_xp_yJ_e$、$0\le p_x\le1$ 的普通圈族。对余圈的条件平均为

$$
\mathbb E_{J'}(-1)^{N}= Z_{J'}(\pi b)/Z_{J'}(0)>0,
$$

因为每个圈的旋转归一化迹正是其奇偶符号，而角积分的原始实指数权严格正。删除公式用于有符号函数可以先分正负部，有限图的总副本数有任意指数矩，故此处均可积。$k=0$ 即已给出 (1) 对 $G(-1)$ 的识别。

对任一有界圈函数 $u$，按标记子集展开

$$
\begin{aligned}
\mathbb E\prod_{\ell\in\mathcal O}(2u(\ell)-1)
&=\sum_{k\ge0}\frac{2^k}{k!}
\mathbb E\sum_L (-1)^{N-k}\prod_{j=1}^k u(\ell_j).
\end{aligned} \tag{3}
$$

级数绝对收敛。(2) 说明右边各阶都是非负测度与 $u^{\otimes k}$ 的积分。取 $u\equiv1$ 得测度总质量为一，因而可用这些测度抽取 $\mathcal K$，忽略顺序。再取 $u=(1+z)/2$，其中 $z$ 是任意 $[0,1]$ 值圈函数，得到

$$
\mathbb E\prod_{\ell\in\mathcal O}z(\ell)
=\mathbb E\prod_{\ell\in\mathcal K}\frac{1+z(\ell)}2.
$$

有限图上的有限游走只有可数多种，取有限种类的联合概率母函数即确定圈族分布，证明完成。

## 均值与分位数

由 $\mathbb E K=2\mathbb E N$ 和 Jensen 不等式，

$$
\boxed{\qquad
\Theta_b=\mathbb E 2^{-K}\ge 4^{-\mathbb E N}.
\qquad}\tag{4}
$$

还有一个只需小值概率的版本。任取整数 $m\ge0$ 和 $0<t<1$，写 $\alpha(t)=\log_2(2/(1+t))\in(0,1)$。则

$$
\boxed{\quad
t^m\mathbb P(N\le m)\le G(t)=\mathbb E(2^{-K})^{\alpha(t)}
\le \Theta_b^{\alpha(t)}.\quad} \tag{5}
$$

特别可取 $t=1/2$。同一稀释对任意确定的奇圈子类同时成立。例如只取直径或长度在一给定范围内的奇圈，记数为 $N'$，则 (4)–(5) 左右对应换成 $N'$ 和 $\mathbb P(N'=0)$ 仍成立。没有声称不同子类的圈数相互独立。

## 三维立方环面的等价条件

取固定 $0<\beta<\infty$，最近邻零场周期立方体，边长 $n=2^j\ge4$。只选择第一方向的一道接缝，$N_n$ 为绕数为奇整数的普通单层圈数，$W_n$ 为守恒整数流的总绕数。下列条件等价。

* $\inf_n\mathbb P(W_n=0)>0$。
* 存在常数 $m<\infty$、$\delta>0$，使每个 $n$ 都有 $\mathbb P(N_n\le m)\ge\delta$。
* $\sup_n\mathbb E N_n<\infty$。

由 (5) 和 [反射概率不超过零荷质量](../../../embedding/association/reflection.md)，第二项给第一项。第三项由 Markov 不等式给第二项，或由 (4) 直接给第一项。反过来用[零绕数与热迹](../../../ising-ii/winding.md)及[立方方差判据](../../../embedding/cover.md)，第一项推出 $\sup_n\operatorname{Var}W_n<\infty$。由[单层圈公式](../../../lee/circuit.md)，

$$
\mathbb E N_n\le \mathbb E\sum_\ell w_\ell^2=\operatorname{Var}W_n,
$$

故得第三项。特别地，建立正向估计时既不需要给一条圈的多次绕行付平方权重，也不需要先行排除非零偶绕数。这个结论借助了三维立方环面的既有等价定理。一般有限图上本页只证明稀释与 (4)–(5)，没有得到反向的方差上界。临界点下固定分位数条件仍待证明。

## 一般自旋维数与场腿

同一稀释适用于任意整数 $D\ge1$ 的 $O(D)$ 单位球面自旋。在零场，令 $R_r$ 为翻转指定 $r$ 个分量的正交反射，$0\le r\le D$。在各条 $b_e=1$ 的边上插入 $R_r$，则

$$
\frac{Z(R_r)}{Z(I)}=\mathbb E(1-2r/D)^N
=\mathbb E(1-r/D)^K. \tag{6}
$$

这里 $N,K$ 随自旋维数变化。同一维数内，一个 $K$ 同时给出所有 $r$ 的读数。特别地 $r<D$ 时有 $Z(R_r)/Z(I)\ge(1-r/D)^{2\mathbb E N}$。

为核对删除步骤，度 $2m$ 的每个配对权为 $2^{-m}\Gamma(D/2)/\Gamma(m+D/2)$，闭圈权为 $D$。在一个点删掉 $k\ge1$ 对，剩余 $m$ 对，配对权之比是

$$
2^{-k}\frac{\Gamma(m+D/2)}{\Gamma(m+k+D/2)}
=2^{-k}\int_0^1 u^m\frac{u^{D/2-1}(1-u)^{k-1}}{(k-1)!}\,du .
$$

$k=0$ 取单位点质量 $u=1$。标记带编号圈抵消边阶乘后，所有额外常数非负，$u^m$ 对余下每个半边各给 $\sqrt u$，所以余图仍为点乘删弱的模型。取 $R_D=-I$ 时每一奇圈的迹比为 $-1$，余图带符号积分严格正，故 (2)–(3) 原样成立。再用 $R_r$ 的归一化迹得到 (6)。$D=1$ 时 (6) 只读到 $\mathbb P(K=0)$，并未从奇圈均值直接给 Ising 反周期比值下界。

还可在任意顶点加固定纵轴的非负场腿，给每条内边和场腿类型指定一个二元标记。将圈与两场腿之间的路都按标记总和分奇偶，(2)–(3) 对整个奇对象族成立。删除一条带场腿的路时同样按实际消去的配对数用上式，余场乘相应 $\sqrt u$，标号场腿抵消场阶乘。余图的符号平均用内边乘 $-I$、场腿乘 $-1$ 的实指数积分，仍严格正。故只保留奇闭圈、只保留某几类奇开路，或同时作几何限制，均有相应的 $1/2$ 稀释。若 $R_r$ 固定纵轴且场腿没有标记，则所有开路贡献一，(6) 用奇闭圈的边缘稀释即可。

## 一般矩阵给出的几何子类

在零场 $O(D)$ 图上，给每条有向边指定实矩阵 $U_e$，算子范数不超过一，反向边取转置。圈 $\ell$ 的有序乘积归一化迹为 $c(\ell)=D^{-1}\operatorname{Tr}\prod_{e\in\ell}U_e$，与起点和定向无关。若确定的几何圈类 $\mathcal A$ 满足 $c(\ell)\le-\eta$ 对每条 $\ell\in\mathcal A$ 成立，其中 $0<\eta\le1$，则普通圈族限制到 $\mathcal A$ 的点过程，是某个随机圈族独立以概率 $1/(1+\eta)$ 保留的结果。因此

$$
\mathbb P(\#\mathcal A=0)\ge
\left(\frac{\eta}{1+\eta}\right)^{(1+\eta)\mathbb E\#\mathcal A},
$$

其中 $\#\mathcal A$ 计样本中落在该类的圈数。

事实上，对任意有界函数 $a(\ell)\ge c(\ell)$，有 $\mathbb E\prod_\ell a(\ell)\ge0$。展开每个因子为 $c+(a-c)$，标记所有选到非负差的圈并删除，余图乘积 $\prod c$ 的平均恰为删除后将内积替换为 $s_x^{\mathsf T}U_e s_y$ 的实指数配分比，故非负。将 $a$ 取为 $\mathcal A$ 内的 $-\eta$ 和其余圈上的一，即得对应于 (2) 的删弱后符号平均非负。式 (3) 中将 $2u-1$ 换为 $(1+\eta)u-\eta$ 即完成证明。

例如 XY 中给第一方向接缝加转角 $\pi/2^j$，可分别取任意一个类 $w\equiv 2^j\pmod {2^{j+1}}$，此时 $\eta=1$。这是各类分开成立的结论，不能未经证明将不同转角给出的辅助圈族合成同一个独立稀释。

## 实角代价与圈数指数矩

返回零场 XY。给边任意实相位 $A$，记 $w_\ell(A)$ 为沿有向圈的相位和，$c_\ell=\cos w_\ell(A)$，$\Phi(A)=Z(A)/Z(0)$，$D(A)=-\log\Phi(A)$。对任意有界非负圈函数 $f$ 有

$$
\mathbb E\prod_\ell(c_\ell+f(\ell))\ge
 \Phi(A)\mathbb E\prod_\ell(1+f(\ell)).\tag{7}
$$

按选到 $f$ 的各个圈作标记并删除。左边各阶余图因子为 $\Phi_{J'}(A)$，而右边相同积分中的对应因子为 $\Phi_J(A)$。由[实相位 Rayleigh 比较](../../../lee/phase/rayleigh.md)，$0\le J'\le J$ 给出 $\Phi_{J'}(A)\ge\Phi_J(A)$。各阶被积量非负即得结论。取 $f=1-c$ 得

$$
\boxed{\quad
(\log 2)\,\mathbb E\sum_\ell (1-c_\ell)
\le \log\mathbb E\prod_\ell (2-c_\ell)\le D(A).
\quad}\tag{8}
$$

第一式也用独立稀释。给定普通圈，逐圈独立以概率 $(1-c_\ell)/2$ 做记号，记标到的圈数为 $B$。则 $\mathbb E3^B=\mathbb E\prod(2-c_\ell)$。标记数 $B$ 有 (1) 的独立稀释表示，因为在 (2) 给定选出的 $k$ 个被标圈后，其余圈的符号平均为 $\prod c_\ell$，删弱图上仍严格正。记相应辅助总数为 $L$，则 $\mathbb E L=2\mathbb E B=\mathbb E\sum(1-c_\ell)$，$\mathbb E3^B=\mathbb E2^L\ge2^{\mathbb E L}$。

特别地，$A=\pi b$ 时得

$$
-\log\Theta_b\le 2(\log 2)\mathbb E N
\le \log\mathbb E3^N\le D(\pi b).
$$

在[热迹](torus.md#热迹与纵场比较)的柱图上还有 $H(n)\le 4(\log 2)\mathbb E N$。若在一道接缝取常角并对角度取均匀平均，则 (8) 左端给出全部非零绕数圈的平均数乘 $\log 2$，没有多次绕行权重。

对前面的二进绕数类，这给出另一种解释。先取 $A=\pi/2^j$ 的接缝相位，按各自的 $(1-c_\ell)/2$ 独立做记号。目标类中的圈必然被标，其他类也允许被标。(8) 证明中被标的整个点过程满足独立二分之一稀释，最后才限制到目标类。这样无需假定其他类的余弦为一或非负。

## 允许按圈族选择方向

在三维各向同性立方体上，$v_\ell\in\mathbb F_2^3$ 是每个圈的模二绕向量。记 $B_n$ 为最多能选出的互不共用圈的三元组数，要求每组三个向量都张成 $\mathbb F_2^3$。这里不同组的圈可以经过相同的格点，互异性按圈副本计。对每个非零掩码 $b$，记 $N_b=\#\{\ell:b\cdot v_\ell=1\}$。有逐样本不等式

$$
 B_n\le\min_{b\ne0} N_b\le3 B_n.
$$

第一式因为任一基总有一个向量不垂直于 $b$。去掉达到最大值的各组三元组后，余圈必张成真子空间，因此存在一个非零 $b$ 与所有余圈垂直，得到第二式。由 (5)、并界和[多向反射比较](torus.md#单层事件和同调秩)，对整数 $m\ge0$ 有

$$
\Theta_{\{1\}}\le \mathbb P(B_n\le m)
\le 7\,2^{3m}\Theta_{\{1\}}^{\log_2(4/3)}.
$$

故立方零绕数质量一致正也等价于 $\mathbb P(B_n\le m)$ 对某个固定 $m$ 一致正。这个条件允许决定例外圈以后才选择方向。它没有排除真实临界律下能同时找到很多组基的可能性。

## 三向行列式

保留完整整数绕向量 $w_\ell\in\mathbb Z^3$，定向任取，令 $S=\sum_\ell w_\ell w_\ell^{\mathsf T}$。则

$$
B_n^3\le\det S,\qquad
\mathbb E\det S\le\det\mathbb ES=(\operatorname{Var}W_n)^3.\tag{9}
$$

第一个不等式在 $S$ 奇异时直接由三向张成判据成立。否则，对一组基记 $S_j$ 为其三圈矩阵之和，$\det S_j$ 为奇整数的平方，至少为一。由算术几何均值，

$$
3(\det S)^{-1/3}
\le 3(\det(S^{-1/2}S_jS^{-1/2}))^{1/3}
\le \operatorname{Tr}(S^{-1}S_j).
$$

对互不共用圈的各组求和，右端至多三，得到第一式。

第二式用 Cauchy–Binet 将 $6\det S$ 展开为所有有序互异三圈的 $\det(w_1,w_2,w_3)^2$ 之和。固定任意两个向量后，此式是第三个向量的线性函数的平方。先标记删除头两个圈，余圈在删弱图上的相应平方和均值至多是普通图上的均值。这正是[实相位 Rayleigh 比较](../../../lee/phase/rayleigh.md)与[圈平方和公式](../../../lee/circuit.md)用于任意三向接缝线性组合。于是第三个圈可以放宽为独立普通样本中的求和。再固定这个独立向量，对前两个圈同样删除头一个，把第二个放宽为另一个独立样本中的求和。所得三个独立样本上的三重和均值等于 $6\det\mathbb ES$，由行列式的排列展开即得。立方对称性给 $\mathbb ES=(\operatorname{Var}W_n)I_3$。

因此 $\inf_n\mathbb P(W_n=0)>0$ 还等价于 $\sup_n\mathbb E\det S<\infty$，也等价于存在固定 $M<\infty$ 使 $\inf_n\mathbb P(\det S\le M)>0$。正向用立方方差判据和 (9)，反向只用 (9) 第一式及上一节。该条件检查同一圈族的三向绕行是否共同铺满三个方向，并未将三个绕向量当作独立样本来作下界。
