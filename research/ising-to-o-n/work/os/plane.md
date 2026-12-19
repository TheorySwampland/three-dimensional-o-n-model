# 镜面角流的无逃逸和尺度判据

三维、零场、最近邻的 XY 自由态，固定 $\beta_\chi\le\beta\le\beta_m$。记 $X_R=\sum_{Q_R}G$，$g(r)=G(re_1)$。本页从格点 Ward 恒等式给出一个强化[反射二点下界](reflection.md)的充分条件，目标是全部尺度的 $X_R\gtrsim R^{3/2}$。该条件中的有号比较**尚待证明**。

## 镜面通量

固定 $n\ge4$、$z\in\mathbb Z^2$，令

$$
 a=(-n,0),\quad b=(n,0),\quad c=(-1,z),\quad d=(0,z),\quad
 I_n(z)=\langle\sin(\theta_a-\theta_b)\sin(\theta_c-\theta_d)\rangle .
$$

写 $h=G_{ad}=G_{bd}$、$u=G_{ac}$、$v=G_{bc}$。坐标单调性给 $0\le v\le h\le u$。在关于 $x_1=0$ 对称的有限自由盒上，[折叠通量公式 (14)](../sector/residue/fold-moment.md)说明 $I_n(z)\ge0$。那里的两项平均因反射对称正好等于此处单项。因此无限体积极限也非负。

[整面角流估计](../ising-i/wall.md)已给出只要 $G(x)\to0$ 就无逃逸的一般证明。以下保留一个与本页增幅问题直接配套的简证。若 $\liminf_R X_R/R^2>0$，则所求全尺度下界已成立。余下分支沿某列 $R\to\infty$ 有 $X_R/R^2\to0$，此时有无逃逸的精确公式

$$
 \beta\sum_{z\in\mathbb Z^2} I_n(z)=g(2n). \tag{1}
$$

确实，令 $D_R=Q_R\cap\{x_1<0\}$，同时将其中所有角平移 $t$，在 $t=0$ 对插入 $\sin(\theta_a-\theta_b)$ 的未归一化积分求导。固定 $R>n$，先在任意充分大的自由盒再取极限，得到

$$
 g(2n)=\beta\sum_{x\in D_R,\ y\notin D_R,\ y\sim x}
 \langle\sin(\theta_a-\theta_b)\sin(\theta_x-\theta_y)\rangle .
$$

除镜面以外的边有 $O(R^2)$ 条。由[角流绝对值界](direction.md)的 (5) 及[荷 Wick 界](../sector/matching.md) 的 (3)，每项绝对值至多 $(G_{ax}G_{by}+G_{ay}G_{bx})/2\lesssim X_R^2/R^6$，其中 $R\ge 2n$ 时用位置比较。故其总和沿上列趋于零，镜面部分为单调和，即得 (1)。

## 尺度回推

考虑以下局部上界，常数与 $n,z$ 无关，

$$
 I_n(z)^2\le C h^2(u^2-v^2). \tag{2}
$$

对以下推导只需各个横向环带上求和的版本。把 $|z|_\infty\le n$ 作为 $s=n$ 一组，其余取 $s=2^j n$、$j\ge1$，环带 $s/2<|z|_\infty\le s$。由[分离二点差分](../ward/flux/gap.md) 和[滑动红外界](../infrared/scale.md)，

$$
 u\lesssim X_s/s^3,\qquad
 u-v\lesssim X_s/s^4,\qquad
 X_s/s^2\lesssim X_n/n^2.
$$

第一组用 $n-1\asymp n$，其他各组用横向位移。若 (2) 逐点成立或两边先在每组求和后成立，Cauchy–Schwarz 均给该组的 $I_n$ 总和至多

$$
 C s^{3/2}(X_s/s^3)^2\lesssim X_n^2 n^{-4}s^{-1/2}.
$$

对 $s$ 求和并用 (1) 得

$$
 g(2n)\le C X_n^2/n^{9/2},\qquad
 X_{4n}-X_{2n}\le C'X_n^2/n^{3/2}. \tag{3}
$$

后式只需立方壳单点值至多 $g(2n)$。若有某个 $N$ 使 $X_N/N^{3/2}$ 足够小，从 $n=N$ 开始按二进半径应用 (3)。由于 $X_{2N}\le C_0 X_N$，只要迄今的二进值不超过 $2C_0X_N$，下一步计入后便有

$$
 X_{2^kN}\le C_0X_N+C'(2C_0X_N)^2N^{-3/2}\sum_{j\ge0}2^{-3j/2}<2C_0X_N.
$$

归纳这将使全空间磁化率有界，矛盾。因而 (2) 推出

