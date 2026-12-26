# 三分量真实变温中二步与四步闭环的插入费用

研究推导，待复核。沿用[真实二步环插入](../../../ising-to-o-n/work/phase-diagram/pair.md)的记号，取三维最近邻偶周期，边长至少六。这里 $N=3$ 的结论覆盖重入的整个候选温区。先保留一般 $N\ge3$ 计算。

外场为 $\sqrt\beta\,\widehat h X$，$\widehat h\ge0$ 在变温时固定。只展开与 $X$ 正交的 $N-1$ 个坐标，得到横向闭环图及各处访问数 $v_i$。写
$$
       D_i=N+2v_i,\qquad S_i=\sqrt\beta\,X_i,\qquad U_i=X_i^2 .
$$
给定图后，$X$ 坐标在相互作用之前是各自 $D_i$ 维单位球面的首坐标，条件配分的指数为 $\sum_{ij} S_iS_j+\widehat h\sum_i S_i$。用 $\langle\cdot\rangle_v$ 表示条件期望，$\mathbb E$ 表示对真实的横向图平均。任取单项式 $F=\prod_i S_i^{k_i}$，置
$$
       g(v)=\langle F\rangle_v,\qquad
       B(v)=\sum_{ij}\langle S_i S_j\rangle_v+
                      \tfrac12\widehat h\sum_i\langle S_i\rangle_v .
$$
上点表示对 $\log\beta$ 求导，$\dot g$ 保持 $v$ 不变。

## 结论

以 $K_{\ge6}$ 表示长度至少六的横向环的总步数。下文的 $\Lambda$ 包含二步及全部四步的插入率，$\mathcal L$ 是用相应步数对 $g$ 的一次插入损失计权。则
$$
    \frac{d}{d\log\beta}\mathbb E g
       =\mathbb E[\dot g-\mathcal L]+
                         \operatorname{Cov}(g,K_{\ge6}+B+\Lambda).
                                                                     \tag{1}
$$
三分量时，逐份记录有
$$
   \boxed{\qquad
        0\le \mathcal L\le
            \frac25\left[12 u^2+4\cdot\frac{789}{8}u^4\right]\dot g,
                         \qquad u=\beta/3 .
        \qquad}                                                      \tag{2}
