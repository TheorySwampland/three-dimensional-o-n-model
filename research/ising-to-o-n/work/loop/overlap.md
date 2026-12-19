# 双副本重叠压力的高斯极点判据

## 结论与范围

取两份独立同分布的零场自旋 $s,s'$，内部旋转对称，分量数为 $N$。记

$$
C_{xy}=\mathbb E s_x^1s_y^1,\quad
Y_w=\sum_x w_x\, s_x\cdot s'_x,\quad
K=\sqrt w\,C\sqrt w,\quad
b=\sqrt{\operatorname{tr}K^2},\quad
\lambda_*=b/\|K\|_{\mathrm{op}}.
$$

$w$ 同时表示非零非负权及相应对角阵。这里只用有限支撑，假设 $b>0$。定义

$$
Z_w(\lambda)=\mathbb E\exp(\lambda Y_w/b).
$$

注意 $C$ 是每个分量的协方差，故 $\mathbb E Y_w^2=N b^2$。对于由同协方差高斯自旋得到的双副本，恰有

$$
Z_w^{\mathrm{Gauss}}(\lambda)
=\det(I-\lambda^2K^2/b^2)^{-N/2},\qquad |\lambda|<\lambda_*,
$$

并在 $|\lambda|\ge\lambda_*$ 时发散。以下在有限图自由铁磁 XY、Ising 以及相应的自由无限体积极限中，证明极点内的统一控制和极点处的定量必要发散。一般 $N$ 的下界只需相应测试方向的 Lee–Yang 乘积表示和内部旋转对称性。

取 $f\ge0$，支撑在 $w>0$ 的集合。记

$$
F=\sum_x f_x s_x,\quad V=f^TCf>0,\quad
d=-\frac{\kappa_4(F^1)}{3V^2},\quad
q=\frac{\lambda V}{b\sum_x f_x^2/w_x}.
$$

以下 $\lambda\ge0$，分母求和只在 $w>0$ 上进行。主要结论是

$$
\begin{aligned}
\log Z_w(\lambda)&\le \frac{N\lambda^2}{2[1-(\lambda/\lambda_*)^2]},
&&\lambda<\lambda_*,\\
Z_w(\lambda)&\ge c_N d^{-N/4},
&&q\ge1,\\
\liminf_{d\to0}d\log Z_w(\lambda)&\ge2(\log q_0-1+q_0^{-1}),
&&q\ge q_0>1 .
\end{aligned}
\tag{1}
$$

第三行意指任意满足条件的图、权和测试的序列。若 $u$ 是 $K$ 的非负最大特征向量，可取 $f=\sqrt w\,u$，此时 $q=\lambda/\lambda_*$。例如按照 XY 的点积记号 $G=2C$，若用 $\widetilde b^2=\sum w_xw_yG_{xy}^2$ 除 $Y_w$，相应的极点在 $2\widetilde b/\|\sqrt w\,G\sqrt w\|_{\mathrm{op}}$。

这给出一个单测试非高斯性判据。只要在一列尺度上 $q\ge1$ 且重叠配分函数 $Z_w(\lambda)$ 一致有界，$d$ 就有统一正下界。同分量 Wick 上界给出矩一致可积，故方差归一后的该测试若有弱极限，必非高斯。极点以下的高斯上界本身不能证明这个条件。

## 极点以内

先证明 XY 的带标签复 Wick 界。用 $z_a=e^{i\theta_a}$，对任意两列顶点 $a_1,\ldots,a_k$ 与 $b_1,\ldots,b_k$ 有

$$
0\le \left\langle\prod_j z_{a_j}\bar z_{b_j}\right\rangle
\le\sum_{\pi\in\mathfrak S_k}\prod_j G_{a_j b_{\pi(j)}}.
\tag{2}
$$

