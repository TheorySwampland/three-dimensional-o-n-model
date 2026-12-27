# 在全轴上取最低高度排除三以下留隙的非磁荷

**研究推导，待复核。** 三维最近邻零场自由 XY，在 $\beta_\chi$。按[全轴静止性](../equator/global.md#结论)，任一格距趋零的列都可取子列，使磁律趋于一个伸缩不动聚点 $P$。记所有这些场的紧集为 $K$。以 $\mathcal K_P,\mathcal H_P$ 分别记完整物理、磁反射空间，$D_P$ 为物理径向能量。对[物理紧交换群](../comparison/symmetry.md)的每枚非平凡、且确实出现的特征标 $\chi$，写 $d_\chi(P)$ 为该荷的最低能量。

## 结论

设有 $\delta>0$ 使
$$
     d_\chi(P)<3\quad\Longrightarrow\quad d_\chi(P)\le3-\delta
                   \qquad(P\in K,\ \chi\ne1).
                                                                    \tag{1}
$$
则全轴上根本没有这样的低荷。换言之，
$$
 \boxed{\qquad
   \exists\, P,\chi\ne1,\ d_\chi(P)<3
   \quad\Longrightarrow\quad
    \exists\,P_i\to P_*\in K,\ \chi_i,\chi_*\ne1,\quad
                 d_{\chi_i}(P_i)\uparrow3=d_{\chi_*}(P_*).
       \qquad}                                                       \tag{2}
$$
即使近点与极限的特征标不能一一对应，(2) 也成立。特别，若全轴均无非磁三次正底，则各聚点的非磁物理能量均严格高于三，因而可用[实际根势高矩](bounded.md#结论)及[同参场距离](near.md)。并未对各非磁荷的三次激发另外作假设。

思路来自[互斥小盒](../pairball/wall.md#互斥与振幅比)和[真实低层的磁图](../extended/lowgraph.md#选取有界的磁列)。在各格长都允许任意有界的内测，只规定一阶费用和它在一张远镜上偏离所有固定高度测量的距离。到更晚的格长重新归一时，先把许多相隔的小盒相加，再在给定大壁以前截幅。只要大镜看到的是底能 $d<3$，新高度便只需旧高度的 $O(R^{d-3})$ 倍。比例 $R$ 允许在取得近下确界的极限之后选定，既不需要逐段联络特征标，也不把有限高度图作用到一个无界的归一高次幂。

## 正底能的极限

若 $P_i\to P$ 且 $d_{\chi_i}(P_i)\to d<\infty$，则 $d$ 是 $P$ 的某个非磁正底能。确实取各荷的[正单位底态](../fixed/cone.md#径向热步与单重底层) $v_i$。由[完整物理谱的跨场识别 (1)](../copy/physical.md#结论)，沿任一外超滤，$[v_i]=v$ 属于 $\mathcal K_P$，为能量 $d$ 的单位向量。它正交于全部固定磁准备，因而正交于 $\mathcal H_P$。它仍非负，因为在[共同的原格面超积](../cofinal/family.md#一个共同的嵌入)上可以逐行用非负的面代表，且[真面非负锥](../cofinal/polar.md#实正锥与乘法)在内外两次识别都给物理正锥。各荷投影是互不相交的角集合指标。在 $v$ 非零的任一荷上，$v$ 与该荷的严格正底态有严格正的内积。正交性迫使底能就是 $d$。故只须证 (1) 排除全部非磁低荷，(2) 的等号随后由紧性得到。

## 一张固定的原格镜

取正整数格长 $s$，单位盒为 $Q_s$，其边界记为 $S_s$。$p$ 为全格零场自由态，$\pi_s$ 为 $Q_{4s}$ 的自由态。令 $P_s$ 表给定真壁 $S_s$ 的内核预测，$m_s(Y)=E_{\pi_s}|P_s Y|$。记 $\psi_l(Y)$ 为把内测 $Y$ 的中心平移到第三坐标 $-l$ 后给定零面的预测，取实读数。对支在 $Q_s$ 的 $Y$，$l>s$ 时有 $\psi_l(P_sY)=\psi_l(Y)$。

固定充分大的共同整数 $\rho$。在任何 $s_i\to\infty$ 的磁收敛列，若 $\limsup m_{s_i}(Y_i)\le1$，按[整面纯化](../pairball/purify.md#结论)及[径向展开 (2)](../pairball/radial.md#结论)，沿任一相应超滤有
$$
 \begin{aligned}
       x(Y)&=x_\rho(Y)\in\mathcal K_P,\qquad \|x(Y)\|\le C,\\
       [\psi_{\lfloor h s_i\rfloor}(Y_i)]&=
               L_{2h}e^{-C_{\rm p}}(\rho/h)^{D_P}x(Y)
                         =:\eta_h(Y)\qquad(h\ge\rho).
 \end{aligned}                                                       \tag{3}
$$
$L_r$ 为物理伸缩，$C_{\rm p}$ 为反演后的时间生成元，两个算子均保荷。$\rho$ 可加大以适用[径向正锥](../pairball/shell.md#结论)。若各 $Y_i$ 有共同有限高度，则 $x(Y)\in\mathcal H_P$。事实上任一远镜预测的高度仍有界，按[任意聚点上的整面稀有余量](../armmotion/subsequence.md)及[正交余量式 (5)](../hitting/margin.md#正交余量只能落在整面稀有事件上)，它在 $\mathcal K_P$ 内无非磁分量，再在 (3) 用热步单射。

设 (1) 成立，可缩小 $\delta$ 至小于一。取
$$
                        \alpha=3-\delta/2 .
$$
有全局常数 $A,C_1$，使每份 (3) 的磁分量在 $[0,\alpha]$ 上都可由同一个格长的实测列 $Z_i$ 准确配出，
$$
      \operatorname{supp} Z_i\subset Q_{s_i},\qquad
      \|Z_i\|_\infty\le A,\qquad
      \mathbf1_{[0,\alpha]}(D_P)\operatorname{pr}_{\rm mag}
                              x(Y-Z)=0,\qquad \|x(Y-Z)\|\le C_1.
                                                                    \tag{4}
$$
支持记号指所用角的位置。为说明一致性，对每个 $P$ 先在 $(\alpha,3)$ 内取离开磁谱的上端。按[有界磁内列](../copy/filter.md#磁模板对一份球面带的近似)，在该带上取满秩的内列，点可先换为固定小壁的预测，或直接用有界连续磁窗柱。后者也张满，因可在径向范数内逼近互离的磁词。它们在 (3) 中的向量是同一半径的磁径向列，由[外部配对 (1)](../copy/relay.md#自由壁和径向态)或直接用固定柱反射得到。在邻场，[三以下磁带稳定](../oddgain/band.md#低态不丢范数)给同一秩和投影 Gram 的连续性，故同组列有统一的右逆上盖。由 (3) 的范数上限，系数有共同界。以有限多个这样的邻域覆盖 $K$，取高度上盖 $A$，用 (3) 的线性上盖得 $C_1$。每列可以先在自己的极限中解系数再回原格使用。

对整数 $H\ge\rho$ 定义实际距离
$$
 D_s(Y)=
      \inf_{\operatorname{supp}Z\subset Q_s,\ \|Z\|_\infty\le A}
                       \|\psi_{Hs}(Y-Z)\|_{L^2(p)} .                \tag{5}
$$
此处仅限实读数。若 $Y$ 满足 (3) 且 $x(Y)$ 在全部非磁 $[0,3)$ 层为零，则由 (4)
$$
              \lim_{\mathscr U} D_{s_i}(Y_i)
                         \le C_1(\rho/H)^\alpha .                   \tag{6}
$$
反过来，对任何有共同 $m_s$ 上盖的 $Y$，即使上盖超过一，也有
$$
               \lim_{\mathscr U} D_{s_i}(Y_i)
                          \ge\|\operatorname{pr}_{\rm x}\eta_H(Y)\|.
                                                                    \tag{7}
$$
这里 $\operatorname{pr}_{\rm x}$ 为全部非磁投影。取 (5) 逐格近最优列即可，因为任一这样的有界列的镜向量都落在磁空间。下文在 $R s_i$ 上用 (7) 时也可仍在 $s_i$ 单位下读同一张镜，$R$ 固定，$Q_{R s_i}$ 的共同高度读数在此张镜仍无非磁分量。

## 多个平移先截幅再预测

先证一次高度下降。设 $s_i\to\infty$，$Y_i$ 为 $S_{s_i}$ 上的实读数，
$$
        m_{s_i}(Y_i)\le1,\qquad
        M_i=\|Y_i\|_\infty\to\infty,\qquad
        \mathbf1_{[0,3)}(D_P)\operatorname{pr}_{\rm x}x(Y)\ne0 .
                                                                    \tag{8}
$$
则有 $c_0>0$ 只依赖原格共同常数，满足对任意充分大的固定 $H$ 及任意 $L>1$，可以选一个固定大整数 $R$，在超滤大集合上于 $S_{R s_i}$ 做出实读数 $W_i$，有
$$
 \boxed{\quad
      m_{R s_i}(W_i)\le1,\qquad
      \|W_i\|_\infty\le M_i/L,\qquad
                       D_{R s_i}(W_i)\ge c_0 H^{-(3-\delta)} .
         \quad}                                                       \tag{9}
$$
$R$ 可依赖整份极限，不用预先统一。$H$ 的充分大门槛可统一。

先把 $Y_i$ 换成 $|Y_i|$。由[正锥 (1)](../pairball/shell.md#结论)作用到 $|Y_i|\pm Y_i$，有
$$
                              x(|Y|)\ge |x(Y)| .
$$
因此 (8) 所见的至少一份非磁荷在 $x(|Y|)$ 上有非零的正底系数。在 $x(|Y|)$ 有质量的全部非磁荷中取最低底能 $d$，则 $d\le3-\delta$。用 (4) 为 $|Y_i|$ 选择 $Z_i$。可以把 $Z_i$ 投到 $S_{s_i}$，所用镜不变。记 $U_i=|Y_i|-P_{s_i}Z_i$，有
$$
 \begin{aligned}
    \|U_i\|_\infty&\le M_i+A,\qquad E_{\pi_{s_i}}|U_i|\le1+A,\\
           x(U)&=\rho^{-d}v+y,\qquad
                 D_Pv=dv,\qquad
             a:=\|v\|>0,\qquad y=\mathbf1_{[d+\gamma,\infty)}(D_P)y .
 \end{aligned}                                                       \tag{10}
$$
$v$ 是若干个非磁正底的和，$\gamma\in(0,1)$ 由当前场的离散谱选取。确实正向量在每个有质量的荷上必与该荷的严格正底有正内积。去磁采用 (4)，不要求原始 $Y_i$ 的非零分量在其荷内就是底层。

对任意大固定整数 $R$，先在原格的小份母壁估计
$$
       \limsup_{\mathscr U} m_{\lfloor R s_i/8\rfloor}(U_i)
                          \le C_2 a R^{-d}+ C_{P,Y} R^{-d-\gamma}.
                                                                    \tag{11}
$$
确实在镜距 $h\ge\rho$ 的 (3) 给出 $a h^{-d}+\|y\|(\rho/h)^{d+\gamma}$ 上界，再用[单镜任意幂传递 (11)](../screen/crossbox.md#任意幂的传递)，取幂六，从半宽 $\rho s_i$ 开始。该处初始壁一阶一致有界，只贡献 $O(R^{-6})$。选取达到最大值的镜距时，可在 $[2\rho,R/8]$ 先沿超滤取镜距比的极限，用正热步单调性及固定距离的 (3) 即可。$d<3$ 给首项的 $C_2$ 为统一常数。

固定很小的 $\zeta>0$。在 $Q_{\zeta R}$ 内排 $n\ge c_\zeta R^3$ 个整数中心 $z_j$，两两距离至少 $32$，记 $U_{ij}=\theta_{s_i z_j} U_i$，$\theta$ 表原格平移。将 $S_{R s_i}$ 外的任一测试留在外部，各 $U_{ij}$ 分别先在自身中心半宽 $\lfloor R s_i/8\rfloor$ 的小壁预测，再投到大壁，等式由塔式给出。在 $\pi_{R s_i}$ 中用大壁条件收缩，再切出小壁的四倍盒，得
$$
    \limsup_{\mathscr U}
        m_{R s_i}\!\left(\frac1n\sum_j U_{ij}\right)
                                 \le C_3 a R^{-d}+C'_{P,Y}R^{-d-\gamma},
                                                                    \tag{12}
$$
其中 $C_3$ 统一。选 $R$ 足够大使右端至多 $2 C_3 a R^{-d}$。

写 $T_i=\sum_j U_{ij}$。在预测前把它截到 $[-2(M_i+A),2(M_i+A)]$，得 $\widehat T_i$。在截幅处 $B=\sum_j|U_{ij}|>2(M_i+A)$，则
$$
              \sum_{j\ne k}|U_{ij} U_{ik}|
                        \ge B(B-M_i-A)\ge (M_i+A) B .
$$
对每对不同的盒用[两盒同时删边](../transmission/finite.md#一份真场上的多盒)，在 $\pi_{R s_i}$ 中
$$
    E|U_{ij} U_{ik}|\le C(1+A)^2,\qquad
    E|\widehat T_i-T_i|\le C n^2(1+A)^2/(M_i+A)=o(1) .             \tag{13}
$$
先固定 $R$ 后 $M_i$ 才趋于无穷。故以 $\widehat T_i$ 代替 $T_i$ 对 (12) 无影响，对外镜也无影响，后一项由[整面反射上盖 (1)](../pairball/purify.md#结论)给出。取统一的 $C_4>4 C_3$，令
$$
                      W_i=\frac{R^d}{C_4 a\,n} P_{R s_i}\widehat T_i .
                                                                    \tag{14}
$$
(12)–(13) 给 $\limsup_{\mathscr U}m_{R s_i}(W_i)<1$。上确界至多
$$
                      \frac{2 R^{d-3}}{C_4 a c_\zeta}(M_i+A).
$$
再加大 $R$ 后得到 (9) 前两式。不能先对 $\sum_j U_{ij}$ 按项取上确界，那样会失去 $n$。

## 大镜的检测强度

核对 (9) 末式。仍用 $s_i$ 作单位，在镜距 $h=H R$ 上读各 $U_{ij}$。小盒置于 $z_j$ 时，实际镜向量的极限为
$$
       U_{\rm sp}((z_j)_\perp)\,\eta_{h-(z_j)_3}(U)
$$
其中 $U_{\rm sp}$ 是沿镜面的平移。这里使用[原格平移的实现在有限物理能量上](../cofinal/family.md#一个共同的嵌入)，垂直位移只改镜距。由 (3)、(10)，$\eta_h(U)$ 等于
$$
          h^{-d}L_{2h}e^{-C_{\rm p}}v+\mathcal E_h,\qquad
              \|\mathcal E_h\|\le C_{P,Y} h^{-d-\gamma}.
$$
第一项属于非磁空间，范数为 $(2h)^{-d}a$，因为每个正底为初级标量，按[点的热向量](../pairball/wall.md#移动一个端点)亦可写为 $(2h)^{-d}L_h v$。各位移造成的变化有统一上盖
$$
  \left\| U_{\rm sp}(z_\perp)\eta_{h-z_3}(U)-\eta_h(U)\right\|
           \le C\frac{|z|}{h}
                     \left(a h^{-d}+C_{P,Y}h^{-d-\gamma}\right)
                        \qquad(|z|\le h/4).
                                                                    \tag{15}
$$
事实上两份镜向量都从 $\eta_{h/2}(U)$ 经时间至少 $h/4$ 的热步取得。物理正谱使空间动量各分量受时间能量上盖，故平移和热距的导数均至多 $C/h$ 乘 $\|\eta_{h/2}(U)\|$。这也可在原格过极限时先留一段正热距再作上述变化。

取 $\zeta$ 足够小，使 (15) 中第一项至多 $(2h)^{-d}a/4$，$R$ 足够大使全部余项也至多 $(2h)^{-d}a/4$。平均后非磁投影范数至少为 $(2h)^{-d}a/2$。给定 $S_{R s_i}$ 不改外镜。故用 (7)、(13)、(14)，
$$
          \lim_{\mathscr U}D_{R s_i}(W_i)
                         \ge (2H)^{-d}/(2 C_4).
$$
可取 $c_0=1/(32 C_4)$。这证完 (9)。只用到了最后一张大镜的非磁投影，不要求小盒的正底标签逐格可辨。

## 在所有更晚的格长取下确界

反设有一枚非磁底能 $d_*<3$，在聚点 $P_0$ 上取它的[非负原格切口](../fixed/bright.md#各个物理荷的真壁读数)，用自身的单位壁 $S_s$ 预测。取格距极限再缩窄制备后，该输入的 $m_s$ 有统一上盖，依赖 $P_0$ 和荷。镜向量趋于正底点的热向量，其范数为 $(2H)^{-d_*}$，完全在非磁部分。这里始终先固定 $H$，用[热板极限](../fixed/board.md#任意有限能级的插入)即可。乘一个只依赖 $P_0$ 和荷的正常数使 $m_s\le1$ 留有余量。由 (7)，对每个固定充分大的 $H$，在任意晚处都存在单格有限高度的 $S_s$ 读数 $Y$ 使
$$
                    m_s(Y)\le1,\qquad
                         D_s(Y)\ge c_* H^{-(3-\delta)}
                                                                    \tag{16}
$$
其中 $c_*>0$ 不依赖 $H$。此处可以先令制备足够窄使非磁投影误差小于主项一半，再选格长。原格切口逐格有界，或者先在每个格长以 $m_s$ 任意小代价截幅，故确有有限高度候选。

现在固定 $\epsilon=\tfrac12\min(c_0,c_*) H^{-(3-\delta)}$，取整数 $H$ 足够大，使得
$$
                          C_1(\rho/H)^\alpha<\epsilon .
$$
以下 $A,H,\epsilon$ 均不随格长变化。对 $N\ge1$ 令
$$
         \mathfrak h(N)=
           \inf\left\{\|Y\|_\infty:\quad s\ge N,\quad Y=Y(S_s)
                   \text{ 实且有界},\quad
                   m_s(Y)\le1,\quad D_s(Y)\ge\epsilon\right\}.
$$
由 (16) 为有限数，且 $\mathfrak h(N)\ge\epsilon$。它随 $N$ 趋于无穷。否则取一列一致有界的候选，磁极限属于 $K$，(3) 全在磁部分，与 (6) 矛盾。

选 $N_i\to\infty$ 及对应候选 $s_i,Y_i$ 使 $\|Y_i\|_\infty\le2\mathfrak h(N_i)$。取磁收敛子列和超滤。由 (6)，(8) 必成立。取 $L=4$ 用 (9)，得更晚格长 $R s_i\ge N_i$ 的候选，且高度至多为 $\mathfrak h(N_i)/2$，与定义矛盾。这证明 (1) 排除全部非磁低荷及 (2)。

这里取下确界的时刻无需靠近原来的 $P_0$。只要求整个紧聚点集上有 (1)。若从三以下逼近三的底能确实出现，(6) 和 (9) 的幂次不能直接留出所用余量。底能恰为三的单一固定场也没有 (14) 的严格降幅。
