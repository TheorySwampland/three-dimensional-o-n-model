# 有小覆盖的路径可按磁单位接回

**原格条件推导，待复核。** 三维最近邻零场自由 XY 取 $\beta_\chi$，假设[非零全格距磁极限 W](../normalization.md)与[标准柱曲率界 H](../../os/vector/twist.md)。全格一色核记为 $G_\infty$，置
$$
 g_s=a_s^2=G_\infty(0,s e_1),\qquad
 b_s^2=E_\infty[z_0^2\bar z_{s e_1}^2],\qquad z_x=e^{\mathrm i\theta_x}.
$$
$a,b$ 正规变化的指数分别为 $-\Delta,-D_2$，$1/2<\Delta,\ 2\Delta<D_2<3/2$。取[小接线](../smoothing/pin.md)的 $1/2<\gamma\le\Delta$。

## 一次接触

令 $S$ 是一条已知的最近邻步列的支撑。假设在 $Q_s$ 中它有一段在某个坐标上跨越至少 $s$ 层。原图至少在 $Q_{Ls}$ 内完整，$L$ 为充分大的固定常数。在 $S$ 上允许任意振幅削弱 $0\le p_i\le1$，其它内点振幅为一，振幅同时计入读数、外场和边。纵向外场非负，在 $Q_{Ls}$ 内至多为 $\epsilon/(s^3a_s)$，$\epsilon>0$ 充分小。在这张图上取横向 FK 表，$\rho_i$ 是实际横向绝对值，$C_i$ 是包含它的簇。$F$ 是以 $5s e_1$ 为中心、半径 $s$ 的格盒的均匀概率。令
$$
  K=\lceil(\log(2+s))^q\rceil,\qquad
  t=\lfloor s/K\rfloor,\qquad q>1/(1-\Delta).
$$
将 $S\cap Q_{Ls}$ 覆盖以任意点集 $B$ 及任意多个半径 $h_j\ge1$ 的格盒。对任意固定 $1<\alpha<2\gamma$，只要
$$
          \frac{t}{s}\left[ |B| b_t+
                         \sum_j(h_j/t)^\alpha\right]\le \eta,       \tag{1}
$$
其中 $\eta>0$ 充分小，便有
$$
 \boxed{\qquad
    \sum_x F_x E\left[\rho_x\mathbf1_{\{C_x\text{ 碰到 }
            Q_{2s}\text{ 内的 }S\text{ 或其最近邻}\}}\right]
                              \ge c a_s .
 \qquad}                                                            \tag{2}
