# 从一次较大但固定的角对回到最近邻键

条件推导，待复核。在三维最近邻零场自由 XY 的 $\beta_\chi$，假设
$$
 \tag{F}
       \text{按方差归一的每份磁聚点都在伸缩下不变。}
$$
允许磁维数和其余极限数据随聚点变化。[非零全格距极限 W](../../../ising-to-o-n/work/xy-cft/normalization.md)足够。已知[长区间的密度一结论](../../../ising-to-o-n/work/xy-cft/comparison/fixed.md)比 (F) 弱。

取任意固定最近邻键 $e$，$U_e=E_e-\langle E_e\rangle$，$E_{ij}=\cos(\theta_i-\theta_j)$。用以键的一端为心的球取[球外预测](history.md) $D_e(R)=\|P_R U_e\|_2$。则对任一收敛到 $P$ 的磁场列，有
$$
 \boxed{\begin{aligned}
     \frac{D_e(aR)}{D_e(R)}&\longrightarrow a^{-d(P)},\\
    \frac{\operatorname{Cov}(E_e,E_{xy})}{D_e(R)g_R}
        &\longrightarrow
               c_\varepsilon(P)
           \frac{|u-v|^{d(P)-2\Delta(P)}}{|u|^{d(P)}|v|^{d(P)}} .
 \end{aligned}}                                                     \tag{1}
$$
$a>0$，$x/R\to u,\ y/R\to v$，$0,u,v$ 互离。特别地存在 $\eta>0$，对所有 $R\ge r\ge1$，
$$
      (R/r)^{-3+\eta}\lesssim D_e(R)/D_e(r)
                                    \lesssim (R/r)^{-1-\eta}.
                                                                    \tag{2}
$$
若有 W，则 $D_e(R)=R^{-d+o(1)}$，没有指定慢变因子有极限。以下证明最近邻键确有非零振幅；只从谱上找到 $d<3$ 尚不足以给出 (1)。

## 从固定角表到指定真键

在最近邻零场自由图的充分大立方盒内，背景各边强度处在正紧区间。令 $p$ 为支于固定小盒、总和为零的整数表，$e$ 是该盒任一指定键，$q$ 为 $\ell^1$ 范数有界的外测整数表。写 $C_q=\cos(q\theta)$。则对每个 $0<\delta<1$，
$$
  0\le\operatorname{Cov}(C_p,C_q)
        \le C_\delta\operatorname{Cov}(E_e,C_q)^{1-\delta}.
                                                                    \tag{3}
$$
常数可依赖小盒及外测的荷数上界。大盒极限也成立。这是[奇方格改路](../solid/routing.md)的全正、中性版本。给出所需的改动以免把奇方格当成全正图的条件。

