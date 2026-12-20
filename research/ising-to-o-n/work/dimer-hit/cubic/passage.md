# 用两点接口传递键的正关联

考虑有限铁磁零场自由球面图，令 $C_{ij}=s_i\cdot s_j$。本页处理一列子图依次沿两点粘合时，两端读数的正关联。相邻两点接口有公共顶点时可保留很大的子图。特别地，
$$
 \boxed{\quad
 N=3,\quad G\setminus\{b,d\}\text{ 中 } a,c\text{ 分离}
 \quad\Longrightarrow\quad \operatorname{Cov}(C_{ab},C_{cd})\ge0 .
 \quad}                                                              \tag{1}
$$
$G$ 可任意大，$\{a,b,c,d\}$ 取互异点，$N=2$ 亦然。这里与[条件均值的绝对值界](two-pin.md#分离结论)分享同一分离条件。

## 两个条件均值

取两个接口点的自旋内积 $x$，将已积分的图在这两个方向上的权记作 $H(x)>0$，带入第一个键读数后的权记作 $\dot H(x)$。由[两端有效核](angle.md)或直接用符号条件化，$H$ 不减。在 $0\le X\le1$ 上记
$$
 a_H=\frac{H(X)-H(-X)}{H(X)+H(-X)},\qquad
 P_H(X)=\frac{\dot H(X)}{H(X)},\qquad
 L_H(X)=\frac{\dot H(X)+\dot H(-X)}{H(X)+H(-X)}.
$$
沿用[串并联图传递](../../continuity/series.md#一阶插入在消点中的传递)的条件
$$
           P_H,L_H\text{ 不减},\qquad P_H\ge L_H.                      \tag{2}
$$
写 $P_H(-X)=\dot H(-X)/H(-X)$。后一条等价于 $P_H(X)\ge P_H(-X)$。初始读数为本接口的 $x$ 时，$P_H(X)=X$、$L_H=Xa_H$ 满足 (2)。

若在正负号上再给偏置 $r\in[0,1]$，即给 $\pm X$ 的权再乘 $1\pm r$，则条件均值为
$$
 (1-\rho)L_H+\rho P_H,\qquad
             \rho=\frac{r(1+a_H)}{1+ra_H}.                            \tag{3}
$$
它随 $X,r$ 各自不减。任意额外的正且不减的两端权乘到 $H,\dot H$ 上都会保持 (2)。对 $r<0$，即使未必随 $X$ 不减，该均值仍随 $r$ 不减。

若两个图只共用一对端点，各自的键在此接口满足 (2)，则粘合后两个键正关联，还可在此接口另附任意两端铁磁图。事实上给定接口两自旋，两键条件独立。给定内积绝对值后，两个条件均值都对符号递增，对符号再平均后的均值由 (3) 都对绝对值递增。全协方差公式两次即得。

## 共端点的任意模块

输入接口 $(a,b)$ 携带满足 (2) 的 $H,\dot H$。在其上粘合含 $a,b,d$ 的一张新图 $G$，输出接口取 $(d,b)$。新图只通过 $a,b$ 接触此前积分的部分。若下述条件成立，则输出仍满足 (2)：

* 在 $G\setminus\{b\}$ 的支撑图上，任意非负边权的 $O(N-1)$ 模型均有两键正关联，要求测量的是该支撑图的边。

因此 $N=2,3$ 时新图任意。$N\ge4$ 时可取删去 $b$ 后[树宽至多二](../../continuity/series.md)的任意图，亦可用[四点完全图](tetrahedron.md)等已知图类。

**证明。** 钉 $s_b$ 为第一坐标轴，记其余点的第一分量为 $X_i=\sigma_i r_i$，$r_i\ge0$，$\sigma_i=\pm1$。给定全部 $r_i$，横向方向是 $O(N-1)$ 图，边权为 $J_{ij}\sqrt{1-r_i^2}\sqrt{1-r_j^2}$。符号另成独立的 Ising 图，边权 $J_{ij}r_i r_j$，场 $J_{ib}r_i$，在 $a$ 处还要乘 $H(\sigma_a r_a)$。最后一个因子等于单点权乘场
$\operatorname{arctanh}a_H(r_a)$ 的指数，所加场非负且随 $r_a$ 不减。

在不指定 $\sigma_d$ 和指定 $\sigma_d=+1$ 两种情形，$r$ 的边缘分布都满足 FKG 格条件。相对乘积单点测度，它是两个方向配分函数与单点函数的乘积。横向配分函数的混合对数导数非负，因为所有耦合的一阶导数非正、不同半径的二阶导数非负，边均值和两键协方差均非负。符号配分函数同理由 Griffiths 不等式，固定 $\sigma_d=+1$ 后相关边改成其余点的非负场也保持结论。可在开区间内计算后取连续极限。这与[两块振幅](../../os/vector/fkg/README.md#振幅的同号性)的证明相同。

固定 $r$，在两种情形中，输入键的条件均值均由 (3) 给出，其中 $X=r_a$，偏置为去掉 $H$ 后 Ising 图中的 $\langle\sigma_a\rangle$。由 Griffiths 及全部耦合和场的单调性，该偏置非负并随所有半径不减，故条件均值亦然。再给定 $r_d=Y$，由格条件，其余半径的条件律随 $Y$ 随机增大。因此输出的 $L,P$ 分别不减。

固定 $r_d$ 时再指定 $\sigma_d=+1$，首先在给定全部半径时使 $\langle\sigma_a\rangle$ 不减，故输入键的条件均值不减。然后对半径律的重加权为原符号系统中 $\mathbb P(\sigma_d=+1\mid r)$，这也随所有半径不减。半径条件律正关联，所以两步均不减。这就证明了 $P\ge L$。

(1) 取 $bd$ 为中间接口，分别从 $ab$ 和 $cd$ 传至此接口即可。只含 $b,d$ 或只接触其中之一的其它部分可留在接口处。

## 四点图的对边传递

以 $12$ 为输入、$34$ 为输出，中间四条边 $13,14,23,24$ 取任意非负耦合。可在两条接口上各附任意两端铁磁图。由[四点核](tetrahedron.md)的 (5)、(8) 和最后一节，(2) 从输入传到输出。这一步不限制分量数 $N\ge2$。

## 图的粘合

以上传递可逐层使用。每一层只需通过当前的一对点接触已经处理的部分，两接口允许共用一个点。额外两端图在接口上以乘法合入。所有中间物理权都是两端角核，故适用上述规则。尤其可取任意多个四点完全图依次沿对边粘合，各层的交叉耦合都任意，两头的接口键正关联。两侧也可分别向中间传递。

在三分量情形，一列子图中每一步或为有公共端点的任意模块，或为四点图的两条对边，因而任意接口变化均可在四点图内实现。这里假设处理完的一侧只经两点接口接触另一侧，没有覆盖一般的三点接口。

## 删点二点的定量比较

记 $D_i=\sum_j J_{ij}$，$g_{ij}=\langle C_{ij}\rangle$，上标 $\setminus b$ 表示删除 $b$ 的自由图。若删 $b$ 后满足本页共端点传递的横向假设，则
$$
 \boxed{\quad
 \frac{e^{-2D_b}}{N}g_{ad}^{\setminus b}
 \le\operatorname{Cov}(C_{ab},C_{bd})
 \le\frac{e^{D_b}}{N}g_{ad}^{\setminus b}.
 \quad}                                                              \tag{5}
$$
若 $a,c$ 在删 $b,d$ 后分离，且分别删 $b$、删 $d$ 后都满足横向假设，则
$$
 \boxed{\quad
 \frac{e^{-2(D_b+D_d)}}{N}g_{ad}^{\setminus b}g_{bc}^{\setminus d}
 \le\operatorname{Cov}(C_{ab},C_{cd})
 \le\frac{\pi^2}4 e^{2(D_b+D_d)}
                g_{ad}^{\setminus b}g_{bc}^{\setminus d}.
 \quad}                                                              \tag{6}
$$
特别地，$N=2,3$ 时不再需要图形假设，(6) 只要求分离。两式的上界不需要横向假设。

**下界。** 钉住 $b$，仍用 $X_i=\sigma_i r_i$。固定各半径，令 $h_i=J_{ib}r_i$，记符号 Ising 的配分函数为 $Z_h$，零场二点为 $\Gamma^0_{ad}$。有
$$
 \operatorname{Cov}_h(\sigma_a,\sigma_d)\ge
           e^{-\sum_i h_i}\frac{Z_0}{Z_h}\,\Gamma^0_{ad}.              \tag{7}
$$
事实上用固定正号的幽灵点实现全部场。按 Edwards–Sokal 耦合，左边等于 $a,d$ 在同一非幽灵簇的概率，加上两点各自连接幽灵的指示函数协方差，后者由随机簇 FKG 非负。只保留全部幽灵边断开的事件。给定符号时，该事件的概率为 $\exp(-2\sum_{i:\sigma_i=+1}h_i)$，与原场权相乘正好为 $\exp(-\sum h_i)$。余下的连通概率由零场符号二点给出。

对 (7) 乘 $r_a r_d$ 后积分。半径间的另一个协方差项非负，由振幅 FKG 与 Griffiths 得到。半径律相对删点零场半径律的变化正比于 $Z_h/Z_0$，与 (7) 中的比消去，归一化分母至多 $e^{D_b}$。故得到 (5) 的下界。

同样的证明在固定 $r_d=Y$ 后成立。令 $t=C_{bd}$、$a_*(Y)=\mathbb E[\operatorname{sign}(t)\mid |t|=Y]$，并记
$$
 m_a(t)=\mathbb E[C_{ab}\mid C_{bd}=t],\qquad
 \Delta_a(Y)=m_a(Y)-m_a(-Y).
$$
按固定 $Y$ 的版本，并在零场删点图用旋转不变性
$\mathbb E_0[X_a\mid X_d]=g_{ad}^{\setminus b}X_d$，得
$$
 \frac{1-a_*^2}{2}\Delta_a(Y)
 =\operatorname{Cov}(X_a,\sigma_d\mid r_d=Y)
 \ge e^{-2D_b}g_{ad}^{\setminus b}Y .                                \tag{8}
$$
交换两组得到 $\Delta_c(Y)$ 的对应式。分离条件下给定 $t$ 两键条件独立。由共端点传递，两键在给定 $|t|$ 下的均值都是不减函数，因此只保留条件协方差一项，
$$
 \operatorname{Cov}(C_{ab},C_{cd})
 \ge \mathbb E\left[\frac{1-a_*^2}{4}\Delta_a\Delta_c\right]
 \ge e^{-2(D_b+D_d)}g_{ad}^{\setminus b}g_{bc}^{\setminus d}\,\mathbb E t^2 .
$$
由[二次球谐非负性](angle.md#保留至少两条跨端链的代价)，$\mathbb E t^2\ge1/N$。这证明 (6) 的下界。

**上界。** (5) 先用[钉住单点的横向支配](../pin.md)控制纵向协方差。横向二点在给定其余坐标后由零场 Ising 符号给出非负读数，钉住 $b$ 产生的场不涉及横向符号，重加权至多 $e^{D_b}$，归一化分母由零场 Jensen 至少为一。这给出 (5) 的上界。

为证 (6)，钉住 $s_b=e_1,s_d=\cos\theta\,e_1+\sin\theta\,e_2$。记 $m_a^{\rm vec}$ 为此时的向量均值。由[两端角核式 (3)](angle.md#两个方向的均值)，
$$
 \left|\frac{d m_a^{\rm vec}}{d\theta}\right|
     \le \frac{m_a^{\rm vec}\cdot e_2}{\sin\theta}
     \le e^{2D_b}g_{ad}^{\setminus b},\qquad 0<\theta<\pi .
$$
末步固定除第二坐标符号外的全部坐标。删去 $b$ 前后符号模型不变，因 $d$ 的第二坐标为正，条件均值非负。恢复 $b$ 所产生的密度比至多 $e^{2D_b}$，而删点图中均值的第二坐标恰为 $g_{ad}^{\setminus b}\sin\theta$。于是 $m_a(t)$ 的振幅至多 $\pi e^{2D_b}g_{ad}^{\setminus b}$。对 $m_c(t)$ 同样估计，给定 $t$ 的独立性与有界变量的方差界给出结论。
