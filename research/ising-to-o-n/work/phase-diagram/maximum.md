# Q1　一条周期返回游走的体积阶长度与能量补偿

取 $N\ge3$，零场偶周期立方体 $\Lambda_n$，体积 $V=n^3$。允许 $\beta_n\to\beta>0$。记 $d=3\beta b(\beta)$。沿用[闭环](loop.md)的 $\ell_L,t_L$，以及[有限游走](return.md)的权，但本页的期望、游走与配分函数全部先在同一有限环面上取。

令 $\mathcal M_n=\max_L\ell_L$，无环时为零。从原点出发并返回的游走 $\gamma$ 允许绕盒，允许长度 $l=0$，访问记录 $v$ 计入两个端点。定义概率
$$
 \mathcal R_{\beta_n,n}(\gamma)=N\,\beta_n^l
         \mathbb E_{\beta_n,n}\prod_x
               \frac{D_N(n_x)}{D_N(n_x+v_x)} .
$$
归一性是有限图的 $\langle Y_0^2\rangle=1/N$。与无限体积只对有限返回求和的结果不同，这里没有丢掉质量。

**定理。** 对 $H_n=\mathcal M_n$（周期图概率）或 $H_n=l$（上述返回概率），任意 $\epsilon>0$，有
$$
 \boxed{\quad
 \Pr(H_n\ge(d+\epsilon)V)\le e^{-c_\epsilon V},\qquad
 \liminf_n\Pr(H_n\ge(d-\epsilon)V)>0 .
 \quad}                                                             \tag{1}
$$
指数上界对充分大偶数 $n$ 成立。下界中概率可以非常小，关键是与 $n$ 无关。因此这两个读数的任意子列分布极限在除以体积后，上支撑端点都正好是 $d$。当 $d>0$ 时该端点无原子。特别地，只要 $t_n>0,\ t_n\to0,\ Vt_n\to\infty$，
$$
        \lim_n(t_n V)^{-1}\log\mathbb E e^{t_n H_n}=d.               \tag{2}
$$
相比[从盒外接入](transfer.md)所用的 $nt_n\to\infty$，这里可将源降到任意缓慢发散的数除以体积。

## 一　上尾与端点

给所有环独立均匀染色，记第一色副本总数减第二色副本总数为 $A$。条件于无色图，指定一条最长环染成第一色，其余色差以至少 $1/2$ 的概率非负。故
$$
 \Pr(\mathcal M_n\ge u)\le 2N\Pr(A\ge u)\qquad(u>0).