$$
 \boxed{\quad X_N\gtrsim N^{3/2}\quad\text{对所有 }N\ge1.\quad} \tag{4}
$$

此处 (3) 是对远点函数的**上界**，(4) 来自临界发散阻止上界迭代到可和衰减。无需假定同阶半径的点值已有双边比较。

## 保留符号的判据

在有限镜面对称图上取[条件边读数](direction.md) $j,p$，按散度 $a-b$ 的重图律取平均。写 $\mathcal E$ 为取期望并对底边 $cd$ 的副本求和的正线性泛函。可将 (2) 归结到以下有界函数的正性，对任意 $\lambda>0$，

$$
 \mathcal E\left[jp\frac p{p+\lambda}\right]\ge0. \tag{5}
$$

确实，利用 $|j|\le p^2$，

$$
 \mathcal E[jp]-\lambda\mathcal E[j]
 =\mathcal E\left[jp\frac p{p+\lambda}\right]
 -\lambda^2\mathcal E\left[\frac j{p+\lambda}\right]
 \ge-\lambda^2 \mathcal E[p].
$$

优化 $\lambda$，因 $\mathcal E[j]\ge0$，得 $(\mathcal E[j])^2\le4\mathcal E[p]\mathcal E[jp]$。代入[边读数](direction.md)即得 (2)，常数一。这里没有把 $\mathcal E[|jp|]$ 替换成 $\mathcal E[jp]$。同一推导若对一组边共用 $\lambda$，并在 $\mathcal E$ 中先对整组求和，直接给出

$$
 \left(\sum_{z\text{ 在组内}} I_n(z)\right)^2
 \le \left(\sum h(u+v)\right)\left(\sum h(u-v)\right),
$$

同样足够用于 (3)。也允许 (5) 右边放宽至 $-C\lambda^2\mathcal E[p]$，优化只改变常数。

## 固定折叠重图的有限问题

设 $m$ 是删去指定副本后，把左右两半叠在一起所得的带标号重图。枚举每条非面内边放左或右的全部选择 $l$，把得到的未折叠图三定向数写作 $A_l,B_l,C_l$，沿用[定向偏差](direction.md)中的约定。省略 $B_l+C_l=0$ 的项，因这时 $A_l=0$。各提升权相等，因为对称边上的阶乘已由标号的二项分拆吸收。删去指定副本后，原重图权再乘 $(B_l+C_l)^2$，条件均值与访问概率为

$$
 j_l=\frac{B_l-C_l}{B_l+C_l},\qquad
 p_l=\frac{A_l}{B_l+C_l}.
$$

相应的 (5) 是

$$
 \sum_l \frac{(B_l-C_l)A_l^2}{A_l+\lambda(B_l+C_l)}\ge0. \tag{6}
$$

还可直接尝试较弱的二次式。令

$$
 D=\sum_l(B_l^2-C_l^2),\quad
 T=\sum_l A_l(B_l+C_l),\quad
 U=\sum_l A_l(B_l-C_l).
$$

若 $D^2\le C T U$ 对每个折叠重图成立，先取平方根再对重图用 Cauchy–Schwarz，可积回 (2)。$T,U$ 都非负，后者来自先将 $G_{ac}-G_{bc}$ 的直接配对正展开乘上 $G_{ad}$，清除真空分母后逐个折叠边重数取系数。普通的 $(B_l-C_l)^2$ 之和不会自动给出 $U$，有符号抵消仍需处理。

把 (6) 中的因子 $p/(p+\lambda)$ 改成硬截断 $\mathbf1_{\{p\ge\lambda\}}$ 时，即使逐折叠重图求和也可失败。举一有限多重图例。左内点为 $0,1,2,3$，镜面为 $5,6$，$a=0$、$b=0^*$、$c=1$、$d=5$，底图另有被删副本所依的边 $1,5$。删去指定副本后的折叠边表如下，

$$
 (2,5),(2,0),(1,6),(3,2),(6,3),(0,6),
 (5,0),(3,5),(1,3),(6,1),(6,2),(0,6).
$$

按 $t=1/p$ 分组，对 $t\le3/2$ 的非零项逐个提升计数得到

| $t$ | $1$ | $5/4$ | $4/3$ | $7/5$ | $22/15$ | $3/2$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| $\sum A(B-C)$ | 280 | 264 | -336 | 120 | -240 | -112 |

和为 $-24$。整图不截断时 $U=799$、$T=36147$、$D=1122$。这是对一般镜面对称图的一条更强离散尝试的反例，未反驳 (6) 或格点上的 (2)。计数可直接令每个提升的 $N_h$ 为 $\prod_{ij}(x_i/x_j+x_j/x_i)$ 中 $x^h$ 的系数，乘积按边表的每个副本各取一次。

