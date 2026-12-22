# 用一根有色长边拼接任意条普通桥

**研究推导，待复核。** 取[一条普通桥后的全部磁轴](../../saturation/all.md)的磁高斯假设，$N\ge2$，实色 $X=\sqrt2 s$。只用有限个紧支光滑磁窗上的联合磁矩高斯极限，及[单窗磁指数界](../../amplitude/tilt.md#一根外腿的高阶相对估计)给出的近零磁平方指数一致可积性。允许原图先加有限多根充分小的各色相同的非负长边，$G$ 表当前的极限磁协方差。下文的一根**单色**长边仅作证明工具。

## 结论

给任意固定 $k$ 对非负端窗 $P=((g_i,h_i))_{i=1}^k$，读完这 $k$ 条指定的[普通桥](../../traceaxis/active.md#普通链的绝对时间)，未归一测度记作 $d\Pi_P$，共用一份时间表。末图半径平方为 $q$，在其上读全部实际磁窗 $Y$。则对任意 $N$ 个实磁窗组成的源 $F=(F_1,\ldots,F_N)$，
$$
   \boxed{\qquad
        I_P(F):=\int\langle e^{Y(F)}\rangle_q\,d\Pi_P
           \longrightarrow e^{\frac12\sum_j G(F_j,F_j)}
                                  \prod_{i=1}^k G(g_i,h_i).
         \qquad}                                                     \tag{1}
$$
也有全部固定阶磁矩收敛。这里没有对指定配对求和。于是[无标记条件](../product.md) $\mathsf P_m$ 对所有固定 $m$ 成立。在 W、可积纪录、$K_0=0$、$N\ge3$ 下可用该文的所有阶结论，在牛顿平台上再接[实际轨迹](../path.md)。

关键是把一次协方差比较的取等用在**一条桥的每种拼接方式**上。给定已拼接的 $k$ 段，沿下一段读回原来那个逐槽交换不变的双线性型。这个型在剩余张量上已近乎取等，因而可反向用一个定心二阶矩上控第 $k+1$ 段。整个论证中没有为每份末图另选一次自适应泛函。

## 反向二阶界

先取 $F_j\ge0$，$0\le f\le F_1$，且 $g_i,h_i\le C f$。对任意实 $b$ 有
$$
   \limsup_R\left\{I_{P+(f,f)}(F)
       -\int\left\langle (Y^1(f)-b)^2e^{Y(F)}\right\rangle_q\,d\Pi_P
                 \right\}\le0 .                                     \tag{2}
$$
这里 $P+(f,f)$ 表在 $P$ 后再指定一条端窗均为 $f$ 的普通桥。先说明 (2) 如何给 (1)。

对整类允许的小改边图按 $k$ 归纳。$k=0$ 是假设，$k=1$ 已由[单桥饱和](../../saturation/all.md)给出。设 (1) 对 $k\ge1$ 条及其磁矩成立。取 $b=G(f,F_1)$，(2) 给 $k+1$ 条式子的上界。另一方面当 $P$ 的所有端也都是 $f$ 时，极限取等。这只用[各色相同的长边一次微分](induction.md#长边的一次微分)，在该文 (4) 取 $p=N$，全部端及两枚新端同为 $f$，即 $2kD=0$。这一步确实在整类图上归纳，故能对改边系数求导。

对 $P$ 中的每个端窗 $l$，写 $C f=l+(C f-l)$。在这 $2^{2k}$ 项里每一项都满足同一个上界，按多线性相加后恰好取等，故逐项取等。这就给出 $P+(f,f)$ 的 (1)。给任意非负端窗 $f$，先加一小份覆盖所有端的非负大窗，使 $g_i,h_i\le C f$。对第一轴和其余轴的源用[磁源解析界](induction.md#微分与格距极限)解除非负与覆盖限制，例如给各轴加同一个足够大的非负窗的 $t$ 倍，在 $t\ge1$ 上已得等式，再传到 $t=0$。小份覆盖窗的系数可按二次多项式撤去，最后对 $(f,f)$ 极化即得任意新端对。磁矩收敛由同一解析界得到。

下面证明 (2)，只需 $k\ge1$，不使用该 $k$ 的归纳假设。

## 半径正则化和一根单色长边

在当前格点图另加 $\delta X^1(f)^2/2$，包括对角，$\delta>0$ 固定充分小。仍加实场 $X(F)$。记 $e$ 为第一实轴，$J$ 为当前图的普通铁磁耦合，作用为 $\sum_{i<j}J_{ij}s_i\cdot s_j$。按[实向量 Wick 比较](../../../continuity/real-wick.md#由实高斯回到球面)，暂用 $x_i=R_i s_i$ 代替 $s_i$，半径平方的初始分布为 $\operatorname{Gamma}(m+N/2,m)$，第二参数是率。以下先对固定格点图送整数 $m\to\infty$，再送格距趋零，最后撤去 $\delta$。设置
$$
   C=(mI-J/2)^{-1},\qquad v=Cf,\quad
   d=1-\delta f^\top C f,\quad \eta=\delta/d,\quad
   V=C+\eta vv^\top=(C^{-1}-\delta ff^\top)^{-1}.
$$
$m$ 足够大时 $C$ 及其正平方根逐项非负，$d>0$，且固定图上 $d\to1$。完成平方，令
$$
  \mathcal C=C\otimes I_N+\eta vv^\top\otimes ee^\top,\quad
  a=\mathcal C F/\sqrt2,\quad E(F)=F^\top\mathcal C F/2 .
$$
每点取 $m$ 个槽，槽集为 $I$，把点下标拉回到槽时不另写投影。对 $T\subset I$ 记
$$
   H_T=\mathbb E\prod_{i\in T}|Z_i+a_i|^2,\qquad
            Z\sim\mathcal N(0,\mathcal C/2),\qquad H=H_I .
$$
同一点的各槽共用一个高斯变量。$T$ 表**剩余**槽。配分为 $c_m e^{E(F)}H$，$c_m$ 不依赖 $F$。沿 $F_1\mapsto F_1+t f$ 的微分记为撇，故 $a'_i=(Vf)_i e/\sqrt2=v_i e/(\sqrt2 d)$。

对一条走互异槽的有向路 $\sigma$，至少一个槽，令
$$
          w(\sigma)=(Vf)_{\rm 起}(Vf)_{\rm 终}
                                    \prod_{ij\in\sigma} V_{ij}.
$$
允许单槽路。将每条槽边再标成基础边 $C_{ij}$ 或拼接边 $\eta v_i v_j$，$w$ 中对应因子随标记而定。若槽边均为基础边，两端因子改用 $(Cg)_{\rm 起},(Ch)_{\rm 终}$，记所得权为 $w^0_{gh}(\sigma)$。

### 槽路的物理读法

原图加单色长边和场以后，两枚第一色腿彼此接合、不接场、可以走新长边的归一权为
$$
      A(f,f)=f^\top V f+\frac1H\sum_\sigma
                            w(\sigma)H_{I\setminus\sigma}.            \tag{3}
$$
$A(g,h)$ 的两端改用 $g,h$。若指定若干条都**不走新长边**的路，则改用 $w^0_{gh}$，各路使用的槽互异，剩余槽只给一份 $H_T$。每条还可不经任何槽，其因子为 $g^\top C h$。这些式子由[标记路的平方自由取系数](../../../continuity/real-wick.md#由实高斯回到球面)直接得到。具体地，给各槽放形式变量 $t_i$，记 $D$ 为每点所带变量之和的对角阵。无标记部分用原来的全色高斯积分，允许新长边的指定路附加 $g^\top(V^{-1}-D)^{-1}h$，只走基础边的指定路附加 $g^\top(C^{-1}-D)^{-1}h$。每对各乘一因子，统一取 $\prod_{i\in I}t_i$ 系数。实腿 $\sqrt2$ 已抵消高斯协方差中的 $1/2$。新长边的对角是合法的第一色二次插入，在第一种指定路上可经过，在第二种上不可经过。真空部分仍按 $\mathcal C$ 计算，没有引入额外的闭圈。

当 $m\to\infty$ 时，不经槽的直项消失，因为 $C,V\to0$ 且其它固定条路的归一权有界。固定图上的带路积分、配分和任意固定阶源微分都传到单位球面。可用所引文的半径支配，增加有限个磁腿只增加固定阶多项式。特别记
$$
   W_P(\Gamma)=\prod_{\ell=1}^k w^0_{g_\ell h_\ell}(\gamma_\ell),
   \qquad T=I\setminus\bigcup_{\ell=1}^k\gamma_\ell ,
$$
$\Gamma$ 遍历有序的 $k$ 条互不交槽路，全用基础边。则
$$
  c_m e^{E(F)}\sum_\Gamma W_P(\Gamma) H_T
       \ \xrightarrow[m\to\infty]{}\
   Z_{\rm old}\int
     \left\langle e^{Y(F)+\delta Y^1(f)^2/2}\right\rangle_q d\Pi_P ,
                                                                    \tag{4}
$$
$Z_{\rm old}$ 是未加单色长边、未加场的单位球面配分。因为指定路不能用新增作用，给定它们后全部新增作用都读于末图。固定 $\delta$ 充分小时，(4) 除去 $Z_{\rm old}$ 以及它的任意固定阶源导数在格距极限前一致有界。将所有外端与源腿取同一色，放开配对，上界即为带小磁平方指数的原图磁矩，见[长边微分的支配](induction.md#微分与格距极限)。这同样允许最后以一致 $O(\delta)$ 代价撤去新增作用。

### 一条槽路的饱和

在正则化图上有
$$
     A(g,h)\ge\operatorname{Cov}_{F,\delta}(X^1(g),X^1(h)),
       \qquad A(g,F_1)=\langle X^1(g)\rangle_{F,\delta}
                                  \quad(g,h\ge0).
$$
第一式是[实向量 Wick 比较 (2)](../../../continuity/real-wick.md#一个相位)在 $\mathcal C$ 上的应用，标量比较核为 $V$，具体分解见下节。第二式按唯一一根外腿接到第一色源腿。新长边只接第一色，在这根轴上和标量边相同。故
$$
  0\le A(f,f)-\operatorname{Var}_{F,\delta}(X^1(f))
     \le\langle X^1(f)\rangle_{F,\delta}
                 -\operatorname{Cov}_{F,\delta}(X^1(f),X^1(F_1))
      =o(1).                                                        \tag{5}
$$
用到了 $F_1\ge f$。下文 $o(1)$ 指固定 $\delta$ 先送 $m$ 再送格距的迭代上极限。最右端趋零是因为零场极限乘 $\exp(\delta X^1(f)^2/2)$ 仍是中心高斯，再加实源后均值就是新协方差作用在源上。这里不需要把新图归入各色相同的归纳族。

## 同一份自适应 Wick 泛函

用[张量 Wick 泛函 (4)、逐槽交换型 (7) 及匹配展开 (8)](../../../dimer-hit/color-wick.md)。将 $\mathcal C$ 的实平方根因子取为基础列 $C^{1/2}_{i\ell} I_N$ 加一列 $\sqrt\eta\,v_i ee^\top$。相应标量因子为 $C^{1/2}_{i\ell}$ 和 $\sqrt\eta\,v_i$，标量核恰为 $V$。独立变量的实高斯归一均为 $1/\sqrt2$。在全部槽上，以 $a'$ 为微分方向，选一次该文的随机泛函 $\lambda$ 和双线性型 $B$。对每个剩余槽集 $T$ 记
$$
   P_T=\lambda(\mathcal W p_T),\quad U_T=\lambda(\mathcal W p'_T),
            \quad W_T=\lambda(\mathcal W p''_T).
$$
这里 $p_T$ 是 $T$ 上各槽平移高斯向量的张量积多项式，$\mathcal W$ 是该文用来恢复实高斯同侧配对的算子。所有内积第一项共轭。于是
$$
 \begin{aligned}
  \mathbb E_\lambda\|P_T\|^2&=H_T,\quad
  2\mathbb E_\lambda\operatorname{Re}\langle P_T,U_T\rangle=H'_T,\\
  2\mathbb E_\lambda(\|U_T\|^2+\operatorname{Re}\langle P_T,W_T\rangle)&=H''_T,\\
  2\mathbb E_\lambda\operatorname{Re}
      \{B(P_I,W_I)-B(U_I,U_I)\}&= H(\log H)'' .                     \tag{6}
 \end{aligned}
$$
前两行只是高斯内积等距和极化。最后一行只要求在**全槽**成立。$B$ 是对称复双线性型，范数至多一，在两份张量间逐槽交换不变。可按所引文逐槽对角化时将特征值排序、在各特征空间按固定坐标投影作 Gram–Schmidt，选成可测。

匹配展开中，每条基础边的张量除以 $C_{ij}$ 后 Hilbert–Schmidt 范数至多一。拼接边的张量除以 $\eta v_i v_j$ 后恰为
$$
                 z\,e\otimes e,\qquad
          z=(1+e^\top\Omega_* e)/2,\qquad |1-z|^2\le1-|z|^2 .
                                                                    \tag{7}
$$
$\Omega_*$ 是新增独立高斯列的对称收缩，故 $|2z-1|\le1$。所有拼接边用**同一个** $z$。零权边略去。

将两份匹配叠加，标记不相连的项按整个分量逐槽交换而抵消。对每条已分辨拼接边的交替路 $\sigma$，把外端的单位向量 $e$ 和边的归一张量按所属匹配分给两份，所得张量记为 $L_\sigma,R_\sigma$，各自范数至多一。拼接边的 $z$ 此时还在里面。写 $\epsilon_\sigma=(-1)^{|\sigma|}$，$|\sigma|$ 是槽数。奇数条边来自 $B(P_I,W_I)$，偶数条边来自 $-B(U_I,U_I)$，包括单槽。端点两个 $1/\sqrt2$ 与 (6) 的系数二相消。因而令 $T'=I\setminus\sigma$，
$$
   D_\sigma=\|P_{T'}\|^2-\epsilon_\sigma\operatorname{Re}
          B(L_\sigma\otimes P_{T'},R_\sigma\otimes P_{T'})\ge0 ,
   \qquad
   \frac1H\mathbb E_\lambda\sum_\sigma w(\sigma)D_\sigma=o(1).
                                                                    \tag{8}
$$
事实上最后一项恰是 (5) 左边，直项 $f^\top V f=E''$ 消去。这里每条路先分辨边的两种来源，再逐项使用张量范数界。因此对任意一批分辨过的路也可用 (8)，无需在改边系数上微分。

## 两次拼接

对前述 $\Gamma$ 置 $W_f(\Gamma)=\prod_\ell w^0_{ff}(\gamma_\ell)$。记
$$
   B_\Gamma(A,D)=
       \Big(\prod_\ell\epsilon_{\gamma_\ell}\Big)
          B\left(\bigotimes_\ell L_{\gamma_\ell}\otimes A,\
                 \bigotimes_\ell R_{\gamma_\ell}\otimes D\right).
$$
槽按原位置放回。它在 $T$ 上仍是对称的、逐槽交换不变的双线性收缩。任一整段的左右分配可以互换，因为 $B$ 在这段的所有槽上交换不变。

第一，将 $\gamma_1,\ldots,\gamma_k$ 按序用 $k-1$ 条拼接边连成一条槽路。权为
$$
                  d^{-2}\eta^{k-1} W_f(\Gamma).
$$
所有基础段至少有一个槽，允许相邻两枚拼接边之间只隔一个槽。分辨边以后，切开全部拼接边即恢复有序的 $\Gamma$。标记 $e$ 在两段接合处正好变成拼接边的 $e\otimes e$，由逐段交换可配合长路的交替着色。长路的符号等于各段符号之积，因为槽数相加。故 (8) 在这批路上给
$$
    \frac1H\mathbb E_\lambda\sum_\Gamma W_f(\Gamma)
      [\|P_T\|^2-\operatorname{Re}\{z^{k-1}B_\Gamma(P_T,P_T)\}]
                  =o(1).
$$
固定 $\delta>0$ 下 $\eta\to\delta$，所以已将公共因子除去。可以撤去 $z^{k-1}$。一般地对固定 $j\ge1$、$|b_*|\le a_*$，差 $a_*-\operatorname{Re}(z^j b_*)$ 至少为 $(1-|z|^j)a_*$，而
$$
       |1-z^j|^2\le j^2(1-|z|^2)\le 2j^2(1-|z|^j).
$$
按权重用 Cauchy 即可，因为对应的 $a_*$ 总和除以 $H$ 有界，由 (3)、(5) 对这些长路的非负上界可知。$j=0$ 无须处理。得到
$$
      D_\Gamma=\|P_T\|^2-\operatorname{Re}B_\Gamma(P_T,P_T)\ge0,\qquad
      \frac1H\mathbb E_\lambda\sum_\Gamma W_f(\Gamma)D_\Gamma=o(1).
                                                                    \tag{9}
$$

第二，在 $\Gamma$ 后再拼一条 $T$ 内的路 $\sigma$。这次 $\sigma$ 可在内部任意使用拼接边。长路权为 $\eta^k W_f(\Gamma)w(\sigma)$，因为 $w(\sigma)$ 已含 $d^{-2}$。切开长路的**前 $k$ 条**拼接边即唯一恢复 $\Gamma,\sigma$，故仍只取了 (8) 的一部分。只撤去这前 $k$ 条给的 $z^k$，不动 $\sigma$ 内的张量。再按 $T$ 上的两份匹配展开求和，得
$$
 \begin{aligned}
    &\frac1H \sum_\Gamma W_P(\Gamma)
                        \sum_{\sigma\subset T} w(\sigma)H_{T\setminus\sigma}\\
    &\qquad =
     \frac2H\mathbb E_\lambda\sum_\Gamma W_P(\Gamma)
        \operatorname{Re}\{ B_\Gamma(P_T,W_T)-B_\Gamma(U_T,U_T)\}
                              +o(1).                                \tag{10}
 \end{aligned}
$$
这里已把 $W_f$ 换成 $W_P$，因 $0\le W_P\le C^{2k}W_f$，(9) 也允许这样换。右端的路径展开只用 $B_\Gamma$ 的逐槽交换不变性，**不要求**它在 $T$ 上为那一对导数重新自适应。左端保留了所有可走新边的 $\sigma$，是为了使右端恰好出现原来平移方向的导数。

## 在剩余槽上反向估计

由 $B_\Gamma$ 的收缩性和 (9)，作为线性泛函有
$$
        \|B_\Gamma(P_T,\cdot)-\langle P_T,\cdot\rangle\|
                                                   \le\sqrt{2D_\Gamma}.
$$
在 $-B_\Gamma(U_T,U_T)$ 中先用 $U_T-a_0P_T$ 配方，$a_0$ 实，再用收缩性。对任意有界 $a_0$，逐样本得
$$
 \begin{aligned}
  2\operatorname{Re}\{B_\Gamma(P_T,W_T)-B_\Gamma(U_T,U_T)\}
   &\le 2\operatorname{Re}\langle P_T,W_T\rangle+2\|U_T\|^2\\
   &\quad-8a_0\operatorname{Re}\langle P_T,U_T\rangle
                                      +4a_0^2\|P_T\|^2\\
   &\quad+C_{a_0}\sqrt{D_\Gamma}(\|W_T\|+\|U_T\|).
 \end{aligned}                                                       \tag{11}
$$
具体地，负项写为 $-B_\Gamma(U_T-a_0P_T,U_T-a_0P_T)-2a_0 B_\Gamma(P_T,U_T)+a_0^2B_\Gamma(P_T,P_T)$。首项实部至多为范数平方，末项实部至多为 $a_0^2\|P_T\|^2$。

最后一行按 (10) 的权重求和趋零。为说明这一点，等距性给 $\mathbb E_\lambda\|U_T\|^2$ 和 $\mathbb E_\lambda\|W_T\|^2$ 分别是高斯内积中两份多项式各微分一次和各微分两次的项。所有实高斯协方差、平移 $a$ 与 $a'$ 在标准实色基下逐项非负。因此展开两份高斯多项式后，这两项分别至多为 $H''_T$ 和 $H^{(4)}_T$，没有对随机 $\lambda$ 的高次矩作一致要求。再乘 $c_m e^{E(F)}$ 时，其余微分落在指数上的项也非负。(4) 的导数界和原配分比的有界性给
$$
        \frac1H\mathbb E_\lambda\sum_\Gamma W_P(\Gamma)
                            (\|U_T\|^2+\|W_T\|^2)=O(1).
$$
故由 (9) 和 Cauchy 得所需误差。

在 (11) 取 $2a_0=b-E'$，固定图送 $m\to\infty$ 时 $E'\to0$。由 (6) 前两行，(10) 右端至多为
$$
     \frac1H\sum_\Gamma W_P(\Gamma)
        \big(H''_T-4a_0H'_T+4a_0^2H_T\big)+o(1).
$$
其中
$$
  e^{E(F)}\big(H''_T-4a_0H'_T+4a_0^2H_T\big)
     =\big[(\partial_t-b)^2-E''\big]
                   (e^{E(F+tfe)}H_T(F+tfe))\big|_{t=0}.
$$
舍去 $-E''\le0$ 给上界。另一方面，(10) 左端只留 $\sigma$ 全用基础边的项，并将其端因子 $Vf=v/d$ 缩至 $v$，就得到 $P+(f,f)$ 的基础槽路下界。将不等式乘回 $c_m e^{E(F)}H/Z_{\rm old}$，按 (4) 送 $m$ 再送格距，即得到 (2) 中两项都额外乘末图的 $\exp(\delta Y^1(f)^2/2)$ 的版本。最后送 $\delta\downarrow0$，由 (4) 后的一致支配得到 (2)。长路的 $\eta^{-k}$ 只在固定 $\delta>0$ 时使用，撤边时没有用到任何带格距的误差率。
