# 开隙会留下哪一种共形不动场

研究推导，待复核。沿用[闭温带相对幂](inherit.md)及[横向频率下界](circulation.md)。设三维最近邻零场铁磁 XY 有 $\beta_\chi<\beta_c$，自由态按同一固定窗方差归一。$P_{\beta,n}$ 是格距 $2^{-n}$ 的磁场律。$F_\beta$ 是这些场的伸缩不动聚点集。

## 磁四点定义的指数

取固定光滑非负概率窗 $f$，支在 $Q_3$ 内，在 $Q_{5/2}$ 上有正下界，写 $f_k(x)=f(x-2^k e_1)$。把两实色写成一个复场 $\Phi$。对每个 $P\in F_\beta$ 令
$$
 \begin{aligned}
   B_P(k)&=\frac{E_P[\Phi(f)^2\overline{\Phi(f_k)}^{\,2}]}
                              {(E_P|\Phi(f)|^2)^2},\\
   D_2(P)&=-\lim_{k\to\infty}\frac{\log_2 B_P(k)}{2k}.
 \end{aligned}
$$
此极限存在，与合格窗无关，且 $D_2$ 连续。它只读磁四点，无需预知真二荷场有格距极限。以 $\Delta(P)$ 表磁维数，则有
$$
        \tfrac12<\Delta(P)<\tfrac34,\qquad
                 2\Delta(P)<D_2(P)<\tfrac32.                         \tag{1}
$$

**开隙的必要条件。** 除至多可数个 $\beta\in[\beta_\chi,\beta_c]$ 外，每个温度均有一份共形不动场 $P\in F_\beta$ 满足
$$
             \boxed{\quad D_2(P)\le4\Delta(P)-1 .\quad}              \tag{2}
$$
因此在这样的场上还必有 $D_2(P)^2<4\Delta(P)-1/4$，用 $D_2^2-D_2<3/4$ 即得。

更精确地，取从 $n=0$ 到 $n=N-1$ 的场律经验概率的任一弱聚点 $\mu$。除 Hausdorff 维数为零的一组温度外，对所有这样的 $\mu$ 同时有
$$
          \mu(F_\beta)=1,\qquad
            \int (1-4\Delta+D_2)\,d\mu\le0 .                        \tag{3}
$$
在至多可数个温度以外，至少有一份这样的 $\mu$。这是从开头累计的结论，未用于起点任意后移的区间。

**跨温度的次序。** $u<v$ 在闭温带，同一列 $n_j$ 上若两个温度分别趋于 $P\in F_u,Q\in F_v$，则
$$
 \boxed{\quad \Delta(P)\ge\Delta(Q),\qquad D_2(P)\ge D_2(Q),\qquad
                          C_J(P)\le C_J(Q) .\quad}                  \tag{4}
$$
$C_J$ 是真角流在单位频率的横向系数，按格边上的相位大小归一。若末项取等，同列上 $\int_u^v q^\circ_\beta(2^{n_j})\,d\beta\to0$。同时逼近不动场的子列总可取得，任意有限组温度均可，因各自有密度一的共形窗口。并没有说任意选定的 $P,Q$ 都有这样的共同子列。

## 保留实际的两份增量

固定 $\beta$，写
$$
  h_n=\log_2(a_{2^n}/a_{2^{n+1}}),\qquad
  l_n=\log_2(b_{2^n}/b_{2^{n+1}}).