$$
在[重入窗口 (2)](../../../ising-to-o-n/work/phase-diagram/window.md#结论)中 $u\le G(0)<0.255$，常数界见[格林函数的估计](../../../ising-to-o-n/work/phase-diagram/pair.md#四常数与真正剩余的亏损)。故方括号乘 $2/5$ 至多为 $7834703589/8000000000<0.98$。只计二步时系数至多为 $0.31212$。只要使用该文的更小上界或更小的 $\beta$，均可直接代入。这里没有排除 (1) 中余下协方差的反向贡献。

## 单点的改进

给固定 $v$ 的标量图分别设 $S_i=\sqrt{t_i}X_i$，并令
$$
       L_i=\left.\partial_{\log t_i}g\right|_{t_j=\beta},\quad
       C_i=\operatorname{Cov}_v(F,U_i),\qquad
                  \dot g=\sum_i L_i .
$$
由[单点投影的方差比较](moment.md#结论)，有
$$
      \boxed{\qquad
         L_i\ \ge\ \frac{D_i(D_i+2)}{2(D_i-1)} C_i\ \ge 0.
           \qquad}                                                  \tag{3}
$$
事实上对该处的球面先验另加垂直场 $hY_i$，$Y_i\perp X_i$。同时调整 $t_i$ 使单点 $t_i V_{D_i}(h)$ 不变，则矩不减。由球面二次与四次矩，
$$
      V_D(h)=\frac1D-\frac{h^2}{D^2(D+2)}+O(h^4).
$$
固定 $X_i$ 时，$\mathbb E[Y_i^2\mid X_i]=(1-U_i)/(D_i-1)$。所以沿路径的 $h^2$ 系数是 $L_i/[D_i(D_i+2)]-C_i/[2(D_i-1)]$，给出 (3)。这里同时考虑了测试本身显含的尺度。特别对没有相互作用的单点二次矩，常数正好相等。

## 两对点的分组

置 $R_i=1-U_i$，$Q_A=\prod_{i\in A}R_i$，$V_A=1-Q_A$，$q_i=(D_i-1)/D_i$。在给定 $v$ 的图上，
$$
   \begin{aligned}
        \operatorname{Cov}_v(F,V_{\{i,j\}})
               &\le q_j C_i+q_i C_j\qquad (i\ne j),\\
        \operatorname{Cov}_v(F,V_A V_{A'})
               &\ge\left(1-\prod_{i\in A'\setminus A}q_i\right)
                               \operatorname{Cov}_v(F,V_A).
   \end{aligned}                                                       \tag{4}
$$
第一行是[二步环的两端点项 (4)](../../../ising-to-o-n/work/phase-diagram/pair.md#三保留两个端点的正贡献)。第二行允许两组重叠。先把 $F$ 换成其给定全部振幅后的均值 $f(U)$，这是递增函数。$U$ 的联合律满足格条件，因为相对于独立的 Beta 先验，其权是铁磁符号配分，见[横向环境](../../../ising-to-o-n/work/phase-diagram/palette.md#三标量绝对值与符号)。给定 $U_A$ 后，$f$ 与 $V_{A'}$ 的条件协方差非负，条件均值都关于 $U_A$ 递增。并且其余振幅的条件律支配各自独立的先验，配分对它们单调即可。故
$$
         \mathbb E_v[V_{A'}\mid U_A]\ge
                   1-\prod_{i\in A'\setminus A}q_i=:c.
$$
$V_A(\mathbb E_v[V_{A'}\mid U_A]-c)$ 非负递增，再用一次正关联即得第二行。

于是对 $1-Q_A Q_{A'}=V_A+V_{A'}-V_A V_{A'}$，用第二行的两个方向各一半得到
$$
   \operatorname{Cov}_v(F,1-Q_A Q_{A'})
       \le\frac{1+\prod_{i\in A'\setminus A}q_i}{2}
                            \operatorname{Cov}_v(F,V_A)
          +\frac{1+\prod_{i\in A\setminus A'}q_i}{2}
                            \operatorname{Cov}_v(F,V_{A'}).
                                                                      \tag{5}
$$

## 一条有向闭路的计数

对每个长度 $l\in\{2,4\}$，枚举全部有起点、有方向的最近邻闭路 $\gamma=(z_0,\ldots,z_l=z_0)$，允许立即返回、重访和多次使用同一条边。记 $m_i=\#\{0\le j<l:z_j=i\}$，
$$
       a_\gamma(v)=(N-1)\beta^l
                 \prod_i\prod_{d=0}^{m_i-1}(D_i-1+2d)^{-1},\qquad
       \lambda_\gamma(v)=a_\gamma(v)
                                 \left\langle\prod_i R_i^{m_i}\right\rangle_v .
$$
置
$$
    \Lambda=\tfrac12\sum_\gamma\lambda_\gamma,\qquad
    \mathcal L=\tfrac12\sum_\gamma
                         \lambda_\gamma(v)[g(v)-g(v+m)].
$$
事实上标记一条短环的一步并另选方向，其余图给定后插回指定步列。每条底边上选择有序副本的方式消去阶乘的改动，新增各处的配对已由步列给定。环的颜色给 $N-1$，分母及径向因子按[横向图的积分](../../../ising-to-o-n/work/phase-diagram/palette.md#一只展开横向分量)正是上述乘积。每条物理环的标记有 $2l$ 种，副本带编号，即使步列有周期仍如此。故横向图中所有短环总步数 $K_{\le4}$ 满足
$$
     \mathbb E[K_{\le4}g(v)]
                =\tfrac12\sum_\gamma\mathbb E[\lambda_\gamma(v)g(v+m)] .
$$
对 $g=1$ 也成立，横向图未归一权的对数逆温导数为 $K_{\le4}+K_{\ge6}+B$，得到 (1)。

## 三维闭路与常数

每一项有
$$
 \lambda_\gamma(v)[g(v)-g(v+m)]
          =a_\gamma(v)\operatorname{Cov}_v
                            \left(F,1-\prod_i R_i^{m_i}\right)\ge0 .
$$
二步用一对点，四步按 $\{z_0,z_1\},\{z_2,z_3\}$ 拆成两对，使用 (5) 再用 (4)。对其中一对 $i,j$ 的 $C_i$ 贡献，先不计 (5) 的系数，将这对各自的第一份分母和 $q_j$ 合在一起。由 (3)，有
$$
       \frac{q_j C_i}{(D_i-1)(D_j-1)}
                   \le \frac{2 L_i}{D_i(D_i+2)D_j}
                   \le \frac{2 L_i}{N^2(N+2)} .
$$
对四步，剩余两个分母与 (5) 的系数一起上界为 $w/N^2$，其中 $w$ 由下表给出。若另一对中出现已用过的点，余下分母是 $D_i+1$。若为新点 $v$，则对应分母为 $D_v-1$；即使用到 $q_v$，也有 $q_v/(D_v-1)=1/D_v$，故表中各项均可直接按 $D=N$ 计算。

| 四步路类型 | 从固定点出发的条数 | $w$ |
|---|---|---|
| 只在一条边上往返 | $6$ | $N^2/(N+1)^2$ |
| 两条不同边各往返一次 | $60$ | $N^2[1+(N-1)/N]/[2(N+1)(N-1)]$ |
| 单位方格 | $24$ | $N^2[1+((N-1)/N)^2]/[2(N-1)^2]$ |

第二行有两种起点位置，各 $6\cdot5$ 种，方格是 $6\cdot4$ 种。因周期边长至少六，没有绕一周的四步路。对二步从固定点出发有六种。每条闭路各次访问都要算一次 $L_i$，故固定一种类型时对步列求和恰多出 $l$ 倍，重新选根即可。因此若 $w_0,w_1,w_2$ 依次为三行的值，任意 $N\ge3$ 有
$$
      \mathcal L\le\frac{N-1}{N+2}
          \left[12(\beta/N)^2
             +4(6w_0+60w_1+24w_2)(\beta/N)^4\right]\dot g .
$$
$N=3$ 时三行分别为 $9/16,15/16,13/8$，加权和 $789/8$。这证明 (2)。