## 真空双荷矩阵的行列式

另有一个不含有理函数的充分条件。对全图的边重数 $m$ 取[双定向](../switch/identity.md)的真空概率

$$
 \mathbb P(m)=Z^{-2}N_0(m)^2\prod_e\frac{(J_e/2)^{m_e}}{m_e!},
 \qquad R_{ij}(m)=\frac{N_{2i-2j}(m)}{N_0(m)}.
$$

$R$ 只须在 $N_0>0$ 时定义，因为任何有全偶散度定向的重图各点度数为偶，故也有平衡定向。它是取值在 $[0,1]$ 的半正定矩阵。确实，在 $i,j$ 外配对后，固定两点间的半边通路，平衡给中心二项系数，偏一档不会更大。以下用逐图的圈配对证明半正定性。

对固定重图的每条边给权 $\cos(\theta_u-\theta_v)$，对每点用概率 Haar 积分，归一常数为 $2^{-|m|}N_0(m)>0$。此处边权可能为负，不能直接称为概率。把余弦写成两种实分量乘积之和并给边着色。计算
$\langle\sin(2\theta_i)\sin(2\theta_j)\rangle_m$ 时，$\sin(2\theta)=2\sin\theta\cos\theta$。逐边展开后，每点非零的积分只有两色均为偶数，并且皆为正。整体旋转使该读数等于 $R_{ij}/2$。按[实坐标配对和局部标签](../sector/residue/fold-moment.md)的 (9)–(13)，去掉全部触面迹的情形，恰得

$$
 R_{ij}=2\mathbb E_m\sum_{\ell} L_\ell(i)L_\ell(j)
       +\mathbf1_{i=j}\mathbb E_m L_0(i)^2.                                \tag{7}
$$

为明确这里的固定图版本，对真空边按同色半边配对，配对权为每闭圈因子二再除以每点的半度阶乘，归一化得到概率。若点 $i$ 有 $d$ 对半边，则给这 $d$ 段及一个空位分配 $\operatorname{Dirichlet}(1,\ldots,1)$ 权，$L_\ell(i)$ 为圈 $\ell$ 的各段总权，$L_0(i)$ 为空位权。用 $\cos(2\theta_i)$ 代替上面的 $\sin(2\theta_i)$，读数相同。每个闭圈独立取公正的两色，$\cos(2\theta_i)$ 在联合矩中可用各圈色符号乘 $L_\ell(i)$ 之和再加独立反正弦变量乘 $L_0(i)$ 代替，因为条件于配对与色，$\cos^2\theta_i$ 服从两色半度各加 $1/2$ 的 Beta 律，正是空位拆成两个参数 $1/2$ 的结果。二阶矩展开即为 (7)。这同时证明半正定性。

令 $F_{ij;kl}=\langle z_i z_j\bar z_k\bar z_l\rangle$。由双定向恒等式，

$$
 \mathbb E R_{ac}=G_{ac}^2,\qquad
 \mathbb E R_{ac}R_{bd}=F_{ab;cd} F_{ad;bc},\qquad
 \mathbb E R_{ad}R_{bc}=F_{ab;cd} F_{ac;bd}.
$$

因此下列协方差排序足够推出 (2)，

$$
 \operatorname{Cov}(R_{ac},R_{bd})
 \ \le\ \operatorname{Cov}(R_{ad},R_{bc}).                                  \tag{8}
$$

确实，它等价于
$2I_n(z) F_{ab;cd}\le h^2(u^2-v^2)$，而[定向平方三角式](direction.md)给 $F_{ab;cd}\ge2I_n(z)$。也可把 (8) 写成两个 Gram 行列式的排序。取 $A,B,C$ 为全图重数上的定向数向量，内积是双定向的权 $Z^{-2}\prod_e(J_e/2)^{m_e}/m_e!$ 之和。则 (8) 等价于

$$
 \|A\|^2\|B\|^2-\langle A,B\rangle^2
 \le \|A\|^2\|C\|^2-\langle A,C\rangle^2.                                   \tag{9}
$$

这两个行列式各自非负的结论适用于任意点位，反射几何下的排序尚未证明。若在上节每个给定折叠重图的提升集合中分别有 (9)，则 $TU\ge D\sum_l A_l^2\ge D^2$，从而也足以推出 (2)。这里只需逐组推出二次式，再按 Cauchy–Schwarz 汇总，不需要假设 Gram 行列式排序本身在汇总后仍然保留。

## 单关节点时的证明

