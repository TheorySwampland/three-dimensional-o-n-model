# 当前表和速度上的移位群及字母系数

**研究推导，待复核。** 在[任意固定阶的同表展开](series.md)中，仍取任一不动聚点、全部物理三次层、同一真实访问。给定次数 $N$。下文形式式按 $v$ 的次数截到 $N$。系数对 $Z$ 全纯，允许每次复合在固定的更强空间取值，倒推有限多次取足够小的输入参数即可。

## 形式群

定义
$$
            \Phi_u(Z,v)=
             \left(Z+\sum_{j=1}^N Z_j(u;Z,v),\
                                \sum_{j=1}^N v_j(u;Z,v)\right).
$$
复合时先固定 $Z$ 的零次值，只代入 $Z$ 的正次改动和 $v$ 的正次项，按总次截断。则
$$
 \boxed{\begin{aligned}
            \Phi_{u+s}&=[\Phi_u\circ\Phi_s]_N,\qquad \Phi_0=1,\\
            \mathfrak D f(Z,v)
               &=\left[D_Z f(Z,v)\sum_{j=1}^N F_j(Z,v)
                       -D_v f(Z,v)\mathfrak B_3(Z)v\right]_N,\\
       \partial_u [f\circ\Phi_u]_N
                &=[(\mathfrak D f)\circ\Phi_u]_N .
 \end{aligned}}                                                       \tag{1}
$$
这里 $f$ 可取表坐标、向量值全纯读数，或对速度有多项式依赖的此类读数。$\Phi_0=1$ 表示恒等映射。

