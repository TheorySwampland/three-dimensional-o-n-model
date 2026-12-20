# Q1　允许相对损失带对数因子的积分判据

本页将[变分原理](variational.md)式 (11) 改成相对量。只需对趋零的一列奖励、在逆温上作积分控制。负响应可以集中在小磁化区，可以随参数无界。

## 一　全用有限环面的读数

记 $s=\log\beta$，在任意固定紧区间 $J$ 上工作，$V=n^3$，$n$ 偶。取[单条返回游走](maximum.md)的概率 $\mathcal R_{e^s,n}$，再乘 $e^{tl}$ 归一化，$l$ 是游走长度，$0<t\le1$。此概率的期望记为 $\mathbb E_{s,t,n}$。写
$$
 B_n(s,t)=\frac{\log\mathbb E_{\mathcal R_{e^s,n}} e^{tl}}{tV},
 \qquad j_n(s,t)=\frac{\mathbb E_{s,t,n}l}{V},
 \qquad q_n(s,t)=\frac{\mathbb E_{s,t,n}(D_{e^s,n}(v)-l)}{tV}.
$$
$v$ 是访问记录，$D$ 是原图与按 $v$ 升维后平均总副本数的差。导数有精确关系
$$
                \partial_s B_n(s,t)=-q_n(s,t).                       \tag{1}
