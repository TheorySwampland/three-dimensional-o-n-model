# 极点宽度以外的单横轴四阶判据

**研究推导，待复核。** 取[补偿磁场](approach.md)的全部假设、单位和记号，特别 $q_*\to1$ 是任意一个有界压强水平。另设 $(1-q_*)/\tau\to\infty$。本页在 $\tau\ll1-q\ll1$ 把额外压强的检验缩到一根横轴上的四阶累积量。在任意分量下用到四个标号的稳定性，避免了比较多色配对的高阶系数。

## 判据

按第一轴取 $h$，允许为零。选一根横轴 $a\ne1$。以 $Q$ 表示[补偿磁场的双层图](approach.md#参数)，$X_i=\sqrt s (Y_i-v_i h)$，$s=1-q$，撇号表示第二层。置
$$
 \Delta(q,h)=\sum_{i,j}\operatorname{cum}_Q
          (X_i^a,(X'_i)^a,X_j^a,(X'_j)^a).
$$
此处先求和再取正部。则
$$
 \boxed{\begin{aligned}
  &\eta^N \mathbb E e^{U+q_*B}
                    \longrightarrow\mathcal I(0)D(1)^N\\
  &\quad\Longleftrightarrow\quad
    \lim_{r\downarrow0}\limsup_R
       \sup_{|h|\eta\le L}
       \int_{1-r}^{\,1-(1-q_*)/(1-\delta)}
                  [\Delta(q,h)]_+ \frac{dq}{1-q}=0
                 \qquad(L<\infty,\ 0<\delta<1/2).
 \end{aligned}}                                                       \tag{1}
$$
极限常数用[次临界压强](../largefield/pressure.md#记号和结论)的记号。右边对充分小的一组固定 $\delta\downarrow0$ 成立就够。下文 $p=s\mathbb E_Q B$、$\epsilon=\sqrt{\tau/s}$。一个充分条件是
$$
       \Delta(q,h)\le C_{L,\delta}
                 \big(p^{1+c}+s^c+\epsilon^c\big)
                    \quad\text{对某个 }c>0 .                        \tag{2}
$$
也可把 (1)、(2) 的 $\Delta$ 换成下式单一复荷表的偏差。取横向 $a=2,b=3$，$z_i=(X_i^a+\mathrm i X_i^b)/\sqrt2$，$C_a$ 为第 $a$ 轴跨层协方差，写
$$
 \Xi(q,h)=\sum_{i,j}\mathbb E_Q z_i z_j \bar z'_i\bar z'_j
                 -(\operatorname{tr}C_a)^2-\|C_a\|_{\rm F}^2 .
$$
这里所扣的两份高斯配对只用跨层边。还没有对一般分量证明 (2) 或其复荷版本。即使 (1) 右边成立，仍须处理与 $\tau$ 同阶或更窄的区间，才能从本页方法得到 $q=1$ 的压强。

## 实稳定的四枚中心标号

对四个标号，设多仿射式 $F(t)=\mathbb E\prod_i(1+t_i Q_i)$ 实稳定，常数项一，各一次项为零。允许 $Q_i$ 为复随机变量。写二次系数为 $-a_{ij}\le0$、三次为 $b_{ijk}$、四次为 $c_4$，二次的符号来自 Rayleigh。则
$$
  \left|\operatorname{cum}(Q_1,Q_2,Q_3,Q_4)\right|
      \le C\sum_{\text{四圈 }C_4}
                         \prod_{ij\in C_4}\sqrt{a_{ij}} .           \tag{3}
$$
只取四个不同标号的无向简单圈，位置容许重合。

事实上三标号的 Rayleigh 二次式给 $b_{ijk}^2\le4a_{ij}a_{ik}a_{jk}$。记
$$
    A=a_{12}a_{34},\qquad B_0=a_{13}a_{24},\qquad C_0=a_{14}a_{23}.
$$
取 $A$ 最小。对第一二标号的 Rayleigh 式，剩余两变量取 $x,y$，与 $-x,-y$ 的式子平均，得
$$
  a_{12}+a_{13}a_{23}x^2+a_{14}a_{24}y^2
   +(B_0+C_0-A-c_4)xy+(b_{134}b_{234}+a_{34}c_4)x^2 y^2\ge0.
$$
固定 $xy$ 优化两平方项，由判别式及三次界，
$$
   |B_0+C_0-A-c_4|
       \le2\sqrt{B_0 C_0}+2\sqrt{A(|c_4|+4\sqrt{B_0 C_0})}.
$$
代入 $c_4=A+B_0+C_0+\kappa$ 并吸收 $\sqrt{A|\kappa|}$，得 (3)，零因子可直接取下确界。

## 纵轴与横轴的竖边方差

用 $T=\Gamma_2$ 表两层全体横向协方差，$R_0=T-\Gamma_1$。有 $0\preceq R_0\preceq T$，$R_0$ 逐项非负，$|(\Gamma_1)_{ij}|\le T_{ij}$，见[实场三阶符号](../larger/transverse.md#第三阶符号的微分式)、[中心化单腿](../largefield/center.md#中心化单腿)。本段 $i,j$ 可在任意一层，$i'$ 为 $i$ 的另一层位置。令
$$
              d_0=\sqrt\epsilon+\sqrt s .
$$
用[补偿磁场 (3)–(4)](approach.md#结论)及[有号投影的定量界 (1)](../harmonic/center.md#结论)，
$$
 \begin{gathered}
   \|T-ff^{\mathsf T}\|_{\rm F}+\|R_0\|_{\rm F}\lesssim d_0,\qquad
   (R_0 f,f)\lesssim\epsilon^2,\qquad
   \sum_{i,j}(R_0)_{ij}T_{ij}\lesssim d_0^2,\\
   \sum_{i\text{ 在第一层}}(R_0)_{ii'}\lesssim 1,\qquad
   \sum_{i\text{ 在第一层}}T_{ii'}\lesssim1 .                       \tag{4}
 \end{gathered}
$$
第一行最后一项只需 Cauchy 和前两项。第二行第一项是两根轴跨层块的迹差，主模上的差是 $O(\epsilon^2+s)$，因主模等于 $\operatorname{Var}V_a-\operatorname{Var}D_a$。其余迹之和由 $p$ 控制。

令 $m_a=\mathbb E_Q X^a$，$Z_a^0$ 表 $Z_a$ 中先从两层各自减去 $m_a$ 再取重叠。由下式可只估计横向的四阶正部，
$$
 \boxed{\quad
   \left|\sum_{i,j}\operatorname{cum}_Q
          (X_i^1,(X'_i)^1,X_j^1,(X'_j)^1)-\Delta(q,h)\right|
                       \lesssim d_0 .
       \quad}                                                       \tag{5}
$$
在第 $1,2$ 轴取 $\zeta_i=(X_i^1-m_{1,i}+\mathrm i X_i^2)/\sqrt2$，每处独自取 $\zeta_i$ 或 $-\bar\zeta_i$，对这四枚标号使用[中心化单腿的实稳定性](../largefield/center.md#中心化单腿)。二次权 $a_{ij}$ 在同号时是 $(R_0)_{ij}/2$，异号时至多是 $T_{ij}$。从这些标号还原纵、横四阶累积量，作差只余三同号一异号的词。因此 (3) 的每圈有两条 $R_0$ 边、两条 $T$ 边，且两条 $R_0$ 边相邻。

现在标号是 $i,i',j,j'$。若四圈不含 $ii',jj'$，拆成两个对边组，各有一条 $R_0$ 和一条 $T$。同层边与同层边相对，跨层边与跨层边相对，因此层对称及 Cauchy 使点位和至多为 $C d_0^2$，用 (4) 第一行。若含 $ii',jj'$，则均含，这两条边恰有一条 $R_0$ 和一条 $T$。先对这两条与另两条用 Cauchy，垂直对边组的平方和有界，另一组的平方和至多 $C d_0^2$。得到 (5)。

## 余迹的微分

记 $L_a=Z_a-V_a^2+D_a^2$，$\sum_a L_a=sB$。则
$$
\begin{aligned}
   \operatorname{Var}_Q(sB)&\lesssim [\Delta(q,h)]_+ + d_0,\\
   [\Delta(q,h)]_+&\le \mathbb E_Q (sB)^2+C(\epsilon+s),\\
   s^2\partial_q\mathbb E_Q B&=\operatorname{Var}_Q(sB)+O(\epsilon+s).
                                                                    \tag{6}
\end{aligned}
$$
在第三行固定 $h$。此处 $D_a$ 是 $D$ 的第 $a$ 坐标，$D(1)$ 的用法仍指行列式因子。

先看横轴，$Z_a=Z_a^0$。四点展开给
$$
  \operatorname{Var}_Q Z_a^0
     =\|A_a\|_{\rm F}^2+\|C_a\|_{\rm F}^2+\Delta(q,h).
$$
纵轴的最后一项改为 (5) 左边的第一项。前两项之和是 $\|\Gamma_a\|_{\rm F}^2/2=1/2+O(d_0^2)$，利用 $(\Gamma_a f,f)=1+O(\epsilon^2)$，且此和至少为 $1/2-O(\epsilon^2)$。于是用[补偿磁场 (3)](approach.md#结论)从 $Z_a^0$ 中减去 $V_a^2$，横轴有
$$
 \Delta(q,h)-C(\epsilon+s)\le
      \operatorname{Var}_Q L_a
           \le \Delta(q,h)+C d_0^2.                                \tag{7}
$$
这里加回 $D_a^2$ 只带来 $O(s)$，由[差模式 (8)](approach.md#同一场的竖边展开)及各读数的二阶界。任意两根不同轴有 $\mathbb E_Q L_a L_b\ge0$，因 $L_a$ 正是第 $a$ 轴的 $s$ 倍非主模重叠，仍是[正交基的平方和](approach.md#同一场的竖边展开)。得到 (6) 第二行。

纵轴还要处理 $Z_1-Z_1^0$ 的中心部分
$$
           H_m=m_1^{\mathsf T}(X^1+(X')^1-2m_1) .
$$
由 $\|m_1\|\lesssim1$、$|v^{\mathsf T}m_1|\lesssim\epsilon$ 和[有号投影界 (1)](../harmonic/center.md#结论)，$\operatorname{Var}_Q H_m\lesssim d_0^2$。具体按 $m_1$ 的正负部分分别减去主模，再加回系数 $O(\epsilon)$ 的一项即可。故用 Cauchy 得 $\operatorname{Var}_Q Z_1=\operatorname{Var}_Q Z_1^0+O(d_0)$。由 (5) 及主模比较得到 $\operatorname{Var}_Q L_1\lesssim[\Delta]_++d_0$。与横轴求和得 (6) 第一行。最后 $\partial_q\mathbb E_Q B=\operatorname{Cov}_Q(B,Z/s)$，且
$$
 \operatorname{Cov}_Q(s B,|V|^2)
     =\operatorname{Cov}_Q(Z,|V|^2)-\operatorname{Var}_Q(|V|^2)+O(s)
     =O(\epsilon+s),
$$
所以 (6) 第三行也成立。

## 只检查跨层复荷

取开头定义 $\Xi$ 的两根横轴，置
$$
  I=(Z_a+Z_b)/2,\qquad
  J=\tfrac12\sum_i(X_i^b (X'_i)^a-X_i^a (X'_i)^b).
$$
则 $\sum z_i\bar z_i'=I+\mathrm iJ$。只旋转第一层的这两个轴，配分不变。关于转角二次求导得到
$$
          \mathbb E_Q J^2=\frac{s}{4q}\mathbb E_Q(Z_a+Z_b)=O(s).
$$
故 $\Xi=\operatorname{Var}_Q I-1/4+O(d_0^2)$，这里用 $\|C_a\|_{\rm F}^2=1/4+O(d_0^2)$，即 (4) 与主模、差模式的方差界。

在[主模增量](approach.md#增加一根轴的作用)中把 $r Z_a$ 换成 $r(Z_a+Z_b)$。正展开的上下界仍然成立，对居中的 $V_a$ 加场时该轴耦合仍最大，故得到
$$
      \operatorname{Cov}_Q(V_a^2,Z_a+Z_b)=1/2+O(\epsilon).
$$
$b$ 同理。又 $(V_a^2+V_b^2)/2$ 的方差为 $1/4+O(\epsilon^2)$，用同一主模的混合累积量。因此
$$
             \operatorname{Var}_Q((L_a+L_b)/2)
                            =\Xi+O(d_0^2).
$$
方差凸性及 $\mathbb E_Q L_a L_b\ge0$，$0\le\mathbb E_Q L_a=\mathbb E_Q L_b\le p$，给
$$
     \Xi\le\Delta+C d_0^2,\qquad
     \Delta\le2\Xi+C(d_0^2+p^2).
$$
这就允许在下面的积分判据与充分条件里互换这两种四点偏差。

## 传到压强

记 $u=\eta h$，$j_q(u)=s^{N/2}J_q(h)$。首先，对 $q\le q_*$，只要 $q\to1$ 就有 $\tau\ll s$。取 $u$ 在任意紧集上随图变化，有
$$
  \liminf_R\big(j_q(u)-j_*(u)\big)\ge0,\qquad
           j_*(u)=2^{-N/2}\mathcal L(u)^2 D(1)^N .                  \tag{8}
$$
用[式 (6)](approach.md#同一场的竖边展开)先只留 $qU$，令辅助场 $a=h+\sqrt{q/s}\,y$，此时 $\eta a=u+o(1)$ 对固定 $y$ 成立，加回 $e^{qB}$。按[单层强场重叠 (3)](../largefield/pressure.md#初始强场的重叠)，$M-M'$ 趋于协方差 $2I_N$ 的高斯，$B$ 趋于与之独立的次模高斯乘积之和，其指数期望为 $D(1)^N$。将后一个指数先截在固定高度，用 Fatou，再放开即可，差模式贡献 $2^{-N/2}$。固定 $q<1$ 时 $j_q(u)\to 2^{N/2}(1+q)^{-N/2} j_*(u) D(q)^N/D(1)^N$，由[同一场的次临界公式 (6)](../largefield/pressure.md#只在线性化主模时通过临界值)。

对 $q\to1$，有
$$
     \eta^N\mathbb E e^{U+qB}
          =\pi^{-N/2}(1+O(s))\int j_q(u)\,du .                     \tag{9}
$$
这是[线性化与差模式 (8)](approach.md#同一场的竖边展开)。各 $j_q$ 在紧集上有统一正上下界，对数关于平方半径凹，总积分有界，故有统一的高斯尾上界。确实可取固定大半径，至该半径至少在一点已降至原点值的一半，否则与积分界冲突。由 (8)–(9)，若 (1) 左边成立，则对任意 $q\le q_*$、$q\to1$，都有 $j_q\to j_*$ 在紧集上一致。这里用压强随 $q$ 不减，且 $\pi^{-N/2}\int j_*=\mathcal I(0)D(1)^N$。如在紧集有固定超额，可用对数凹性沿平方半径向右插值及 (8) 的下界，在正长度区间保留超额，与积分收敛矛盾。

令 $t=-\log s$，点表示固定 $u$ 时关于 $t$ 的导数。由[积分式 (5) 的证明](approach.md#非主投影的交叉项)及 (6)，
$$
     (\log j_q(u))^{\boldsymbol\cdot}=p+O(\epsilon^2+s),\qquad
     \dot p+p=\operatorname{Var}_Q(sB)+O(\epsilon+s).                \tag{10}
$$
以下区间总取 (1) 右边的积分区间。用 $dt=dq/s$，任一固定 $c>0$ 的 $(\epsilon^c+s^c)$ 积分上界为 $C_c((\tau/(1-q_*))^{c/2}+r^c)$。对固定 $r$，在左端的 $p$ 极限是
$$
             r N\sum_{j\ge2}\frac{(1-r)\ell_j^2}
                                      {1-(1-r)^2\ell_j^2}=O(r)
$$
由[固定次临界全格点公式及矩](../largefield/pressure.md#把竖直系数从零移到任意固定次临界值)。故若 (1) 左边成立，第一式给 $\int p\,dt\to0$，极限按先 $R$ 后 $r\downarrow0$，在紧集上一致。由 (10) 和已知的指数矩，$\dot p$ 有界，故 $\sup p\to0$。再用第二式得 $\int\mathbb E_Q(s B)^2\,dt\to0$，从而由 (6) 得 (1) 右边。

反之假定 (1) 右边，或者 (2)。由 (6)、(10)，在 $p$ 不超过充分小的固定常数期间，可吸收 $p^2$ 及 (2) 中的 $p^{1+c}$，
$$
                  \dot p+p/2\le b(t),\qquad
                     \lim_{r\downarrow0}\limsup_R\int b(t)\,dt=0 .
$$
这里第一种情形可取 $b=C([\Delta]_++d_0)$，第二种情形取 $b=C(d_0+\epsilon^c+s^c)$。由左端初值和连续性，充分小 $r$、充分大 $R$ 时这在全段成立，故 $\sup p+\int p\,dt\to0$。回 (10) 第一式得 $j_q\to j_*$ 在右端 $q=q_1=1-(1-q_*)/(1-\delta)$ 的紧集上一致。对 (2) 所说的充分性，这里也已得到 (1) 右边。

最后处理从 $q_1$ 到 $q_*$ 的区间。注意在 $q_1$ 已知 $\mathbb E_Q Z\to N/2$、$p\to0$，对每个固定 $L,\delta$ 都成立。因而[式 (9)–(10) 和中心重叠](approach.md#条件均值与差的协方差)在 $q_1$ 给 $\limsup_R\mathbb E_Q e^{c_N|Z|}\le C_N$，这里常数不依赖于 $\delta,L$。主模 $V$ 趋于协方差 $I_N/2$ 的中心高斯，由[主模全部累积量](approach.md#增加一根轴的作用)。并且 $s B\to0$ 于一次均值，因 $\mathbb E_Q e^{-q_1 B}\le1$ 由非主模的正系数展开，负部代价至多 $s/q_1$。所以取固定 $\delta<c_N/2$，
$$
           J_{q_*}(h)/J_{q_1}(h)=\mathbb E_Q e^{\delta Z}
                      \longrightarrow (1-\delta)^{-N/2}.
$$
由此 $j_{q_*}\to j_*$ 在紧集上一致。再用 (9) 的积分式和尾界，即证 (1)。

(1) 没有使用逐点同轴 Wick 比较。如果这条强比较在相应图的横轴上成立，$\Delta\le0$ 将立即满足判据。仅仅知道每个非负窗的同一根横轴四阶亏损非负，不能在本证明中把任意四个指定位置的累积量逐项换成非正数。