$$
两列有界。取任一 $P_{\beta,n_j}\to P\in F_\beta$，进一步取子列使两增量表以 $n_j$ 为根逐项收敛，极限记 $h_i',l_i'$，$i\in\mathbb Z$。在每个固定偏移 $i$，相应场仍趋于 $P$。这是[伸缩换元与移动窗口](../../../ising-to-o-n/work/xy-cft/comparison/fixed.md#移动长窗内的原格场)。由分离二点收敛和 $P$ 的纯幂二点，$h_i'=\Delta(P)$。

给定充分大的整数 $k$，令 $r=2^{n_j+i}, R=2^kr$。按[两团平均双边界 (1)](../../../ising-to-o-n/work/xy-cft/endpoint/upper.md)，格上两个归一概率窗的同号四点可比于 $b_R^2/d_r^2$，单窗二阶矩可比于 $g_r$。应用条件为三处二荷近纪录及 $N=2$ 的角流比较，[相对幂 (1)](inherit.md)使近纪录常数与 $i,k$ 无关。固定 $i,k$ 后先送 $j\to\infty$ 得
$$
    \left|-\tfrac12\log_2 B_P(k)-\sum_{t=i}^{i+k-1}l_t'\right|
                                                        \le C_\beta .\tag{5}
$$
特别 $B_P(k)>0$，有界 $k$ 内还对 $P$ 一致远离零。记 $F(k)=-\frac12\log_2 B_P(k)$，小于门槛的 $k$ 可暂置为零。将 (5) 分段得 $|F(k+m)-F(k)-F(m)|\le C'_\beta$，小档用 $l'$ 的有界性。比较 $F(km)$ 分别按 $k,m$ 等分即知 $F(k)/k$ 收敛，误差至多 $C'_\beta/k$。所以 $D_2(P)$ 连续，且
$$
             \sum_{t=i}^{i+k-1} l_t'=kD_2(P)+O_\beta(1)              \tag{6}
$$
在所有位置和长度一致。换窗不改右侧斜率。再用 $d_{2^k r}/d_r$ 的严格下降和 $b_r/b_{2^k r}$ 的上幂即得 (1)。

现在在一对不同温度的共同子列上使用[各自接线的次序 (2)](annulus.md)，取 $r=2^{n_j},R=2^kr$。先送 $j$ 再送 $k$，用 (6) 得 (4) 前两项。由[逐聚点角流 (3)–(4)](../../../ising-to-o-n/work/xy-cft/oddgain/spectrum.md#每份场律的质量测度)，$L c_\beta(1/L)$ 在每份磁聚点列上有由该聚点确定的极限。这一定理使用同温度的角流，真角归一中包含该温度的 $\beta$。对[低频增量 (2)](circulation.md)取 $L=2^{n_j}$ 即得剩余断言。

## 有限数目的小区间

设 $q^\circ$ 如[盒内探针](circulation.md)。固定 $\eta>0$，置
$$
          E_n(\eta)=\{\beta:q^\circ_\beta(2^n)>2^{\eta n}\}.
$$
它能由至多 $C_\eta$ 个长度 $O(2^{-\eta n/2})$ 的区间覆盖。确实 $g_{8L}^4$ 和 $D_L$ 都随逆温度不减，前者的对数总变差为 $O(n)$，用 $\beta_\chi$ 处的多项式下界。按前者的二进对数每增加 $\eta n/2$ 切段。在每段中从段首到 $E_n(\eta)$ 的任一点，$q^\circ$ 都至少 $2^{\eta n/2}$。故[温区积分 (2)](circulation.md)给出所称长度，取上确界即可。

于是 $\limsup_n E_n(\eta)$ 的 Hausdorff 维数为零。$\liminf_n E_n(\eta)$ 至多可数，因为每个 $\bigcap_{n\ge n_0} E_n(\eta)$ 至多有 $C_\eta$ 个点。取可数个 $\eta\downarrow0$，并用逐温度的 $q^\circ\asymp_\beta q$，得到
$$
 \limsup_n n^{-1}\log_2 q_\beta(2^n)\le0
       \quad\text{在零维例外集外},\qquad
 \liminf_n n^{-1}\log_2 q_\beta(2^n)\le0
       \quad\text{在可数例外集外}.                                  \tag{7}
$$

## 用窗口恢复累计量

在所给经验概率上附加两份增量的整张平移表，必要时再取子列。起点左方缺失坐标任意有界填补。极限是平移不变的，磁场边缘由[长窗结论](inherit.md)集中在 $F_\beta$。在支集上 (6) 可用，故对联合极限积分并令 $k\to\infty$，$l_0'$ 的均值是 $\int D_2\,d\mu$。而 $h_0'$ 的均值是 $\int\Delta\,d\mu$。于是
$$
 \frac1N\log_2 q_\beta(2^N)
      =\frac1N\sum_{n<N}(1-4h_n+l_n)+O_\beta(N^{-1})
       \ \longrightarrow\ \int(1-4\Delta+D_2)\,d\mu
$$
在给定子列成立。由 (7) 即得 (3)，在只知下极限时取达到下极限的一列。最后由紧性和连续性在支集上取最小值，即得 (2)。

这里没有用全格距假设 W。排除开隙的一种足够条件是在可能出现的共形不动场上证明 $D_2>4\Delta-1$，其中 $D_2$ 可只按本文磁四点定义。这一严格不等式仍缺。

## 例外温度的总超额

可以把可数例外进一步量化。对任意 $u<v$，有
$$
            \sum_{n\ge0}2^n\frac{g_{2^n}(u)^2}{b_{2^n}(v)}<\infty.       \tag{8}
$$
确实在[温区均值的第一项 (1)](../../../ising-to-o-n/work/xy-threshold/dormant/budget.md#结论)，分母 $\overline V_n$ 至多为 $V_n(v)$，由 (1) 所用的[相对幂](inherit.md)在 $v$ 处有 $V_n(v)\lesssim_v2^{3n/2}b_{2^n}(v)$。不需要在温度内部统一取相对幂常数。

写
$$
       e(\beta)=\left(\min_{P\in F_\beta}(1-4\Delta(P)+D_2(P))\right)_+.
$$
则在两端都包含的闭温带上有
$$
             \boxed{\qquad \sum_{\beta} e(\beta)<\tfrac12 .\qquad}   \tag{9}
$$
和按所有有限子集取上确界。取任意有限个 $e>0$ 的温度 $u_1<\cdots<u_m$。由经验概率的恢复公式，$\liminf_n n^{-1}\log_2 q_{u_i}(2^n)\ge e(u_i)$。把这些对数相加，令 $L=2^n$，分组为
$$
   \log_2\frac{L g_L(u_m)^2}{b_L(u_1)}
       +\sum_{i<m}\log_2\frac{L g_L(u_i)^2}{b_L(u_{i+1})}.
$$
和号内各项最终非正，由 (8)。首项由温度单调性至多是以 $u_m=\beta_c,u_1=\beta_\chi$ 代入所得的值，故至多 $(1/2-\epsilon)n+O(1)$，其中 $\epsilon>0$ 只取决于这两个固定端点。除以 $n$ 取下极限得 (9)。

即使正幂超额为零，(8) 仍有以下限制。若 $q_\beta(2^n)\ge c>0$ 的 $n$ 有正下密度，则对任意 $u<\beta<v$ 在闭温带内，
$$
        g_L(u)/g_L(\beta)=o((\log L)^{-1/2}),\qquad
        b_L(\beta)/b_L(v)=o((\log L)^{-1}).
$$
端点处只取有邻点的一边。事实上由 (8)，在这批 $n$ 上第一项的平方和与第二项的和均收敛。由[接线次序 (2)](annulus.md)两项随半径增长均至多为先前任一值的固定倍。取 $[\delta n,n]$ 内的尾和，固定 $\delta$ 小到仍含正比例指标，得所述小量。

## 移动长窗同时要改变两个读数

对 $u<v$ 和任意起点 $k_i\ge0$ 及长度 $N_i\to\infty$，设
$$
      \frac1{N_i}\sum_{k_i\le n<k_i+N_i}
                  \delta_{(P_{u,n},P_{v,n})}\longrightarrow\nu .
$$
$\nu$ 集中在满足 (4) 的共形场对上。存在处处正的有界可测 $\omega(\beta)$，使
$$
 \boxed{\begin{aligned}
 \limsup_i \int_u^v\frac{\omega(\beta)}{N_i}
       \sum_{k_i\le n<k_i+N_i}q_\beta(2^n)\,d\beta
 \ \le\ \min\Big\{&
     (\log 2)\int[\Delta(P)-\Delta(Q)]\,d\nu(P,Q),\\
    & C\int[C_J(Q)-C_J(P)]\,d\nu(P,Q)\Big\}.
 \end{aligned}}                                                     \tag{10}
$$
取 $\omega$ 为[接线积分 (3)](annulus.md)的权与
$\inf_{L\ge1}q^\circ_\beta(L)/q_\beta(L)$ 的较小者，后者只取整数 $L$。第一项直接取 $r=2^{k_i},R=2^{k_i+N_i}$，对数差除以 $2N_i$，按 (5) 之前的普通增量识别即可。第二项逐档用[横向频率下界 (2)](circulation.md)，把 $2^nc_\beta(2^{-n})$ 作为两份原格表的有界附加坐标。在任一聚点该坐标由磁场确定，在不动场上等于 $C_J$，故平均收敛。这样使用移动窗口不需把 (7) 误用于两半径的商。

若在正测度的一组中间温度上，这些窗口内 $q_\beta$ 的均值有正下极限，则由 Fatou，两个端点的磁维数均值严格下降，角流系数均值严格上升。反过来，任一读数的均值相同，就迫使 $q_\beta(2^n)$ 在温度和窗内均匀选档的乘积测度下依概率趋零。最后一步可先删去 $\omega<\delta$ 的温度，再令 $\delta\downarrow0$。