$$
$A$ 的指数矩是各向异性耦合 $\beta_n\operatorname{diag}(e^t,e^{-t},1,\ldots,1)$ 对原配分的比。单位体积对数收敛到相应压强差，且极限在 $t=0$ 的右导数为 $d$，见[压强支撑面](transfer.md#一着色给出体积阶上界)。取固定充分小的 $t>0$ 配合 Chernoff 即得体积指数上界。又由[周期染色极限](loop.md#宏观环总长度的上界及最长环的下界)，$A/V$ 收敛到 $d(e_1^2-e_2^2)$，$e$ 是均匀球面方向。故 $0<\epsilon<d$ 时
$$
 \limsup_n\Pr(\mathcal M_n\ge(d-\epsilon)V)
          \le 2N\Pr(e_1^2\ge1-\epsilon/d)
          \le C_N(\epsilon/d)^{(N-1)/2}.
$$
最后由球面坐标密度积分。这会排除端点原子。

## 二　固定区域里同时见到大环

以下取 $0<\epsilon<d$。把环长降序排列。由[大环总长下界](transfer.md#二目标温度周期图里有限条大环已足够)，存在固定 $k,\eta>0$，使充分大 $n$ 时
$$
       \Pr\left(\sum_{j\le k}\ell_j\ge (d-\epsilon/3)V\right)
              \ge\eta .
$$
可直接从上节色差极限得到，因第 $k$ 条后色差除以体积的二阶矩是 $O(1/k)$。只保留前 $k$ 条中长度至少 $\rho V$ 的环，其中 $\rho=\epsilon/(3k)$。所保留环的总长仍至少 $(d-2\epsilon/3)V$。

对以原点为角、边长 $R$ 的小盒 $B_R$，写 $\ell_L(B_R)$ 为正向起点在盒内的副本数，采用固定的格边正向。由[闭环空间分布式 (6)](loop.md)，
$$
 \lim_{R\to\infty}\limsup_{n\to\infty}
 \mathbb E\sum_L\left(\frac{\ell_L(B_R)}{|B_R|}-\frac{\ell_L}V\right)^2=0 .
$$
否则对角选择一列增长盒就违反该式。故可选**固定** $R$，使充分大 $n$ 时，存在长度至少 $\rho V$ 却没有到过 $B_R$ 的环的概率小于 $\eta/4$，因为这会贡献至少 $\rho^2$。再由局部度数矩界，取固定 $D$ 使 $B_R$ 内有任一点度数超过 $D$ 的概率小于 $\eta/4$。于是以至少 $\eta/2$ 的概率，所保留的全部大环都能在这个固定盒里找到一次访问，且全盒度数受控。

## 三　把这些环接成一条

给所保留的各环各选一个盒内配对拆开，得到两端在同一点的一条段。选点可以重合，配对彼此不同。把各段任意定序并定向，沿盒内固定最短格路将一段的末端接到下一段的首端，最后接回第一段。若两端同点就直接配对。每次沿格路经过都新增一个末标号副本，内部依次配好。因此原来的段都完整保留，新环长度至少 $(d-2\epsilon/3)V$。

改动局限在固定盒内，新增副本总数至多 $3kR$，新旧度数均有固定上界，闭环因子之比至少 $N^{1-k}$。故像图的权至少为原权的固定正倍数。原像数也有固定上界，因为只要记录盒内原有的边副本数及原配对就能恢复，涉及外面的半边标号未动。求和给出 $\mathcal M_n$ 的 (1) 下界。这一步没有指定宏观环长度的分拆律。

## 四　转为单条游走

在配对图上打开原点的一个配对，两个 $Y$ 标签有两种分配，原环颜色固定损失因子 $N$，点分母多一项 $N+2n_0$，而返回概率有归一化因子 $N$。所以对任意正整数集合 $J$，
$$
 \mathcal R_{\beta_n,n}(l\in J)
   =\mathbb E\sum_L\frac{2n_0(L)}{N+2n_0}\mathbf1_{\{\ell_L\in J\}}
   =\mathbb E\sum_L\frac{t_L}V\mathbf1_{\{\ell_L\in J\}} .            \tag{3}
$$
最后一步用平移不变性。上界直接由 $\sum_L t_L\le V$ 得到。下界可用[两种长度式 (3)](loop.md)的均方比例，也可如下直接证明。取固定 $M$，使
$$
 \Pr\left(\sum_x n_x\mathbf1_{\{n_x>M\}}>(d-\epsilon)V/2\right)
$$
小于已证最长环下界的一半。这由一致单点矩界和 Markov 不等式得到。除去这一事件，任一长于或等于 $(d-\epsilon)V$ 的环有 $t_L/V\ge(d-\epsilon)/(N+2M)$，代入 (3) 即得 (1)。

对两种读数，正指数矩均至多为总副本数 $K$ 的相应指数矩。后者的对数至多 $3V\beta_n(e^t-1)$。由 (1) 在上尾用 Cauchy–Schwarz 即得 (2)，下界只需 $Vt_n\to\infty$。

## 五　固定正长度门槛下的精确补偿

下文在温度参数 $\lambda$ 的同一个偶环面上计算，记 $E_n$ 为全部无向边。给定访问记录 $v$，把第 $x$ 点升为 $N+2v_x$ 维单位球面，边仍只用前 $N$ 个坐标作点积 $C_e$，所得零场期望为 $\langle\cdot\rangle_{\lambda,n}^{[v]}$。定义总能量的差
$$
 D_{\lambda,n}(v)=\lambda\sum_{e\in E_n}
         \left(\langle C_e\rangle_{\lambda,n}
                       -\langle C_e\rangle_{\lambda,n}^{[v]}\right).
$$
这里不预设每条边差的符号。由 $D_N(j+r)=D_N(r)D_{N+2r}(j)$，每条游走的质量为
$$
        N\,\lambda^l\prod_x D_N(v_x)^{-1}
                         \frac{Z_{\lambda,n}^{[v]}}{Z_{\lambda,n}} .
$$
因此 $l-D_{\lambda,n}(v)$ 是它的对数温度导数。取 $\delta>0$，记 $\mathbb E^{\ge\delta}_{\lambda,n}$ 为 $\mathcal R_{\lambda,n}$ 在 $l\ge\delta V$ 下的条件期望，$P_{\lambda,n}(\delta)$ 为该事件概率。对任意 $\alpha<\theta$，
$$
 \boxed{\quad
 \frac1V\log\frac{P_{\theta,n}(\delta)}{P_{\alpha,n}(\delta)}
    =\int_\alpha^\theta
         \mathbb E^{\ge\delta}_{\lambda,n}
                \frac{l-D_{\lambda,n}(v)}{V}\,\frac{d\lambda}{\lambda}.
 \quad}                                                            \tag{4}
$$
逐项求导合法，因为 $|D|\le6\lambda V$，游走长度在固定环面有任意正指数矩，紧温区间上一致。事件概率为正，可用任意多次折返。

还可直接在单条游走上控制两项抵消后的偏差。对任意凸函数 $\Phi$（只要右边可积），
$$
 \mathbb E_{\mathcal R_{\lambda,n}}\Phi(l-D_{\lambda,n}(v))
       \le \mathbb E_{\lambda,n}\Phi(K-\mathbb E_{\lambda,n}K).         \tag{5}
$$
事实上在 (3) 的联合抽样中，再给长度零以条件概率 $N/(N+2n_0)$，使无色图边缘恰为原图。给定整条有向游走，删除游走及标签，剩余副本总数的条件分布正是升维图的总数分布。删路时各边选择有序副本消去阶乘，见[抽路证明](return.md#抽掉一条带标签的路)。这也适用于长度零，此时在原点只升两维。故
$$
             l-D_{\lambda,n}(v)
                 =\mathbb E[K-\mathbb E K\mid\gamma] ,
$$
用 Jensen 即得 (5)。由[球面分类](../continuity/sphere.md)知正温度参数上的压强可微，$K/V$ 偏离其均值固定正量的概率为体积指数小。具体地，在 (5) 取正负小常数的指数函数，利用 $\log\mathbb E e^{tK}=\log Z_{\lambda e^t,n}-\log Z_{\lambda,n}$ 和凸函数导数收敛，即得
$$
 \mathcal R_{\lambda,n}(|l-D_{\lambda,n}(v)|\ge\epsilon V)
             \le 2 e^{-c_\epsilon V}.                                \tag{6}
$$
沿 $\lambda_n\to\lambda>0$ 仍成立。在 $\delta<d(\lambda)$ 时，(1) 保证条件于 $l\ge\delta V$ 也有此指数集中。结合长度指数矩界可知，在这种条件下即使取绝对值也有 $\mathbb E^{\ge\delta}_{\lambda,n}|l-D|/V\to0$。

## 六　还需控制哪一项

固定 $d(\alpha)>0$。若 $d(\theta)=0$，则对**每个** $0<\delta<d(\alpha)$，(4) 的右侧上极限严格小于零，由 (1) 两侧直接得到。若 $d(\theta)>0$，对每个 $0<\delta<\min(d(\alpha),d(\theta))$，该积分都趋于零。因而排除重入等价于对每对这样的起点和更大目标参数，找到一个 $0<\delta<d(\alpha)$ 使积分上极限为零。

(6) 说明，在 $d(\lambda)>\delta$ 时，路径自身长度和删除该路径后损失的平均副本数已经逐路在体积主阶抵消。若发生重入，过度补偿必须在 $d(\lambda)\le\delta$ 的参数上产生。严格地，在紧温区间上 $\mathbb E^{\ge\delta}_{\lambda,n} l/V$ 一致有界。用 (1) 在有序起点给出的正概率，经变温配分比或直接限制总数 $K\le C V$ 再乘 $(\lambda/\alpha)^K$，得到 $P_{\lambda,n}(\delta)\ge e^{-C' V}$。配合总数的指数矩即可截尾。于是可在 $d(\lambda)>\delta$ 的集合上用支配收敛。尚未控制在余下参数上按长游走条件重新分配权重之后，升维造成的能量损失能否在积分意义超过游走长度。
