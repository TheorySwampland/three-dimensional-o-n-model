# 活动点的末图后验缺口与逐项熵等式

**研究推导，待复核。** 采用[固定一处投影比例](slope.md)的有限图和 $N=3,4$。固定平衡表，或同阶平衡表的非负和，记物理均值为 $P(q)$，对应的指定开链组之和为 $\Pi_q$。$T_i$ 仍指**这组探针链**在 $i$ 的总时间。另从活动点 $i$ 向非负终点窗 $f$ 读一条主桥 $\gamma$，公平归一为概率 $\mathbb P_{if}^q$，所用时间另写成 $T^\gamma$。分母 $F_{if}^q$ 只需严格正。

## 当前点的直接代价

令
$$
   M_i(q)=\mathbb E_{if}^q P(q-T^\gamma),\qquad
   D_i(q)=P(q)-M_i(q),\qquad
   I_i(q)=\int T_i\,d\Pi_q .
$$
则
$$
 \boxed{\quad
   0\le \frac{I_i(q)}{q_i}\le D_i(q)\le P(q),\qquad
   q_i|\partial_{q_i}P(q)|\le C_{m,N}D_i(q).
 \quad}                                                            \tag{1}
$$
第二式由[半径导数 (8)](slope.md#积分两侧的导数)及其后比较得到，$2m$ 为平衡表的标签数。

确实，仍取 $A$ 为平面，$B$ 为其余 $e=N-2$ 个方向。用[共同染色 (2)](color.md#一份公共的底层测度)令主桥归给 $B$，探针链组归给 $A$。以 $a$ 表 $A$ 的原振幅平方，$P_A(a)$ 为平面探针，$V_B(i,f;q-a)$ 用第二块的一个实方向，振幅期望记作 $\mathbb E_\rho$。于是
$$
           M_i(q)=
           \frac{\mathbb E_\rho[P_A(a)V_B(i,f;q-a)]}{V_q(i,f)}.
$$
给定 $\alpha=a_i/q_i$，其余振幅的 FKG 使乘积的平均至多为两个条件平均相乘。第一份是[条件多项式](slope.md#其余振幅的条件序) $\psi(\alpha)$。对第二份，固定 $i$ 点全部方向时，全图 $f$ 磁窗向量的条件均值只能正比于该方向，系数与所固定的方向无关。故
$$
   \frac{\mathbb E_\rho[V_B(i,f;q-a)\mid\alpha]}{V_q(i,f)}
                           =\frac{N}{e}(1-\alpha).
$$
再按[占用时间给出的原振幅比例 (5)](slope.md#同一点的时间分布)积分，得到
$$
    M_i(q)\le \frac Ne\int(1-\alpha)\psi(\alpha)\,d\beta(\alpha)
                =\int(1-T_i/q_i)\,d\Pi_q .
$$
这就证明了第一式。只在主桥从**当前点**开始时才得到 (1) 中的本地费用。若主桥另有起始权，只能先披露该点再计算。

## 末图和连续路径

选取任意初态 $q_0>0$ 和实际起点 $w$，主桥终点窗仍为 $f$。以下期望 $\mathbb E$ 均在这条主桥按本身质量归一的概率上取。按实际时长读桥，寿命为 $\zeta$，位置为 $i_t$，令 $q_t=q_0-T^\gamma_{<t}$，$q_*$ 为末图。自然资料 $\mathcal H_t$ 只读已用的时间和步列，不预读终点及本次停留的总时长。写
$$
       P_t=P(q_t),\quad P_*=P(q_*),\quad
       M_t=\mathbb E[P_*\mid\mathcal H_t],\quad D_t=P_t-M_t .
$$
停留中已经过的时间在[密度 (4)](active.md#普通链的绝对时间)内直接平移，因此在 $t<\zeta$ 仍有 $M_t=M_{i_t}(q_t)$，$D_t=D_{i_t}(q_t)$；读完后 $D_t=0$。$M_t$ 是有界鞅，$P_t$ 为连续的有界变差过程，$dP_t=-\partial_{q_{i_t}}P(q_t)dt$。确实主桥总时长不超过 $\sum_i q_{0,i}$，在这一张有限图上物理均值对 $q$ 的偏导在整个闭盒有界。后者可由边展开和逐点配平看出，各点半径的非零幂均为偶次，分母配分在实区间有正下界。此处的偏导界不要求图列一致。

记 $\mathcal B_\Phi(x,y)=\Phi(x)-\Phi(y)-\Phi'(y)(x-y)$。对二次连续可微凸函数 $\Phi$，
$$
 \boxed{\quad
  \mathbb E\mathcal B_\Phi(P_*,P_0)
      =\mathbb E\int_0^\zeta
              \Phi''(P_t) D_t\,\partial_{q_{i_t}}P(q_t)\,dt .
 \quad}                                                            \tag{2}
$$
事实上将 $\Phi(P_t)-\Phi'(P_t)(P_t-M_t)$ 从初态积到末态。$P_t$ 连续有界变差，无二次协变项，所得鞅积分为 $\int\Phi'(P_t)dM_t$，其期望为零。余下正是 (2)。也可逐个样本把 $\Phi(P_*)$ 和 $\Phi(P_0)$ 的差按连续路径积分，将余项中乘上的 $P_*$ 用条件均值代换。取 $\Phi(x)=x^2$，
$$
        \operatorname{Var}(P_*)+D_0^2
             =2\mathbb E\int_0^\zeta D_t\,\partial_{q_{i_t}}P(q_t)\,dt.
$$
这里初始起点固定；若随机，则左端可直接写成 $\mathbb E(P_*-P_0)^2$。等式里仍是带符号的导数。

## 全部非负分拆

给有限个探针 $P_j$，每份至多 $2m$ 腿。下标 $j$ 可直接记录普通端点或标记的格点位置，无需任何单项下界。置
$$
  p_j=P_{j,0},\quad p=\sum_j p_j,\quad
  \mathscr E=\mathbb E\int_0^\zeta
       \sum_j \frac{D_{j,t}}{P_{j,t}}\,
                   \frac{I_{j,i_t}(q_t)}{q_{t,i_t}^2}\,dt .
$$
零分母的项取零。由非负配对展开，$p_j=0$ 时沿整条桥这一项均为零。由 (1)，$\mathscr E$ 的比例因子在 $[0,1]$ 内。令 $B(x,y)=x\log(x/y)-x+y$。则
$$
 \boxed{\begin{aligned}
   \mathbb E\sum_j B(P_{j,*},p_j)
        &=\mathbb E\int_0^\zeta\sum_j
                  \frac{D_{j,t}}{P_{j,t}}\,
                         \partial_{q_{i_t}}P_j(q_t)\,dt
          \le C_{m,N}\mathscr E,\\
   \mathbb E\sum_j\sup_{t\le\zeta}(p_j-P_{j,t})_+
        &\le C_{m,N}\sqrt{p\,\mathscr E},\\
   \mathbb E\sum_j|P_{j,*}-p_j|
        &\le C_{m,N}\sqrt{p\,\mathscr E}.
 \end{aligned}}                                                     \tag{3}
$$
首行在 (2) 先取 $\Phi(x)=(x+\epsilon)\log(x+\epsilon)$ 再送 $\epsilon\downarrow0$。左边用有限图有界性，右边用 $D_{j,t}\le P_{j,t}$ 及偏导有界，最后用[双向导数](slope.md#积分两侧的导数)。第二行由
$$
       (p_j-P_{j,t})_+\le
               \mathbb E[(p_j-P_{j,*})_+\mid\mathcal H_t],\qquad
           (y-x)_+^2\le2y B(x,y)
$$
和 Doob 二阶极大界逐项估计，再用 Cauchy 求和。末行把绝对差写成两倍下降与带符号变化之和，而 $\mathbb E P_{j,*}\le p_j$。这些式子仍可先条件于独立的辅助随机数和初始记录再平均。

若还知道总探针 $\sum_j P_{j,t}$ 的上冲小，则
$$
 \mathbb E\sup_{t\le\zeta}\sum_j|P_{j,t}-p_j|
      \le C_{m,N}\sqrt{p\,\mathscr E}
                  +\mathbb E\sup_{t\le\zeta}\left(\sum_j P_{j,t}-p\right)_+ .
                                                                    \tag{4}
$$
上式左端上确界要求所有分项用**同一前缀**，但可随路径选择这个前缀。若只要依概率收敛，总上冲也只需依概率小。对于普通两端按 $f=\sum f_j$ 分拆成 $V(f_j,f_k)$，全表 $p=1$，在初态同窗四点亏损趋零及 $\mathscr E=o(1)$ 下，[末态控制全部前缀 (2)](../spur/lock.md)与 (3) 末行正好给总上冲依概率趋零，故普通二点的逐位置绝对差之和在全部前缀依概率趋零。对一访行 $U_x$，用 (2) 型的[两枚位置导数](slope.md#普通两点和一枚标记)可将 $I_{j,i}$ 读成同一条普通近链的 $2T_x T_i$，保留每个标记位置。

这是带局部后验缺口的充分条件。相对于沿整条桥积分全部导数的绝对值，(3) 最多支付一次同点标记，并多保留 $D_{j,t}/P_{j,t}$。在临界列上尚未由磁窗 Wick 本身推出 $\mathscr E=o(1)$ 或一访总上冲控制。