在该文 (2) 改用普通关联矩阵，要求 $\sum h_v=0$。沿最短路向固定点集中各荷，余荷自动为零。删去任一点后仍连通且直径为半径的常数倍，过指定两条边并绕开该点的闭路仍给每项禁式值一。故同一整数选择法给出长度 $O(l(\# B_l+\sum b_v))$。该文 $S_d C_d^m$ 取 $S_p$ 即可，乘出每张角表的总和都为零。于是[只保留边界可见项 (3)–(4)](../solid/routing.md#只保留边界可见的-fourier-项)成立。在[选择半径及求和](../solid/routing.md#选择半径及求和)里令新增次数恒为零。给任意 $\gamma>0$，和式在固定大局部盒内总次数不超过 $M$ 的部分至多付 $\exp(\gamma M\log M+C_\gamma M)$，尾部绝对上界为 $\exp(-M\log M+C_\gamma M)$。选 $\gamma<\delta$，以 $M\log M$ 匹配右侧协方差的负对数，得到 (3)。

## 建立一份可以一直用的记录

据[首层的统一余量](../../../ising-to-o-n/work/xy-cft/oddgain/band.md)，选择
$$
           \sup_P d(P)<\rho_0<\rho_1<3 .
$$
在单位球内取互离的非零、非负光滑小窗 $f,g$，均避开球心。令 $s$ 跑二幂，取
$$
    U_s=(s^6 g_s)^{-1}\sum_{x,y}f(x/s)g(y/s)
                        (E_{xy}-\langle E_{xy}\rangle).
$$
这是[历史界](history.md)允许的读数，$D_s$ 表其范数。下证存在 $c>0$ 和固定整数 $J$，当 $s$ 充分大时，对**全部** $j\ge J$，
$$
               D_s(2^j s)\ge c\,2^{-\rho_0 j}.                      \tag{4}
$$

先取任一固定 $j\ge1$，沿 $s$ 的一份收敛列，按[球外真投影](../../../ising-to-o-n/work/xy-cft/aperture/germ.md)，$D_s(2^j s)$ 趋于固定场中相应预测范数。由于[两磁点与首层配对](../../../ising-to-o-n/work/xy-cft/oddgain/simple.md#两磁点必有严格正耦合)，此数至少为
$$
        2^{-j d(P)}c_\varepsilon(P)
        \int f(u)g(v)|u-v|^{d(P)-2\Delta(P)}\,du\,dv.
$$
系数在不动场族上有统一正下界，故可取 $J=1$ 及固定 $c$，使每个固定 $j$ 都最终严格满足 (4)，并且上式的下界至少为 (4) 右端的两倍。

若有反例，取 $s\to\infty$ 及每个 $s$ 首次不满足 (4) 的 $j$，则 $j\to\infty$。为了取得完整历史，改在 $1\le i<j$ 中取 $2^{i\rho_0}D_s(2^i s)$ 最大的最后一项 $i$。该最大值趋无穷，因为前述固定 $i$ 下界乘 $2^{i\rho_0}$ 随 $i$ 一致趋无穷。原窗二阶矩统一有界，故 $i\to\infty$。以 $R=2^i s$ 应用[记录式 (1)](unit.md)，其历史常数可取固定值。取磁收敛子列，由 (F) 得
$$
         2^{\rho_0}D_s(2R)/D_s(R)\longrightarrow
                                  2^{\rho_0-d(P)}>1 .
$$
若 $i+1<j$ 与最大性矛盾，若 $i+1=j$ 与失败矛盾。故 (4) 成立。相同论证还说明，在 $s\to\infty$ 且 $R/s\to\infty$ 时，所有二进 $R$ 都满足[历史条件 (1)](history.md)，因为最后一个最大项不可能早于当前项。
## 固定一次窗宽

现在固定一份满足 (4) 的 $s$，以后不再改变它。取 $\rho_0<\rho'<\rho_1$。由 (4)，$R^{\rho'}D_s(R)$ 在二进半径上无界，因此有任意晚的新最大值。在每个充分晚的新最大值处，[记录结论](unit.md)和 (F) 都使下一项严格更大，否则可取反例的收敛子列。故从某处起每一步都如此，(1) 中两行均已适用于这个 $U_s$。特别对任两枚互离外窗，支在 $\{2<|u|<4\}$，以同样方法作 $U_R'$，有
$$
        \operatorname{Cov}(U_s,U_R')\gtrsim D_s(R)
                                   \gtrsim_s R^{-\rho_0}.
$$
第一项可直接用[球面首向量](unit.md#整份有限带)与外窗相配。

逐项应用 (3) 及凹性，内窗总系数是一个固定常数，外窗总系数 $O(1/g_R)$。于是
$$
 \begin{aligned}
  \operatorname{Cov}(U_s,U_R')
       &\le C_{\delta,s}g_R^{-\delta}
                     \operatorname{Cov}(E_e,U_R')^{1-\delta}\\
       &\le C'_{\delta,s}g_R^{-\delta}D_e(R)^{1-\delta}.
 \end{aligned}
$$
最后用了 $U_R'$ 的统一二阶矩。由[全尺度普通幂](../../../ising-to-o-n/work/xy-cft/aperture/kernel.md)有 $g_R\gtrsim R^{-3/2}$。选固定 $\delta>0$ 充分小，使 $(\rho_0+3\delta/2)/(1-\delta)<\rho_1$。故 $R^{\rho_1}D_e(R)$ 在二进半径上也无界。

从最近邻键的一次充分晚的新最大值起，再用同一下一项论证。此后历史一致受控，于是 (1) 对任意半径列成立，(2) 由逐次倍增、单调性和[统一谱隙](../../../ising-to-o-n/work/xy-cft/oddgain/band.md)得到。这里仅将 (3) 用在一份固定窗上，常数随窗宽的增长完全不参与迭代。
## 两枚真键和整个局部单态

沿 (1) 的同一列，任意方向的真键 $e'$ 与 $e$ 的起点差除以 $R$ 趋于 $z\ne0$，则
$$
           \frac{\operatorname{Cov}(E_e,E_{e'})}{D_e(R)^2}
                                  \longrightarrow |z|^{-2d(P)}.      \tag{5}
$$
确实在两端分别投到半径 $aR$ 的球外，$a$ 足够小。分隔和近邻性使两个预测的配对等于原配对。平移及立方对称下范数完全相同。两端的强二阶极限各是球面上的 $a^{-d}\varepsilon$，可在同一磁耦合上取得。对移动球可先在当地坐标用固定磁柱逼近，再用窗的平移连续性及二点上界同时移回。极限配对正是单位首标量二点。

另有对任意固定直径、模不超过一的内部 $O(2)$ 不变局部读数 $F$ 的上界。以 $d_-=\min_P d(P)$，则对每个 $0<\delta<d_-$，
$$
       \sup_F\|P_R (F-E F)\|_2\le C_\delta R^{-d_-+\delta}.           \tag{6}
$$
读数均放在原点同一固定盒。否则在失败的每一张表上取 $r^{d_--\delta}\|P_r(F-EF)\|_2$ 的此前最大值，得到半径趋无穷的记录。由[整球范数 (2)](history.md)及[有限带识别](unit.md#整份有限带)，在不动聚点产生一个非零的能量低于 $d_-$ 的内部单态。它与真空正交，矛盾。此处不要求 $F$ 有任何符号条件。