$$
这是[逐路对数导数](maximum.md#五固定正长度门槛下的精确补偿)，$t$ 在求导中保持固定。等价地，$tV q_n$ 是未倾斜和倾斜后平均总副本数之差，可直接在带标签的联合图上计算。

存在只依赖 $J$ 的 $C>1$，使 $0<B_n\le j_n<C/e$。确实，用凸性、$l\le K$ 和 $K$ 的指数矩，
$$
 j_n(s,t)\le\frac{1}{tV}\log\mathbb E_{\mathcal R_{e^s,n}} e^{2tl}
           \le 3e^s(e^{2t}-1)/t .
$$
取 $f(x)=x\log(C/x)$，在所用范围内正且递增。可以更一般地取任意连续正的非降函数 $f$，要求 $\int_{0+}dx/f(x)=\infty$。

**定理。** 若 $d_a>0=d_b$，$a<b$，其中 $d_s$ 指[有序密度](infinite.md)在逆温度 $e^s$ 的数值，则对**任意** $t_n>0$、$t_n\to0$ 且 $Vt_n\to\infty$，
$$
 \boxed{\qquad
     \int_a^b\frac{[q_n(s,t_n)]_+}{f(j_n(s,t_n))}\,ds
                       \longrightarrow+\infty .
 \qquad}                                                            \tag{2}
$$
这里 $[x]_+=\max(x,0)$。只要 $b$ 是一个有界有序分支的右端，$a$ 就可取在其左侧任意靠近 $b$ 的同一分支内。特别地，只需在每个候选右端的一段左邻域上，找到**一列**这样的 $t_n$ 和体积子列，使 (2) 左侧有界。

证明先注意，在 $J$ 上一致有
$$
              B_n(s,t_n)\to d_s,\qquad j_n(s,t_n)\to d_s .           \tag{3}
$$
前者由[最大密度式 (2)](maximum.md)成立，该定理允许温度同时变化，紧性及 $d_s$ 的连续性给出一致性。后者夹在 $B_n(s,t_n)$ 与 $2B_n(s,2t_n)-B_n(s,t_n)$ 之间。

先取 $a,b$ 之间第一个零点 $c$，在 $a\le s<c$ 有 $d_s>0$。任取 $a<u<c$，则在 $[a,u]$ 上 $f(B_n)/f(j_n)\to1$ 一致。故由 (1)，
$$
 \begin{aligned}
 \liminf_n\int_a^b\frac{[q_n]_+}{f(j_n)}\,ds
 &\ge\liminf_n\left[\inf_{[a,u]}\frac{f(B_n)}{f(j_n)}\right]
                  \int_a^u\frac{[q_n]_+}{f(B_n)}\,ds\\
 &\ge\lim_n\int_{B_n(u,t_n)}^{B_n(a,t_n)}\frac{dx}{f(x)}
   =\int_{d_u}^{d_a}\frac{dx}{f(x)} .
 \end{aligned}
$$
令 $u\uparrow c$ 即得 (2)。对给出的对数选择，最后一项是
$\log\log(C/d_u)-\log\log(C/d_a)$。先在严格有序子区间取极限避免了在零点比较两个可能同时趋零的量。

## 二　无限图上的相对损失

对 $t>0$，用[变分公式 (8)](variational.md)的 $\Psi(s,t)$。记 $\mathcal A(s,t)$ 为所有最大化律。几乎处处的 $s$ 上，所有最大化律的 $k(\mu)$ 相同，均为 $\partial_s\Psi(s,t)$。因为每个最大化律给出一条支撑直线，且凸函数只有至多可数个不可微点。令
$$
              j^+(s,t)=\partial_{t,+}\Psi(s,t).
$$
这是可测函数，因可用差商极限表示。它等于所有最大化律中最大的 $i(\mu)$。确实，固定 $s$ 后 (8) 是以门槛 $\delta$ 作斜率的仿射函数的上确界。由 $I$ 的超线性，局部只需在有界闭区间上取最大值。向右微移后选出的最优门槛的聚点在原处仍最优，便得右导数为最大最优门槛。正 $t$ 时每个最优门槛对应的限制最大化律都有 $i=\delta$，否则把门槛提高至 $i$ 会严格增加 (8) 的目标。反过来也成立。

有 $0\le d_s\le j^+(s,t)$，并且 $j^+(s,t)\to d_s$ 在 $J$ 上一致。为看出一致性，$[\Psi(s,t)-p(s)]/t$ 随 $t\downarrow0$ 单调下降至连续的 $d_s$，且自身关于 $s$ 连续，故由 Dini 定理在紧区间上一致收敛。再用与 (3) 相同的割线夹逼。若有必要放大对数选择中的 $C$，使 $j^+$ 也落在 $f$ 的递增区间内。

因此在 $d_a>0=d_c$ 且 $[a,c)$ 有序时，同样有
$$
 \boxed{\quad
 \lim_{t\downarrow0}
 \int_a^c
 \frac{[p'(s)-\partial_s\Psi(s,t)]_+}{t f(j^+(s,t))}\,ds=+\infty .
 \quad}                                                            \tag{4}
$$
积分可不计端点。证明在 $[a,u]$ 上使用两个凸函数之差的绝对连续性，重复第一节。尤其对每个固定 $M>0$，所有充分小的 $t>0$ 都有正测度的 $s$ 满足，对每个 $\mu\in\mathcal A(s,t)$，
$$
         p'(s)-k(\mu)> M t\, i(\mu)\log(C/i(\mu)).
$$
这里只需 (4) 与 $i(\mu)\le j^+$。允许不同 $t$ 的坏集合不同，并未证明某个固定 $s$ 的响应发散。

## 三　可接受的比较强度

例如在 (2) 中，可以允许
$$
 \mathbb E_{s,t_n,n}(D-l)
 \ \le\ t_n g_n(s)\,\mathbb E_{s,t_n,n}l\,
                \log\!\frac{CV}{\mathbb E_{s,t_n,n}l},
 \qquad g_n\ge0,\qquad \sup_n\int_a^c g_n(s)\,ds<\infty .             \tag{5}
$$
只要在假想右端的某个有序左邻域证明这一上界，就足以排除该端点。比较右端可以在小密度时多损失一个对数，甚至允许用正的迭代对数继续放宽，只须倒数积分仍发散。这里没有证明 (5)。[无条件能量集中](maximum.md#五固定正长度门槛下的精确补偿)虽然控制体积阶的绝对偏差，尚未把正源后的平均过度补偿压到 $t_n$ 乘平均长度的相对尺度。