按[定向展开](../switch/identity.md)式 (1)，把电荷 $P=\sum_j(a_j-b_j)$ 与真空叠加，和、差层的电荷都是 $P$。在和层给全部正负外腿加标签，逐点把每个正半边与一个负半边均匀配对，故 $a_1$ 接到某个 $b_j$。只在和层反向这整条开放迹，同时反转它的两个外腿。局部配对的分母不变，差层不动。这个映射在指定 $j$ 的事件上可逆，像包含于和层源 $P-2a_1+2b_j$、差层源 $P$ 的配置。还原原副本，其总质量上界是剩余 $k-1$ 对外腿的关联乘 $G_{a_1 b_j}$。对 $j$ 求和再递推即可。同址的两条外腿若直接互配，照样能在长度零的迹上反转。参考 [van Engelenburg 与 Lis 附录 A](https://arxiv.org/abs/2110.09465) 的路径切换。

对 $\mathbb E|\sum w_xz_x\bar z'_x|^{2k}$ 展开，得到以非负权相乘的 (2) 左侧的平方和。右侧对应复圆对称高斯变量的同阶矩。整体相位对称把复模矩比较转成实部偶矩比较。Ising 情况对 $\mathbb E Y_w^{2k}$ 用普通 Wick 上界的平方即可，证明可参看[配对聚簇](../os/cluster.md)。因此两种模型均有 $Z_w(\lambda)\le Z_w^{\mathrm{Gauss}}(\lambda)$。对每个高斯协方差特征方向分别积分即得行列式，取对数后用 $-\log(1-r)\le r/(1-r)$ 得 (1) 第一行。

## 从重叠到一个磁化方向

对任意有限维随机实向量 $X$ 和独立同分布的 $X'$，若 $B\succeq A\succeq0$，则

$$
\mathbb E (X^T B X')^k
= (\mathbb E X^{\otimes k})^T B^{\otimes k}(\mathbb E X^{\otimes k})
\ge\mathbb E (X^T A X')^k.
$$

只需相应矩存在。张量幂之差逐个因子展开，每项均为半正定阵的张量积。对格点自旋把空间矩阵张量上 $I_N$，由加权 Cauchy–Schwarz，

$$
w\succeq \frac{ff^T}{\sum_x f_x^2/w_x}.
$$

从而记 $T=F/\sqrt V$，就有

$$
Z_w(\lambda)\ge \mathbb E e^{q T\cdot T'}.
\tag{3}
$$

这是矩张量上的比较，并不要求两种重叠逐样本有序。这里的最优测试由 $K$ 的 Rayleigh 商给出。XY 和 Ising 的 $K$ 逐项非负，最大特征向量可以取非负。

## 零点权的无重复抽样

由[单点谱表示](../lee/response.md)及其总方向推论，归一化的磁化分量满足

$$
\mathbb E e^{t T^1}=\prod_j(1+p_j t^2/2),\qquad
p_j>0,\quad \sum_j p_j=1,\quad\sum_j p_j^2=d.
$$

以概率 $p_j$ 独立抽取下标，$P_k$ 表示前 $k$ 次互不重复的概率，$P_0=1$。比较系数即有

$$
\mathbb E(T^1)^{2k}=(2k-1)!!\,P_k.
$$

向量 $T$ 的旋转对称性使 $\mathbb E|T|^{2k}=2^k (N/2)_k P_k$，其中 $(u)_k=u(u+1)\cdots(u+k-1)$。这可从标准高斯向量的半径与单位方向独立得到，含 $N=1$。再对 $T'$ 先积分，

$$
\mathbb E e^{q T\cdot T'}=\sum_{k\ge0}\frac{(N/2)_k}{k!} q^{2k} P_k^2.
\tag{4}
$$

并集界给 $P_k\ge 1-\binom k2 d$。取 $k\le d^{-1/2}$ 时各项 $P_k\ge1/2$。对这些项求和，用 $\sum_{k=0}^n (u)_k/k!=(u+1)_n/n!\asymp_u(n+1)^u$，得 (1) 第二行。

还可以向更高阶推进。当前 $j$ 次互不重复且 $P_j>0$ 时，首个下标的条件分布正比于 $p_i e_{j-1}(p_{\ne i})$，其中 $e_m$ 表示初等对称函数。若 $p_i\ge p_l$，则 $e_{j-1}(p_{\ne i})\le e_{j-1}(p_{\ne l})$。因此相对于原概率 $(p_i)$，这次重加权只能减小抽中下标的平均权重，条件期望至多为 $\sum_i p_i^2=d$。这也可直接用两个独立下标的反向单调协方差证明。由交换性，已抽到的下标总权的条件期望至多 $jd$，于是

$$
P_k\ge\prod_{j=0}^{k-1}(1-jd)\qquad ((k-1)d<1).
$$

对固定 $q_0>1$ 选 $k=\lfloor(1-q_0^{-1})/d\rfloor$。只保留 (4) 的这一项，取对数乘 $d$，升阶乘比产生的项为 $O_N(d\log(1/d))$。剩余项的下极限至少为

$$
2\int_0^{1-1/q_0}\log(q_0(1-u))\,du
=2(\log q_0-1+q_0^{-1}).
$$

这证明最后一行。有限支撑的各个公式可在自由态盒穷竭下逐式传递，既未更换边界态，也未交换临界尺度和有限图极限。

## 缺口

当 $w$ 是半径 $R$ 的立方块指示函数，若 $b\lesssim \chi_R$ 且 $V\gtrsim |\operatorname{supp}w|\chi_R$ 对 $f=w$ 成立，固定且足够大的 $\lambda$ 给出 $q>1$。这说明一旦得到局部平方泡图界，目标就可以改成双层格点模型在竖直耦合 $\lambda/b$ 下的有限压力增量上界。这里尚无该上界。两份单层 Lee–Yang 性质并没有证明重叠变量本身满足 Lee–Yang，(1) 第一行的行列式控制也在所需阈值恰好失效。