$$
只要求 $s$ 充分大。常数允许依赖 $q,\alpha$。特别可只要求 $|S\cap Q_{Ls}|\le c s/(t b_t)$，阈值为 $s^{D_2+o(1)}$。若只给半径 $h_j$ 的覆盖，$\sum_j (h_j/s)^\alpha\le \eta(t/s)^{\alpha-1}$ 即够。相对[局部稀疏步列](../arm/vicinity.md)，这里使用[分窗的接触增益](../arm/array.md)将移动检测位置的距离提高到只差一份对数幂。给定一次抽路后的余图时，可照[孔边末步](../smoothing/touch.md#给定一条已抽路径后的接通)将 (2) 的接触补到原路，允许路径在多个位置只剩零振幅。

## 线上的一组小窗

沿所给路段的指定投影，每隔 $10t$ 层选一枚中心，略去两端不足 $2t$ 的部分。每个中心在接下来沿路至首次离开半径 $t$ 的盒时能看到某个方向上的连续 $t$ 层，方向可随中心改变。各中心取半径 $t$ 的均匀体窗，以 $W$ 表它们的等权平均。中心数 $\asymp s/t$，集合 $W$ 的支撑与 $F$ 相隔 $\asymp s$。由投影位置及逐点上盖，对任意中心和 $1\le r\lesssim s$，
$$
     W(Q_r)\le C \omega(r),\qquad F(Q_r)\le C\omega(r),\qquad
     \omega(r)=\min(r/s,r^3/(s t^2)).                               \tag{3}
$$
这里和下文半径可按固定倍数变化。

设 $G_p$ 是当前图撤场后的横色二点，$K_{p,h}$ 是当前纵场下的横色二点。在 $F,W$ 的支撑上，先把外沿钉正，再用[磁化次可加性](../../lee/response.md)及盒内零场行和上界，有
$$
 m_i\le C a_{\lfloor Ls/2\rfloor}
              +C \epsilon(Ls)^3 g_{\lfloor Ls\rfloor}/(s^3 a_s).
$$
可先选 $L$ 再选 $\epsilon$，使其小于 $a_s$ 的任意预定正常数倍。由[横向核下界 (1)](../arm/vacuum.md#记号与抽路)，只需证明
$$
                            G_p(F,W)\ge c_0 g_s                      \tag{4}
$$
且 $c_0$ 与 $L$ 无关。事实上由 (4) 便有 $K_{p,h}(F,W)\ge c_0 g_s/2$。以上每座小盒的任一固定倍数的放大仍留在 $Q_{2s}$，故能用[分窗增益 (1)](../arm/array.md#一组局部窗)。其中 $K^{1-\Delta-\delta}$ 对 $\log^{1+\delta}(2+t)$ 发散，取 $\delta>0$ 充分小即得 (2)。

## 试探桥的两种损失

在全格零场中取从 $x$ 至 $y$ 的普通试探桥，$x,y$ 分别按 $F,W$ 取样。逐对由 $G_\infty(x,y)\asymp g_s$ 归一，写 $P_{xy}$ 为此概率，$E_{F,W}$ 表位置平均。出 $Q_{Ls}$ 的质量在 $g_s$ 单位下至多 $C g_{\lfloor Ls/2\rfloor}/g_s$，由[留在局部盒](../arm/vicinity.md#格点试探桥)。对于 $z\in B$，有
$$
     P_{xy}(\gamma'\ni z)\le C\big(b_{1\vee|x-z|}+b_{1\vee|y-z|}\big),
$$
见[普通单访及近端界](../arm/vicinity.md#格点试探桥)。由 (3)，
$$
             E_{F,W} P_{xy}(\gamma'\cap B\ne\varnothing)
                            \le C |B| (t/s)b_t .                    \tag{5}
$$
确实在 $t$ 以下按 $D_2<3$ 对二进半径求和，$t$ 至 $s$ 用 $D_2>1$，更远按正规变化直接用 $C b_s\le C(t/s)b_t$。

对覆盖盒需要在两端到它的距离很不同时仍保留小接线的幂。只在距离相近时逐盒估计，远处先将**整档事件**换一次终点。

## 一档内只换一次远端

固定 $x,y$，$D=|x-y|\asymp s$。对第 $j$ 盒记中心为 $z_j'$，按
$$
      r\le \max\{h_j,\min(|x-z_j'|,|y-z_j'|)\}<2r
$$
分二进档。令 $M_r=\sum_{j\text{ 本档}}(h_j/r)^{2\gamma}$。存在 $\kappa>0$ 使
$$
     P_{xy}\{\text{触及本档至少一盒}\}
                               \le C\min(1,M_r^\kappa).              \tag{6}
$$
不要求盒子互离。不妨设 $0<M_r<8^{-2\gamma}$，故 $h_j<r/8$。将本档分成两份，令 $u$ 为较近的端点，$v$ 为另一端，约定平局的分配。每次只处理其中一份。路可以反向，故可从 $u$ 出发。

先注意，在任意终点 $v'$ 满足它与 $u$ 到一座本档盒中心的距离均至少为 $r$、且 $|v'-u|\le 32 A^2 r$ 时，$A\ge2$，有
$$
                P_{uv'}\{\text{触及该盒}\}
                       \le C A^4 (h_j/r)^{2\gamma}.                 \tag{7}
$$
由[普通桥碰盒的硬钉上界](../winding/replace.md#实际触及)，未归一质量至多为将小盒硬钉后读两端的同号磁矩，继而由[同汇点次乘性](../../switch/visit/bridge.md#软二矩)用各端在同一硬钉图中的一荷之积上盖。每个端的均值至多 $C a_r (h_j/r)^\gamma$。事实上，先将小盒接为一个自由角，在小盒和普通端各自的半径 $r/4$ 处给真壳，两个端条件独立。小盒用[共同角比较](../wire.md#两张角表的共同转角)及小接线，普通端用[全正一臂](../crown.md)。半径取整或 $h_j\ge r/16$ 时只在普通端用一臂即可。除以 $G_\infty(u,v')\gtrsim A^{-4}g_r$ 得 (7)，这里由 $2\Delta<2$ 可用两次 $A^2$ 的距离幂。

当 $D\le32 A^2 r$ 时直接将 (7) 求和。否则，路先读至达到距 $u$ 为 $\lceil4Ar\rceil$ 的点。本份目标都在 $u+Q_{3r}$ 内，故迟返所能另增的概率至多 $C A^{-\eta_1}$，由[走远后返回 (1)](../amplitude/late.md)。在已读前缀的事件上，将终点换至距 $u$ 为 $\lfloor16 A^2r\rfloor$ 的一个点，变差代价为 $C A^{-\eta_2}$，由[前缀换端 (2)](../amplitude/fresh.md#真实前缀)。只在固定足够大的 $A$ 以上使用此步。换端后无须保留前缀限制，对本档全部目标用 (7)。合计
$$
               C\big[A^4 M_r+A^{-\eta_1}+A^{-\eta_2}\big].
$$
取 $A=C_1 M_r^{-1/8}$、$C_1$ 固定充分大，就得到 (6)。若先对每座盒各付换端误差，局部覆盖的指数会损失。

## 一维和三维计数的交界

不妨只保留碰到 $Q_{Ls}$ 的覆盖盒。(1) 保证 $h_j\le s$，所以档距至多 $C_L s$。固定 $r$，每个入档中心必须距两端中的一枚至多 $2r$。由 (3) 及 $h_j<2r$，
$$
 \begin{aligned}
       E_{F,W}M_r
          &\le C\omega(r)\sum_{h_j<2r}(h_j/r)^{2\gamma}\\
          &\le C\eta
             \begin{cases}
               (r/t)^{3-\alpha},&r\le t,\\
               (t/r)^{\alpha-1},&r\ge t .
             \end{cases}
 \end{aligned}                                                       \tag{8}
$$
末步仅用 $2\gamma>\alpha$ 和 (1)。将 (6) 的 $\kappa$ 取在 $(0,1)$，先用凹性再按档求和，所有覆盖盒的命中概率平均至多 $C\eta^\kappa$。由 (5) 一并舍去点集命中，再舍去出大盒的路，先固定 $L$ 充分大，再取 $\eta$ 充分小，全格仍有至少固定比例的平均质量留下。这些路在余图只会增重，因为路径及各次停留的位置未削弱，删弱其它边只增大余配分与初始配分的比。故有 (4)。

按 (1) 若只用一种半径 $h\le t$，条件给出的盒数上限为 $c(s/t)(t/h)^\alpha$。因此也能处理有自然厚度的细管。此处仍未处理任意一条穿越路径。特别，真实单份普通桥的[穿壳点数幂](../fractal/transit.md)为 $3-D_2>D_2$，只取点集费用并不能给一批典型路的 (1)。

## 只用局部覆盖

还有一种几何条件不需要 (1)。若能取 $1\le h\le\delta t$，用半径 $h$ 的一批盒覆盖 $S\cap Q_{Ls}$，并且对每只半径 $r\ge h$ 的盒，其内的覆盖盒中心至多有
$$
                       A(r/h)^\nu,\qquad \nu<2\gamma ,
$$
则 $\delta>0$ 只需依赖 $A,\nu$ 及固定几何取得充分小，也有 (2)。这允许总盒数达到 $(s/h)^\nu$ 量级。

事实上取 $0<\beta<1-\nu/3$，令 $r_*=h(t/h)^\beta$。在任一组成 $W$ 的 $t$ 窗内，其均匀点距任一覆盖盒中心小于 $4r_*$ 的概率至多
$$
                   C A(t/h)^\nu(r_*/t)^3 .
$$
这是对至多 $C A(t/h)^\nu$ 个近中心的并界，$F$ 端同样成立，因把分母中的 $t^3$ 换成 $s^3$ 后只多 $(s/t)^\nu$ 个中心。故可舍去这份一致小的概率。其余位置只用 $r\gtrsim r_*$ 的档，由局部覆盖得 $M_r\le C A(h/r)^{2\gamma-\nu}$。用 (6) 求和，总概率至多 $C A^\kappa(h/r_*)^{(2\gamma-\nu)\kappa}$，仍可任意小。由此同样得到 (4)。