假设左侧 $a,c$ 所在子图及其右镜像只经同一关节 $w$ 与余图相接，$d$ 在余图上，也可取 $d=w$。各子图内可有任意回路。此时 (8) 成立。事实上令 $q=G_{aw}$、$k=G_{cw}$、$t=G_{wd}$，仍以 $u=G_{ac}$ 记左侧相关，令 $H=\langle z_a z_c\bar z_w^2\rangle$。给定 $z_w$ 后各部分独立，整体旋转给

$$
 h=qt,\qquad v=qk,\qquad
 F_{ab;cd}=F_{ad;bc}=hu,\qquad F_{ac;bd}=hH.
$$

因此 (8) 中第一项协方差为零，第二项为 $h^2(uH-v^2)\ge0$。最后的不等式即[同点融合的 Cauchy–Schwarz 界](../switch/identity.md) $G_{ac}H\ge G_{aw}^2 G_{cw}^2$。它还可直接由 (9) 右侧是 Gram 行列式得到。这个证明包括将镜面所有自旋刚性绑定在一起的理想化边界。真实镜面各点可独立转动，关节分解不再成立。

实际上，令 $a,c$ 所在部分与 $b,d$ 所在部分只经一个顶点相接即可，不必要求关节本身固定于镜面。在给定该点的角度后，$z_a\bar z_c$ 和 $z_b\bar z_d$ 独立，各自的条件均值还都是常数。这便使 $F_{ab;cd}=F_{ad;bc}=G_{ac}G_{bd}$，(9) 左边为零。因而即使镜面有很多点，只要 $a$ 到镜面的路径必经 $c$，同一证明依旧适用。

## 同一比较给出点下界

[近反射范数的预测界](../continuity/prediction.md)已给出 $g(R)\lesssim (r/R)g(r)$ 对所有 $R\ge r\ge1$ 成立。在 (2) 下还能推出逐点的 $g(n)\gtrsim n^{-3/2}$。对横向环带半径 $s\ge n$，位置比较给 $u\lesssim g(\lfloor c s\rfloor)$。令 $K_s(t)=G(t,z)$。同一[分离二点差分证明](../ward/flux/gap.md)给

$$
 |\Delta_{e_1}^2 K_s(t)|\lesssim s^{-2}g(\lfloor c s\rfloor)
 \quad (|t|\le n+2)
$$

在 $s\ge 8n$ 的环带上成立。这里 $c>0$ 是固定小常数。确实，取横向大坐标 $i$，使 $|z_i|\ge s/2$。当 $s\ge 8n$ 时，沿 $e_i,e_i+e_1,e_i-e_1$ 的投影间隙在周围 $c's$ 球内均大于 $c's$。在这三个方向的正转移估计中，两只点自旋的镜像范数平方可直接用 $g(\lfloor c s\rfloor)$。于是三个方向的中心二阶差分 $\delta_w=\tau_w+\tau_{-w}-2I$ 均受所需上界控制。利用恒等式

$$
 2\delta_{e_1}=\delta_{e_i+e_1}+\delta_{e_i-e_1}
 -2\delta_{e_i}-\delta_{e_1}\delta_{e_i},
$$

在最后一项中只需对 $\delta_{e_i}$ 的估计取有限平移和，便得法向二阶界。$n\le s<8n$ 时只用沿 $e_1$ 在 $t=n+O(1)$ 处的一阶估计即可。

对 $s\ge8n$ 由法向偶性与二阶估计望远镜，较小组用一阶估计，均得 $u-v\lesssim n s^{-2}g(\lfloor c s\rfloor)$。因此 (2) 给每组的通量至多 $C\sqrt n\,s g(\lfloor c s\rfloor)^2$。按逐点预测界求和得

$$
 g(2n)\lesssim n^{3/2}g(\lfloor c n\rfloor)^2.
$$

取 $c$ 为二的负整数幂，在二进尺度上写 $d_j=2^{3j/2}g(2^j)$，得某个固定 $k>0$ 满足 $d_{j+k}\le C d_j^2$。若某个充分大尺度有 $C d_j<1$，则在此等差子列上超指数衰减，与 $g(r)\gtrsim r^{-2}$ 矛盾。由单调性即得逐点下界。若前面无逃逸讨论中的 $X_R\gtrsim R^2$ 分支发生，直接用 $X_r\lesssim r^2$ 先将足够小的内盒剔除，也有 $g(n)\gtrsim1/n$。

这里用到的预测界只比较两个正间距的反射配对。在接触质量占优时，通常滑动红外里的 $X_r/r^3$ 可能显著大于 $g(r)$。仍需证明的是 (2) 或等效的环带控制。
