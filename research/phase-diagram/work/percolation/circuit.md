# 三、四分量有限图的条件圆周能量

研究推导，待复核。补[双端余长法](plane.md)的低分量缺口。任意有限简单图，最大度 $D$，边强 $J_e\in[b_0,b_1]\subset(0,\infty)$。固定 $N\ge3$，写单位自旋 $s_i=(X_i,Y_i)$，$X_i$ 为二维投影，$q_i=|X_i|^2$，$\ell_i=1-q_i$。允许外场一致有界，在 $Y$ 上方向任意，在 $X$ 上同向非负。原球面律记为 $\pi$。置
$$
 B_{ij}=J_{ij}X_i\cdot X_j,\qquad
 K_{ef}=\pi[\operatorname{Cov}(B_e,B_f\mid q)] .
$$
则有只依赖以上范围的常数 $C$ 使
$$
 \boxed{\qquad K_{ef}\ge0,\qquad 0\preceq K\preceq C I .\qquad}       \tag{1}
$$
因普通边强有下界，是否将它计入 $B_e$ 无关紧要。这里不使用平移对称、远距衰减或无磁化。在三维零场无磁化的格点参考态，[单轴星能量](../doubling/prism.md)另给任意维投影的估计。先令活动平面无场，末节处理平面内的场。

## 正的重数表

固定一个任意边定向，写 $\theta_g$ 为一条有向边的两端角差，$\theta$ 的积分用各点独立均匀角。$Z_X(q),Z_Y(\ell)$ 是给定半径的两块配分，$\nu$ 是先验下 $q_i$ 独立 $\operatorname{Beta}(1,(N-2)/2)$ 的律，$Z=\int Z_X Z_Y\,d\nu$。给非负整数边表 $t$ 设
$$
 b_i(t)=1+\sum_{g\ni i}t_g,\qquad
 d\mu_t(q)=\frac{Z_Y(\ell)}{2Z Z_X(q)}
      \prod_{g=ij}\frac{(2J_g\sqrt{q_i q_j})^{t_g}}{t_g!}\,d\nu(q),
 \qquad W(t)=\int d\mu_t .
$$
对不同边 $e,f$，令
$$
 I_e(t;f)=\int \sin\theta_e\sin\theta_f
           \prod_g(\cos\theta_g)^{t_g-\mathbf1_{g=e}-\mathbf1_{g=f}}\,d\theta ,
 \qquad
 R_{ef}(t)=W(t)t_e t_f I_e(t;f)^2 ,
$$
负幂时按零。则
$$
                   K_{ef}=\sum_t R_{ef}(t).                          \tag{2}
$$
若条件协方差还乘 $q$ 的非负函数，右边的 $W$ 换成该函数对 $\mu_t$ 的积分。确实，将两份独立角写成和角及差角两套新角之和与差。按每边展开两份指数之和中的 $2J_g\sqrt{q_iq_j}\cos\theta_g\cos\phi_g$，两枚差各给两根正弦；把这两枚插入也计入 $t$ 即得 (2)。这也给 $K$ 逐项非负。

改变有界数目顶点上的半径时 $Z_Y/Z_X$ 的比上下有界。故对 $\mu_t/W(t)$，给定其余半径，任一固定大小窗内的联合律同各点独立
$\operatorname{Beta}(1+(b_i-1)/2,(N-2)/2)$
一致可比。后文有两次用途。取
$$
 \rho=1/(4+1/20),\qquad
 P_A(t)=\prod_{x\in A}b_x(t)^\rho .
$$
对有界大小的 $A\ni i$，由 Beta 积分，
$$
 \int\ell_i\prod_{x\in A}\ell_x^{-\rho}\,d\mu_t
           \ \ge\ c\,\frac{P_A(t)}{b_i(t)} W(t).                   \tag{3}
