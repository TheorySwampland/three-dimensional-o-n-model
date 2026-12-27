# 大角偏移下的有向插入只需对数幂

研究推导，待复核。这是[真实边界流判据](../upgrade/cell.md)所需的有效能量方向。先在零源环面求证一条独立估计，不假设有序或无序。

三维周期长方体，各边长至少四。取四分量 $P_i=z_i=r_i e^{\mathrm i\theta_i}$，$a_i=r_i^2$，$Q_i$ 为其余圆周。也可取三分量的单实轴 $Q$。两块耦合为 $\beta,\kappa$，在固定正紧区间，且 $\beta\ge\kappa$。活动块每条正坐标边的两种有向系数为
$$
       \lambda_j^+=\tfrac\beta2 e^{v_j},\qquad
                \lambda_j^-=\tfrac\beta2 e^{-v_j}
$$
即乘在 $z_x\bar z_{x+e_j}$ 及其反向项上。$v_j\ge0$，可经调换坐标和反号安排。记 $H=2+\max_j\lambda_j^+$，$L=\log(2+H)$。普通指数中另一块不偏移。记 $Z_0$ 为未加源的配分。这里的下标零不去掉 $v$。

每个方向的有向 Taylor 次数写成 $n_e$，$e$ 是有向边。令
$$
 B(t)=\int\prod_x a_x^{t_x}\,Z_Q(a)\,\nu(da),\qquad
              t_x(n)=\tfrac12\sum_{e\ni x}n_e ,
$$
其中 $\nu$ 为独立球面诱导的先验，$Z_Q(a)$ 为条件被动配分。物理角积分等价于取非负整数表
$$
       W(n)=B(t(n))\prod_e\lambda_e^{n_e}/n_e!,
             \qquad \partial n=0 ,
$$
$\partial$ 表净流出。用 $Z_d$ 表改成 $\partial n=d$ 后的同一权和，$d$ 为中性整数表。还用 $Z_d^\natural$ 表连同外来角荷的实际半径幂一起插入，因此 $B$ 的自变量增加 $|d|/2$。两者的角特征选抵消 $d$ 的方向。

## 结论

若 $S$ 是一条无重复点的正坐标有向路或简单有向圈上的任意边子集，则
$$
 \boxed{\qquad
       Z_{\partial\mathbf1_S}/Z_0\le (C L^C)^{|S|}.
        \qquad}                                                   \tag{1}
$$
每个方向可取的是偏移后**较强的一向**。只要各自的正坐标选择全图一致，不要求三个方向的偏移大小接近。

## 一处改变与熵

$B$ 随 $t$ 下降，对任意坐标加至多固定数 $A$，至少保留固定比例。给定其余半径，$Z_Q$ 在该坐标的最大与最小之比至多为常数，且 $a_i^{t_i}$ 的倾斜只增加 $a_i\ge1/2$ 的概率。特别 $Z_d\le C^{|\operatorname{supp}d|} Z_d^\natural$ 于 $|d_i|\le1$。

设 $\mathbb P=W/Z_0$ 为守恒流律。对每条边有
$$
        \mathbb E n_e\le C(\lambda_e+ L),\qquad
        \Pr(n_e<\lambda_e/2)\le C L/\lambda_e .                     \tag{2}
$$
与所有箭独立的 Poisson 律相比，$\mathbb P$ 的相对熵至多 $C V L$，$V$ 为体积。确实 $B\le e^{CV}$，而每方向都取常值 $\lfloor\lambda_e\rfloor$ 是守恒流，其独立概率至少 $e^{-C V L}$，且其 $B$ 也有同样下界，只须限制 $a_i\ge1-H^{-1}$。于是总相对熵有上述上界。各边边缘的相对熵之和不超过总量，由平移不变性每条至多 $C L$。用 Poisson 一次指数矩给第一式，用下半尾的二元相对熵给第二式。

## 先插入反向

对 $d=\partial\mathbf1_S$，有
$$
       Z_{-d}^\natural/Z_0\ge (C L^C)^{-|S|}.
                                                                    \tag{3}
$$
给定一份守恒表，逐条 $e\in S$ 处理。若 $n_e\ge\lambda_e/2$，删去一枚该边箭，权比至少 $1/2$。否则添一枚反向箭，权比 $\lambda_{\bar e}/(1+n_{\bar e})$。这些操作互不影响，因为 $S$ 不含同一底边的两向。操作后净出量是 $-d$，每点 $B$ 的参数连同补入标记只改动固定量，半径费用至多 $C^{|S|}$。给定输出，选择记录至多 $2^{|S|}$ 种，给定记录即可复原。

对旧律平均对数费用。$\mathbb E\log(1+n_{\bar e})\le C+\log L$，由 $\lambda_{\bar e}\le C$ 和 (2)。另因 $\lambda_e\lambda_{\bar e}=\beta^2/4$，
$$
       \Pr(n_e<\lambda_e/2)\log^+(1/\lambda_{\bar e})
        \le\min(1,C L/\lambda_e)[C+\log^+\lambda_e]\le C+C\log L .
$$
故由 Jensen 得 (3)。只用添箭会把最强方向的费用误增到 $L$ 量级。

## 两张对置的源表

对任意中性 $d$ 且 $|d_i|\le1$，
$$
          Z_d^\natural Z_{-d}^\natural
                       \le e^{4|\operatorname{supp}d|} Z_0^2 .      \tag{4}
$$
记 $D=\operatorname{supp}d$，空集平凡。在 $D$ 上各加 $p_i z_i+q_i\bar z_i$，$p_i=t e^{u_i}$，$q_i=t e^{-u_i}$，$0<t\le1$。其配分 $Z(p,q)$ 有非负系数。对 $\sum_{D}u_i=0$ 取使配分最小的 $u$。因任意有序两点的两荷系数严格正，极小点存在，且当 $t$ 在正紧段时这些点有界。共同反缩放不改配分，故在极小点有
$$
        p_i m_i^+=q_i m_i^-,\qquad
       m_i^+=\partial_{p_i}\log Z,\quad
       m_i^-=\partial_{q_i}\log Z.
$$
由[定向作用的两荷稳定性](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)和[异号二阶符号](../disorder/probe.md#混合二阶导数的平方根)，有 $m_i^+m_i^-\le E(a_i)\le1$。最后一个均值在积分角后的正律上读。这里用 $\kappa\le\beta$，不要求 $v$ 小。上式给出对数配分在极小点固定 $u$ 后的 $t$ 导数至多 $2|D|$。极小值在正紧段 Lipschitz，几乎处处导数也满足该上界。在 $t\downarrow0$ 时用 $u=0$ 夹逼，故 $t=1$ 的最小配分至多 $e^{2|D|} Z_0$。保留恰好一份 $d$ 和恰好一份 $-d$ 所对应的两个单项，各自不超过这个配分，两个单项乘积中全部 $u_i$ 因子相消，得 (4)。

由 (3)、(4) 与半径费用得 (1)。这一估计的反向下界读了场表平衡，未假设非对称偏移后的一般配分是概率积分。