确实[递推 (5)](series.md#以速度为次数)是带时间平移的自治式，初值为 $Z$ 和 $\varepsilon v$。把整个解移过 $s$ 后仍满足相同形式方程，只改初值。其正次的初值不必全为零，给定全部初值后各阶仍先解速度的常系数非齐次式，再直接从零积分表的导数，故唯一。原来全纯的初值公式作 Taylor 代入也给这份解，因每个固定阶的导数与所有时间积分、接触和尾和按[未冻结的有限阶估计 (3)](series.md#未冻结算子的有限阶估计)相容。得第一行。$u=0$ 微分的一阶时间生成元由同一递推直接给出。它在 $v$ 的次数上不降阶，因此截断与最后一行相容。没有先对独立复初值求出一条不截断的实际运动。

## 字母的横向展开

在[局部核收缩 (5)](label.md#局部核更新)及[整格读数](report.md)上，用 $\iota Z$ 表各偏移都等于 $Z$ 的常表。对每个有界柱 $f$，有相容的全纯系数，写为
$$
      P_f(Z,v)=\sum_{j=0}^N P_{f,j}(Z,v),\qquad
      P_{f,0}(Z,v)=
          \mathfrak Q_f(\iota Z,U_*(\iota Z)).
$$
第 $j$ 项对 $v$ 为 $j$ 次齐次。在实际等比轴时刻 $t$、$u\in\ell\mathbb Z$、$|u|\le c M(t)$ 上有
$$
 \boxed{\quad
    p_{t+u} f=[P_f\circ\Phi_u]_N(Z(t),v(t))+
       O\left(C_N e^{C_N(1+L)^3}\|f\|_\infty
                             e^{\zeta|u|}a(t)^{N+1}\right).
       \quad}                                                       \tag{2}
$$
$L$ 为半宽，先取 $(1+L)^3\le c_N M(t)$，对固定柱总成立。$\zeta>0$ 可预定，真实门槛及 $\nu$ 如前页在阶数以后选择。对于不动场的常表，$v=0$ 时就给[实际不动报告](../analytic/cover.md#沿真实原格选步)的柱概率。对有非磁荷的真实段，未附加实际相对精度的条件。

### 递推的有界反向解

置
$$
       \mathscr Z(u)(h)=Z+\sum_{j=1}^N Z_j(u+h;Z,v)
$$
为偏移表的形式展开。求 $\mathscr U(u)=U_0+\cdots+U_N(u)$ 满足
$$
        \mathscr U(u)=
          [\mathfrak G(\mathscr Z(u),\mathscr U(u-\ell))]_N ,
                  \qquad U_0=U_*(\iota Z).
$$
记 $A=D_U\mathfrak G(\iota Z,U_0)$。逐次比较有
$$
              U_j(u)=A U_j(u-\ell)+R_j(u),\qquad
             U_j(u)=\sum_{k\ge0}A^k R_j(u-k\ell) .                 \tag{3}
$$
$R_j$ 只用到 $\mathscr Z$ 至 $j$ 次及 $\mathscr U$ 至 $j-1$ 次。由[偏移式 (6)](series.md#在实轨道上控制余项)及其系数上盖，任意指定小正数 $\lambda$ 下，$\mathscr Z$ 的每个正次项有 $C_j e^{\lambda|u|}\|v\|^j$ 的偏移范数上盖。这里须在空间范数及偏移增长率都留有正间距。取 $\lambda$ 小于 $\log(1/\theta)/(2N\ell)$，$\theta<1$ 为收缩常数，则 (3) 给 $\|U_j(u)\|\le C_j e^{j\lambda|u|}\|v\|^j$，在这个增长率内唯一。可先在公共邻域为 $Z$ 使用这一档上盖，较小的复球上取固定阶初值导数也满足同样估计。由 (1) 和此唯一性，
$$
          \mathscr U(u+s;Z,v)=
                     [\mathscr U(u;\,\cdot\,)\circ\Phi_s]_N(Z,v).
$$
令 $P_f=[\mathfrak Q_f(\mathscr Z(0),\mathscr U(0))]_N$，则 $u$ 处两项同时移位正是 (2) 的主项。

### 在真实段接入

给出 (3) 与真实核的比较，避免在超出复小球时直接代入。将 $c M(t)$ 的固定一部分留作从 $t+u$ 向内重启的时间。重启步数 $j_0$ 取 $M(t)$ 的充分小固定倍，且使所有所需时间落在[高阶式 (6)](series.md#在实轨道上控制余项)的范围内。真实迭代在[终端公式 (1)](report.md#结论)中可换任一收缩域初值。略短的步数同样成立，所有重启尾仍为 $O(e^{-c'M(t)})$。

用 $u_i=u-i\ell$，$0\le i\le j_0$，取所需的逐次上盖形如 $C a e^{\lambda_0|u_i|}$，$a=a(t)$，$\lambda_0>0$ 可以取任意小且覆盖次数至 $N$ 的增长率。若 $a e^{\lambda_0|u|}$ 已超过固定小常数，(2) 以 $\zeta>(N+1)\lambda_0$ 直接由全纯上盖和真实概率得出。否则从 $i=0$ 连续向内保留 $a e^{\lambda_0(|u|+i\ell)}$ 小于该常数的所有步，直到 $j_0$ 或首次超界以前为止。$U_i$ 的全部正次项之和在这段中足够小，实际迭代亦在共同收缩域。应用 (3)、偏移式 (6) 及 $\mathfrak G$ 有界集上的 Taylor 公式，代入实际表误差后，每步代数解的递推误差至多
$$
                  C_N a^{N+1} e^{(N+1)\lambda_0(|u|+i\ell)} .
$$
这里用较小的增长率先算各阶，取 $\theta e^{(N+1)\lambda_0\ell}<1$。故所写余项按收缩向终端相加仍有 (2) 的上界。在最后保留的内端可用固定常数计误差。若因超界而截断，则 $\theta^i\le C_N a^{N+1}e^{(N+1)\lambda_0|u|}$ 正由前述严格不等式保证；若因 $j_0$ 截断，所得为指数余量。在 $\mathfrak Q_f$ 上再用一次有界导数和[真实终端](report.md#终端整盒)即可。参数 $\lambda_0$ 要小于 $\zeta/(N+1)$，并大于各次所用的实际指数 $\nu$，可按此顺序选择。

(2) 的 $P_f$ 所用自变量没有偏移。第一阶对照[固定柱校正](letter.md#变动输入的收缩迭代)，除局部核的校正外，$\mathfrak Q_f$ 及每一次局部更新中都有偏移表改成常表时的线性项。此处也一并保留，不能只把该页的 $\mathfrak L_f$ 取在常表上。