$$
又若 $t'\ge0$ 只在至多五条边各改一个单位，则
$$
                   \frac{W(t)}{W(t')}
                         \le C\prod_g\frac{t'_g!}{t_g!}.             \tag{4}
$$
这里先求积分再比较。每点半径的幂有界次变化且新旧幂都非负，两个 Beta 积分之比有界。这样即使两条增重边相邻也不需逐张半径表除以该点的 $q$。

## 球面得分能付的权

记 $A_i$ 为点 $i$ 的半径十图球，$a$ 为非负边表，$c_i$ 为与 $i$ 图距至多十的各边 $a_e$ 之和。置
$$
 v_i=c_i\prod_{x\in A_i}\ell_x^{-\rho},\quad
 V_i=(\ell_i X_i,-q_i Y_i),\quad
 T_i=v_i\big[2-Nq_i+V_i\cdot(H_i+\sum_{j\sim i}J_{ij}s_j)\big]
                  +V_i\cdot\nabla_i v_i ,
$$
其中 $H_i$ 为外场。与[双端余长法](plane.md)相同，$T_i$ 给定点外自旋均值为零，且 $|T_i|\le C v_i$。可先将各 $\ell$ 加正数，再用 $2\rho<(N-2)/2$ 及有限作用作平方平均收敛；导数项的极限是 $2\rho q_i v_i$。距离大于十的项正交，故
$$
                    \pi\Big(\sum_i T_i\Big)^2\le C\|a\|_2^2 .
$$
给定 $q$，与 $\sum a_f B_f$ 的协方差只读平面项，其每条边 $ij$ 的系数为 $\ell_i v_i+\ell_j v_j$。用 (2)、(3) 及 Cauchy 可得
$$
 \sum_i\sum_{g\ni i}\sum_{f\ne g}\sum_t
       c_i a_f\,\frac{P_{A_i}(t)}{b_i(t)} R_{gf}(t)
                \ \le\ C\|a\|_2 \sqrt{a^\mathsf T K a}.             \tag{5}
$$
以下只须把任意普通边的系数移到这张表，允许留下算子范数的小倍数。

## 须处理的顶点不到六个

固定 $e=ij$，记 $A$ 为距 $e$ 至多四的顶点集，另取距 $e$ 大于十的边 $f$。在 $t_e t_f>0$ 时令 $P=P_A(t)$。若 $P$ 不超过一给定常数，或有端点 $b_i\le P$，则 (5) 已足。于是只讨论 $P$ 充分大及 $b_i,b_j>P$。

从 $i,j$ 开始，每次沿一条从已入集合到外点 $k$ 的边 $g$，只要
$$
                         t_g b_k>P t_e                              \tag{6}
$$
就添入 $k$。得到集合 $S$。每个新点都有 $b_k>\sqrt{P t_e}$。下面的计数只需做到第五个点，并在必要时检验第六个点。为避免看出 $A$ 以外，注意若第五点距离已达三，检验第六点所需距离仍至多四。

* 若 $t_e\ge\sqrt P$，三个新点给出乘积大于 $P^{2+9/4}$，超过 $\prod_{x\in A}b_x=P^{4+1/20}$。
* 若 $t_e<\sqrt P$，两端各有一条异于 $e$ 的边重至少 $cP$，其外端也满足 (6)。可优先加入它们。两个外端相异时已有四个因子至少 $cP$，再有第五个就超过预算。若外端相同，已有三个因子至少 $cP$，不可能再有三个新点。

因此 $|S|\le5$，边界的每条 $g$ 及其外端 $k$ 满足
$$
                         t_g/t_e\le P/b_k .                         \tag{7}
$$
恰为五点时，三个大因子及另两个大于 $\sqrt P$ 的因子说明
$$
                 \max_{x\in S} b_x\le C P^{1+1/20}.
$$
后添的两个点各有 $b_k\le C P^{1/2+1/20}$，由 (6) 它们沿重至少 $c P^{1/2-1/20}$ 的边添入。因此存在一棵生成树，四条树边重至少 $c P^{1/2-1/20}$，其中两条至少 $cP$。

## 一个环的降阶

固定 $S$ 和 $f$，允许把 $t$ 在 $S$ 内作若干修改，当前表记作 $s$。在内部及边界边上写
$$
                 d_g(s)=\sqrt{W(s)s_f}\,s_g I_g(s;f).
$$
按方向改变符号。对任一 $x\in S$，角积分中对 $\theta_x$ 作分部，即知 $d$ 在 $x$ 无散。只看内部 $s_g>0$ 的支撑，取按边重从大到小的 Kruskal 生成森林，对每一条非树边取其基本环 $\gamma$。记 $m_\gamma=\min_{g\in\gamma}s_g$，即非树边的重。对内部任何 $p$ 有
$$
 |d_p(s)|\le C\left(\sum_{g\in\partial S}|d_g(s)|+
    \sum_\gamma m_\gamma\sqrt{W(s)s_f}\,
                  \left|\sum_{g\in\gamma} I_g(s;f)\right|\right),    \tag{8}
$$
内和按环同向。确实，在每条非树边上减去相应的带号环项，使 $d_g/s_g$ 在所有基本环上和为零。所剩是以 $s_g$ 作电导的势流，内点散度之绝对值和由右边控制。每条势流的绝对值不超过该散度之绝对值和，用分隔此边两端的等势截面即知。

环长 $k=3,4,5$。沿环同向记角差为 $u_g$，$\sum u_g=0$。直接将角函数写成指数得
$$
 \sum_{g\in\gamma}\sin u_g\prod_{p\in\gamma\setminus g}\cos u_p
     =-2^{1-k}\!\!\sum_{\substack{L\subset\gamma\\1\le |L|<k/2}}
                 (k-2|L|)\sin\Big(2\sum_{h\in L}u_h\Big).
$$
在 (8) 中先从各环边取出一枚。右边的单点用 $\sin(2u)=2\sin u\cos u$，两点用加法公式及 $\cos(2u)=2\cos^2 u-1$。故每一环项最多由固定个
$$
      C\,m_\gamma\sqrt{W(s)s_f}\,|I_h(s';f)|,\qquad
      s'=s-\mathbf1_\gamma+2\mathbf1_L,\quad h\in L
$$
控制，其中 $|L|=1$，或仅在五环上也允许 $|L|=2$。每次总重至少降低一。由 (4) 化为 $|d_h(s')|$ 时的系数至多
$$
 C\,\frac{m_\gamma}{\sqrt{\prod_{g\in\gamma}s_g}}\,
            \prod_{l\in L\setminus h}(1+s_l).                     \tag{9}
$$
关键是保留了 $d_h$ 中的整枚 $s'_h$。只用固定表的无散性无法在含环子图上做同样的事。

## 递推只需固定步

以下常数均与图大小无关。对任给正整数 $n$，允许把上面对 $P$ 的门槛取得依赖 $n$。在 (8) 的每个环项上重复降阶，共做 $n$ 层，边界项一产生便保留。经过至多 $n$ 步，每枚边重至多改 $n$，总共只有 $S$ 内至多十条边动过。以下说明终端项由 $|d_h(s)|/\sqrt{s_h}$ 表示后，其系数可随 $n$ 一致指数变小。起始量是 $|d_e(t)|/\sqrt{t_e}$，其中分母至少一。

若 $|S|\le4$，令 $M=\max_{g\in\gamma}s_g$，由 (9) 每步的系数至多 $C_0/\sqrt M$。用辅助量
$$
          F(s)=B^{\sum_{g\subset S}\min(s_g,H)}
$$
暂将每个 $|d_p(s)|$ 换成 $|d_p(s)|/F(s)$。若 $M<H$，每个子项系数再乘至多 $1/B$；若 $M\ge H$，再乘至多 $B$。每步子项个数有固定上界。先取 $B$ 再取 $H$ 足够大，使每步这些新系数之和至多 $1/4$。末步若另乘 $\sqrt{s'_h}$，因 $s'_h\le M+1$，系数和仍有一致上界。$1\le F\le B^{10H}$，故还原后所有终端项的系数和至多 $C\,4^{-n}$。

若 $|S|=5$，提高 $P$ 门槛后，前 $n$ 步内所取的每棵最大生成树仍有四条重至少 $c P^{1/2-1/20}$ 的边，其中两条至少 $c P$，按 Kruskal 的次序即得。各环至少有两条树边，故 (9) 的单点情形至多 $C P^{-1/5}$。两点情形只在五环，按递增次序写五重为 $a\le b\le c'\le d\le l$。则 $b\ge cP^{1/2-1/20}$，$d\ge cP$，$l\le C P^{1+1/20}$，(9) 至多
$$
           C\sqrt{\frac{a l}{b c'd}}\le C P^{-1/5}.
$$
故终端总系数至多 $(C P^{-1/5})^n P^{(1+1/20)/2}$，对 $n\ge6$ 提高门槛也不超过 $C\,4^{-n}$。

至于各层保留的边界项，$s_g=t_g$。把 $|d_g(s)|/\sqrt{s_g}$ 作为新量后，起始的 $1/\sqrt{t_e}$ 给出 (7) 的平方根。并且 $P_A(t)\le C_n P_A(s)$，外端 $k$ 的 $b_k$ 未变。用 $A\subset A_k$ 即可。综合以上，两类项分别平方后得到
$$
 R_{ef}(t)\ \le\
 C_n\sum_{s,g,k}\frac{P_{A_k}(s)}{b_k(s)} R_{gf}(s)
       +C\,16^{-n}\sum_{s,h}R_{hf}(s).                              \tag{10}
$$
第一和为边界边及外端，第二和为内边。两和均可只取不同的表及标号，因为终端先以系数和乘最大项。起初 $P$ 有界或某个端点 $b_i\le P$ 的情形也纳入第一和，取 $s=t,g=e,k=i$ 即可。

## 取算子范数

取 $K$ 的非负单位顶本征向量 $a$，记本征值为 $\lambda$。距离不超过十的两枚边对 $a^\mathsf T K a$ 的总贡献至多常数。余下按 (2) 用 (10)，乘 $a_e a_f$ 并求和。每个输出表 $s$ 对固定 $e$ 的输入表至多 $(2n+1)^{C_D}$ 张，因改动只在定半径图球。第一和用 (5) 即至多 $C_n\sqrt\lambda$。第二和把 $a_e$ 在距 $h$ 至多十的边上相加后与 $K a$ 配对，此局部求和的算子范数有界。因此
$$
            \lambda\le C+C_n\sqrt\lambda+
                         C(2n+1)^{C_D}16^{-n}\lambda .
$$
取一个充分大的固定 $n$ 吸收末项即得 (1)。

## 同向场

写平面内的场项为 $B_{g_i}=u_i\cos\theta_i$，其中 $u_i=h_i\sqrt{q_i}$，$h_i\ge0$ 有界。取共同鬼点为角零，正场处添场边 $g_i$，零场处不添。计算重数、$b_i$ 及 (2) 时计入场边，所有图球和集合 $S$ 只看普通点边。场边一律视作边界，(6) 只用于普通边。每次改表只改普通边，(3)、(4) 仍成立，(5) 只保留普通边项。

须另处理两项。一是 (8) 新添的场边出口，二是起初 $b_i>P$ 主要由场边给出时，不一定有通向第三点的高重普通边。

给定 $q$，令 $\langle\cdot\rangle$ 为角平均。对任意 $m,n\ge1$，
$$
 0\le\operatorname{Cov}(\cos(m\theta_i),\cos(n\theta_j))
     \le\langle\sin(m\theta_i)\sin(n\theta_j)\rangle
     \le mn\,\langle\sin\theta_i\sin\theta_j\rangle .              \tag{11}
$$
首项为和差角展开。中项等价于同号荷矩不超过分别的矩之积，按[同号源的二阶符号](../anisotropy/harmonic.md#改变场强的两个界)，在已对同号源作任意次导数后仍有相同的非正二阶对数导数。逐个添加 $m$ 枚再与没有它们时添加 $n$ 枚的各步比较即得，零场由连续性。末项给定全部 $\cos\theta_i$，各 $\sin\theta_i$ 的号组成铁磁符号图，用 $|\sin(m\theta_i)|\le m|\sin\theta_i|$。共同转角分部给
$$
          \sum_j u_j\langle\sin\theta_i\sin\theta_j\rangle
                              =\langle\cos\theta_i\rangle .
$$
故对 $D_i=B_{g_i}+B_{g_i}^2$，由 (11) 及行和，条件协方差矩阵的算子范数一致有界。对普通边 $f$，在 (2) 的角积分中微分 $h_i$，得到
$$
       \sum_t t_{g_i}R_{g_i f}(t)=
                       \pi[\operatorname{Cov}(D_i,B_f\mid q)] .      \tag{12}
$$
确实，在未除去 $Z_X^2$ 的分子中施加 $h_i\partial_{h_i}$，两份指数之和的导数将场边的差变成平方之差，原有的场边插入本身还贡献一次差。由此 (8) 产生的场边项在 (10) 中用 $t_{g_i}/t_e\le t_{g_i}$，按 (12) 求和后至多 $C_n\sqrt\lambda$。

再对起始边 $e=ij$，若 $t_{g_i}\ge b_i/2$，单独处理这张表。记 $w_{ij}=J_{ij}\sqrt{q_i q_j}$，取虚拟场项 $L_{ij}=u_i w_{ij}\cos\theta_j$。它们在所有有向边上的条件协方差矩阵有一致的算子范数界。为见此，设 $S_{ik}=\langle\sin\theta_i\sin\theta_k\rangle$，有
$$
                       w_{ij} S_{jk}\le C S_{ik}.                   \tag{13}
$$
给定各点余弦，记 $r_i=|\sin\theta_i|$，符号二点为 $G$。由 Griffiths，
$G_{ik}\ge G_{ij}G_{jk}\ge c w_{ij} r_i r_j G_{jk}$。乘 $r_i r_k$ 后取均值，额外的 $r_i^2$ 只损失常数。确实，给定其它余弦时 $r_j r_k G_{jk}$ 随 $r_i$ 不减，$r_i^2$ 的条件均值由局部有界作用有正下界。这就给 (13)，也允许 $k=i$。由 (11) 及两次 (13)，$\operatorname{Cov}(L_{ij},L_{kl})\le C u_i u_k S_{ik}$，用共同转角的行和及有界度即得。

在 $I_e(t;f)$ 的被积式中用
$$
    \sin(\theta_i-\theta_j)\cos\theta_i
               =\sin\theta_i\cos(\theta_i-\theta_j)-\sin\theta_j .
$$
第一项改标 $g_i$，平方后的权比为 $t_e/t_{g_i}\le2$。第二项令 $s=t-\mathbf1_e-\mathbf1_{g_i}$，写
$$
      I^*_j(s;f)=\int\sin\theta_j\sin\theta_f
          \prod_p(\cos\theta_p)^{s_p-\mathbf1_{p=f}}\,d\theta .
$$
因 $t_e\,d\mu_t=4w_{ij}u_i\,d\mu_s/t_{g_i}$，第二项平方后的权至多为
$4s_f I^*_j(s;f)^2\int w_{ij}u_i\,d\mu_s$。对全部 $s$ 求和恰是 $2\pi[\operatorname{Cov}(L_{ij},B_f\mid q)]$，按 (2) 相同展开即可。两项用平方和放大，按 (11)、(13) 及 Cauchy 总共只增加 $C\sqrt\lambda$。若场边占了另一端的半数，交换两端即可。在其余表上，当 $t_e<\sqrt P$ 且两端 $b_i,b_j>P$，两端都有异于 $e$ 的普通边重至少 $cP$，原来的计数和降阶完全适用。这证完有场情形。

本页只给二阶矩。降阶中使用了真实记录律对 $W(t)$ 的比较，并未在冻结后另调温度。
