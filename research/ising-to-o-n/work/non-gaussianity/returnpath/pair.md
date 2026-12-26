# 一份指定配对上的逐边磁权和逐处多荷权

**研究推导，待复核。** 三维零场最近邻铁磁单位球面，固定有限整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 先取[周期热力学极限](../../continuity/sphere.md)。只估计固定阶。不用 Wick 假设、二荷纪录或磁上指数二。

把[每处只冻结一根腿](../newton/charge.md#每个高荷仅冻结一根腿)和[按指定边选择零方向](../splice/neighbor.md#给定一份配对)并用。新输入是两个局部偶极在大距离上只留一条跨边时的估计。按[两访之差](../../large-charge/orderhit.md#单链的次序恒等式)保住这条边的普通二点，近处两次时间各按自己的尺度估计。

## 结论

写 $z=s^1+\mathrm i s^2$，用最大范数，$Q_r$ 为半径 $r$ 的格盒。置
$$
 \begin{gathered}
 G(x,y)=\langle z_x\bar z_y\rangle,\quad g_r=G(0,re_1),\quad
 b_r=\langle z_0^2\bar z_{re_1}^2\rangle^{1/2},\quad X_r=\sum_{x\in Q_r}G(0,x),\\
        a_r=X_r/r^3,\qquad B_r=\max_{1\le l\le r}(l/r)^3 b_l,\qquad
        \theta_r=B_r/a_r .
 \end{gathered}
$$
半径为正整数。取 $Q_{CR}$ 内有编号的中心 $x_i$，每处 $q_i\ge1$ 枚有编号的普通磁腿。不同中心的空间位置可重合。令
$$
        r_{ij}=1\vee |x_i-x_j|,\qquad 1\le d_i\le\min_{j\ne i}r_{ij}.
$$
取任一指定配对 $\pi$，只要求一个中心内没有腿互配。以[球面配对](../tensor/cut.md#原格点恒等式)的实色单位计质量 $M_\pi$，不含端向量的内积，有限体积时先取上极限。则
$$
 \boxed{\qquad
       M_\pi\ \lesssim_*\
          \prod_{(i,j)\in\pi} a_{r_{ij}}
                 \prod_i \theta_{d_i}^{q_i-1}.
       \qquad}                                                      \tag{1}
$$
每条边按重数计入。$\lesssim_*$ 表示可乘任意给定的 $R^\epsilon$，常数允许依赖 $\epsilon>0$、模型、$C$ 及总腿数。空配对费用为一。改用[实际时间的普通桥](../traceaxis/active.md#普通链的绝对时间)只需每条桥乘二。

例如一条指定桥从 $u$ 到 $v$ 按给定次序在 $x_1,\ldots,x_m$ 切开，各处付一枚 $\theta_{d_i}$，并且从 $u$ 经这些点到 $v$ 的所有 $m+1$ 条边都保留各自的 $a$。多条桥在同点共 $k$ 次切开，该中心若无自配可以付 $\theta_{d_i}^{2k-1}$。若某一段的起终端同属该中心，可以另分中心按距离一处理。配对引出的实际时间因子来自在每次停留中选切口，允许其它未标出的返程。

## 两个尺度的比较

对 $1\le s\le t\le C'R$，有
$$
 \begin{gathered}
    (s/t)^3a_s\le a_t\lesssim(s/t)a_s,\qquad
    b_s\lesssim g_s\lesssim a_s,\qquad B_s\lesssim a_s,\qquad
    G(x_i,x_j)\lesssim a_{r_{ij}},\\
                     \theta_t\lesssim_*\theta_s .                   \tag{2}
 \end{gathered}
$$
第一行用[滑动红外与轴值和比较](../../large-charge/tensorhardy.md#轴值和与盒内和)、[普通配对的上界](../../large-charge/labelexchange.md#多标签交换)及 $X_s$ 不减。为证末式取 $0<\delta<5/6$，在二进半径 $t=2^v$ 令
$$
     2^{Y_v}=\max_{0\le j\le v}
          2^{\delta(v-j)}2^{3j} b_{2^j}.
$$
有 $t^3B_t\lesssim2^{Y_v}\lesssim t^{3+\delta}B_t$，第一步用 $b$ 不增。先取 $s=2^u$。若取得最大值的 $j$ 不超过 $u$，则 $2^{Y_v}\le(t/s)^\delta 2^{Y_u}$。否则 $j$ 自身是 $\delta$ 纪录，由[二荷纪录和磁化率 (1)](../twoplane/budget.md#包络和磁化率)得
$$
            2^{Y_j}/X_{2^j}\lesssim_\delta 2^{Y_u}/X_s .
$$
再用 $2^{Y_v}=2^{\delta(v-j)}2^{Y_j}$、$X_{2^j}\le X_t$。两种情形都只损失 $O_\delta(R^{2\delta})$。固定倍率上 $a,B$ 分别可比，故任意半径也成立。下文取 $\delta$ 任意小。这里没有把 $g_s$ 与 $a_s$ 逐尺度等同。

## 一条实桥在任意小盒的时间

给定 $Q_{C'R}$ 内真端 $u,v$，取质量 $G(u,v)$ 的实际时间桥 $\mu_{uv}$，总占时记作 $T$。对每个 $\epsilon,M>0$，除去 $\limsup_{\rm vol}$ 质量 $O_{\epsilon,M}(R^{-M})$ 的路径，同时有
$$
              T(Q_h(w))\le C_\epsilon R^\epsilon h^3 B_h
      \qquad(w\in Q_{C'R},\ 1\le h\le C'R).                        \tag{3}
$$
列出[面片分格](../replica/recordtime.md#分离高矩)在这里需要的三维形式。取 $0<\delta<\min(1,\epsilon/3)$，并令 $\widetilde B_h=\max_{l\le h}(l/h)^{3-\delta}b_l$。奇数 $k$ 枚切口互距及到两端的距离至少 $l$ 时，由[单链换色 (4)](../../large-charge/orderhit.md#单链的次序恒等式)及[分离多点 (1)](../twoplane/envelope.md#分离多点)，有
$$
     \limsup_{\rm vol}\int\prod_{j=1}^k T_{x_j}\,d\mu_{uv}
                      \lesssim_k \widetilde B_l^k .
$$
两普通端各付常数，无须它们互离。不同点的实际时间可先积掉各次停留的份额。

对边长 $h=L^n$ 的半开立方盒，以 $F(h)$ 记总时间 $k$ 次矩的上界，取所有待用盒及端点的上确界。依盒内时间比例独立抽 $k$ 点。若上述分离条件以 $l=h/L$ 至少一半概率成立，积分付 $C_{k,L}(h^3\widetilde B_h)^k$。否则由并集界，某个半径 $l$ 的格盒有固定比例质量，包括靠近指定端点的情形，故某一直接子盒也有至少 $c_k$ 比例的质量。因此
$$
       F(h)\le C_k L^3 F(h/L)+C_{k,L}(h^3\widetilde B_h)^k .
$$
取 $k\delta>3$，再取 $L$ 充分大，用 $h^3\widetilde B_h\ge L^\delta(h/L)^3\widetilde B_{h/L}$ 及 $T_x\le1$ 递推。任意盒向外取整只改变常数。由 $\widetilde B_h\le h^\delta B_h$，预先把 $k$ 取到足够大，Markov 不等式与多项式个盒的并集界给出 (3)。

以下用一项局部平均。若有界单点自旋读数的乘积期望中，待移动的一枚读数距其它各点至少 $h$，则可在该点用支于半径 $h/8$ 的有号权平均，误差 $O_M(R^{-M})$，权的总变差有界，最大绝对值至多 $C_{\epsilon,M} R^\epsilon h^{-3}$。确实[局部插入的差分 (2)](../symmetric/chart.md#局部插入的差分)给 $k$ 阶差分 $O_k(h^{-k})$。在半径 $l=\lfloor R^{-\epsilon/4}h/8\rfloor$ 上取质量一且消去 $1$ 至 $k-1$ 次矩的权，用[离散消矩](../symmetric/chart.md#保持消矩的逐层平均)的单层构造。$l$ 有界时直接取点质量，其余情形由离散 Taylor 误差 $O_k((l/h)^k)$，取 $k$ 充分大即可。两枚相互远离的读数可依次这样处理。差分只对固定位置的热力学极限矩使用，不对带路径限制的单项使用。

## 一个二荷及两个局部偶极

先估计 $H_{uv}(x)=\langle z_x^2\bar z_u\bar z_v\rangle$。设 $h=1\vee|x-u|\le D=1\vee |x-v|$，则
$$
                        H_{uv}(x)\lesssim_* B_h a_D .               \tag{4}
$$
$h$ 有界时由普通配对得出。若 $|u-v|\ge D/4$，对 $x$ 作上一节的平均，代入[一访公式 (5)](../traceaxis/active.md#普通链的绝对时间)
$H_{uv}(x)=2\int T_x\,d\mu_{uv}$。取权的绝对值后，由 (3) 得上界
$$
         C_\epsilon R^{2\epsilon}B_h G(u,v)+O_M(R^{-M}).
$$
例外集只用 $T_x\le1$。所有热力学极限均在固定 $R$ 的有限点集上取。由 $B_h\gtrsim h^{-3},a_D\gtrsim D^{-3}$ 可吸收误差。余下情形 $u,v$ 在 $x$ 指向 $v$ 的某一最大坐标方向上均离开至少 $3D/4$。在该方向距 $x$ 约 $D/3$ 的整面作反射 Cauchy，二荷范数至多 $C B_D$，另两同号腿的范数由跨面普通配对至多 $C a_D$，同样得 (4)。

再取 $|x-y|=D$，$|x-u|=h,\ |y-v|=l$，其中 $1\le h,l\le D/64$。有
$$
 \begin{aligned}
   J_+&=\langle z_x^2 z_u\bar z_y^2\bar z_v\rangle
                            \lesssim B_D^2 a_D,\\
   J_-&=\langle z_x^2\bar z_u\bar z_y^2 z_v\rangle
                            \lesssim_* B_h B_l a_D .                \tag{5}
 \end{aligned}
$$
首行在分离坐标的中间整面反射。对左侧记 $x',u'$ 为镜点，
$K=\langle z_x^2\bar z_{x'}^2\rangle,\ G_0=G(x,x'),\ A_0=G(u,u')$。由[同号辅助腿反射 (7)](../replica/collar.md#一枚双荷与本地普通窗的反射)保留 $A_0$，有
$$
             \langle z_x^2 z_u\bar z_{x'}^2\bar z_{u'}\rangle
                      \lesssim K A_0 \lesssim B_D^2 a_D .
$$
具体地，$G(x,u')^2\le G_0 A_0$，普通四腿配对和反射给
$H_{x'u'}(x)^2\lesssim K G_0 A_0$，再用[带背景六腿式 (2)](../../large-charge/labelexchange.md#三角不等式)消去 $G_0$。右侧同理。无需 $g_D$ 的下界。

由[有序二访 (3)](../../large-charge/orderhit.md#单链的次序恒等式)，将实际时间的份额先积掉，
$$
            |J_--J_+|\lesssim \int T_x T_y\,d\mu_{uv}.
$$
固定 $u,v$，在左侧的**有号差**上，对 $x,y$ 分别按 $h,l$ 作消矩平均。右侧取权绝对值，再同时用两次 (3)，上界为
$C_\epsilon R^{4\epsilon}B_h B_l G(u,v)+O_M(R^{-M})$。由于 $B_D\le\min(B_h,B_l)$，得到 (5) 次行。这里保留了跨越距离 $D$ 的普通边，若只在两局部偶极各自附近反射则会失去它。

## 同一纵轴的权和辅助偶极

取[实参数零向量](../nullcone/forest.md#用同一根零向量切一对位置)及各处读数
$$
  v(t)=(1+t^2,\mathrm i(1-t^2),2\mathrm i t,0,\ldots),\qquad
  L_i=v(t_i)\cdot s_{x_i} .
$$
有 $v(t_i)\cdot v(t_j)=2(t_i-t_j)^2$。可取实数使
$$
          (t_i-t_j)^2\asymp a_{r_{ij}}^{-1}\quad(i\ne j).           \tag{6}
$$
按[相邻距离累加](../splice/neighbor.md#给定一份配对)把中心依 $r_{ij}$ 从小到大合并，每次把两列首尾连接。对终列相邻的 $i,j$ 以 $a_{r_{ij}}^{-1/2}$ 为增量。从任意 $i$ 到 $j$ 的区间内相邻距离均至多 $n r_{ij}$，又至少一个不小于 $r_{ij}/n$，$n$ 为中心数。用 (2) 即得 (6)。这允许给同点不同编号的中心分配不同参数。

设表 $P$ 的期望是 $C(P)=\langle\prod_i L_i^{q_i}\rangle$。将证
$$
                C(P)\lesssim_* \prod_i\theta_{d_i}^{q_i-1}.        \tag{7}
$$
只需 (6) 有固定比较常数。任意一次换表后，对所得表可另取满足 (6) 的参数。因为每项配对非负，且两组参数下每项的内积乘积相差至多固定倍数。若某处 $d_i$ 有界，可把该处每腿分别列作新中心，保留别处的参数比较后取新的 (6)。原来有贡献的每项仍在，$\theta_{d_i}\asymp1$。因此可只在 $d_i$ 充分大时处理重复腿。由同处自内积零和 (6)，(7) 立即推出 (1)。

凡 $q_i\ge2$ 称为重复处，相应下标组成 $I$。固定 $\eta<1/64$ 充分小，只对 $d_i\ge 2/\eta$ 的重复处放一枚辅助腿。取
$$
         h_i\in\arg\max_{h\le\eta d_i,\ h\ {\rm 二进}} h^3g_h ,
           \qquad x_{i'}=x_i+h_i e_1 .
$$
有
$$
 \begin{gathered}
       X_{d_i}\lesssim_\eta (1+\log R)h_i^3g_{h_i},\qquad
       a_{h_i}\lesssim_\eta (1+\log R)g_{h_i},\\
            \theta_{h_i}\lesssim_\eta(1+\log R)\theta_{d_i}.        \tag{8}
 \end{gathered}
$$
第一步先用 (2) 将盒缩到 $\eta d_i$ 以下的最大二进半径，再对各壳用轴向上界，最小壳用 $g_1>0$。第二步用 $X_{h_i}\le X_{d_i}$，第三步用 $h_i^3B_{h_i}\le d_i^3B_{d_i}$ 和第一步。可在全体原腿与辅助腿上统一取 (6)。主表只含原腿，仍适用 (6)。

取表 $D$ 在每个 $i\in I$ 处含一枚 $L_i$ 和一枚 $L_{i'}$。则
$$
                              C(D)\gtrsim_*1 .                       \tag{9}
$$
先用平面表 $\prod_{i\in I}z_{x_i}\bar z_{x_{i'}}$。不同偶极间普通二点至多
$C\eta\sqrt{g_{h_i}g_{h_j}}$，因为间距至少 $\max(d_i,d_j)/2$，用[轴值尺度比较 (6)](../../continuity/prediction.md#逐点的尺度比较)即可。故 $\eta$ 依标签数取得充分小后，[多个辅助偶极的分母 (10)](../../large-charge/tensorhardy.md#多个辅助偶极的分母)给此表的下界 $c\prod_i g_{h_i}$。其任一非零配对在换成 $D$ 后，每条边的内积之比至少为两端各自 $c a_{h_i}^{-1/2}$ 的积，由 (6)、(2) 及每端至少跨过本组 $h_i$ 可知。因此 $C(D)\gtrsim\prod_i g_{h_i}/a_{h_i}$，再用 (8)。

以下使用[偶数标号交换 (3)](../radiallaw/charge.md#任意标号同时换表)的零场形式。每个 $v(t)$ 除以 $1+t^2$ 后都具有[同一纵轴](../insert/phase.md#同一纵轴和多种横向零向量)，因而该证明的右半平面稳定性仍成立，原来的正倍率也可保留。两张偶数表任意冻结共有的若干枚标签，指定一枚未冻结的标签。把它与任一其它未冻结标签都移到各自的另一表，得到 $P',D'$。交换式为
$$
                 \sqrt{C(P)C(D)}
                  \le \sum \sqrt{C(P')C(D')} .                      \tag{10}
$$
若为奇数表，零场矩直接为零。全是普通单腿的表与真空反复交换，每一对付 $G(x_i,x_j)(t_i-t_j)^2\lesssim1$，故满足 (7)。

## 两类小表

表内 $x$ 有两腿，$u,v$ 各一腿，以 (4) 的 $h,D$ 记距离。每项必有 $x$ 至 $u,v$ 各一条边。用 $x$ 两腿同号、另两腿反号的平面读数支付配对的实色质量，由 (4)、(6) 上界为
$$
           C(P)\lesssim_* B_h a_D/(a_h a_D)=\theta_h
                    \lesssim_*\theta_{d_x}.                       \tag{11}
$$

表内 $x,y$ 各两腿、$u,v$ 各一腿，以 (5) 记距离。$x,u$ 为一组，$y,v$ 为另一组。跨组边数为三或一。三条跨边时用 $J_+$ 支付实色配对，一条跨边时每组都有一条局部边，余下两端恰为 $x,y$，用 $J_-$ 支付。各组同处不互配。由 (5)、(6) 得
$$
       C(P)\lesssim_*
          \frac{B_D^2 a_D}{a_D^3}+
          \frac{B_h B_l a_D}{a_h a_l a_D}
              \lesssim_* \theta_h\theta_l .                       \tag{12}
$$
最后用 (2)。特别若 $u,v$ 是 $x,y$ 的辅助点，按 (8) 可分别把 $h,l$ 换为**原表**给定的 $d_x,d_y$。

## 冻结一腿的归纳

为证 (7)，对每个重复处在 $P,D$ 都冻结一根 $L_i$，在 $P$ 指定 $i$ 处的第二根交换。若第二个被换的标号来自 $D$，它是某枚辅助腿。若该腿被移入 $P'$，原重复处到新增腿的间距，除本组降至 $h_j$ 外，其余只缩短至多固定倍率。反之 $D'$ 中有重复处的最近距离也只需用相应 $h_j$。由 (2)、(8)，两份输出上仍可按原表的 $\theta_{d_j}$ 给每根多余腿计价。辅助腿本身始终为单腿。

先证明有限几类 (7)，其它单腿数任意。

* 只有一处二荷。若搭档为辅助腿，$D'$ 只剩两根同处腿，期望为零。否则 $D'$ 正是 (11)，$P'$ 全是单腿。
* 只有一处三荷。若搭档为同处多余腿或辅助腿，$D'$ 的同处腿过多，期望为零。否则 $D'$ 仍是 (11)，$P'$ 只有一处二荷。
* 只有两处二荷。若搭档为另一处的多余腿，$D'$ 正是 (12)，$P'$ 全是单腿。否则 $P',D'$ 各只有一处二荷，已证。

每步对 (10) 用 (9)，右边为固定数目的项。现对任意表按 $\sum_i(q_i-1)$ 归纳。指定 $i$ 处的第二根交换后，$D'$ 只有一处二荷、一处三荷或两处二荷，均在上列之内。$P'$ 严格减少多余腿数，每个原重复处在两表保留的冻结腿各一根，故两输出在该处的多余腿数之和等于原来的 $q_i-1$。于是每项 $C(P')C(D')$ 至多付 (7) 的右端。由 (9)、(10) 得 (7)。任意小幂损失可在开始时按有限的总步数分配，完成 (1) 的推导。

一般跨簇配对中，同簇不同点若被当成不同中心，(1) 在这些点只能使用簇内距离。沿磁上指数二的合格序列，可另见[跨簇融合](../newton/fusion.md)的直径费用。
