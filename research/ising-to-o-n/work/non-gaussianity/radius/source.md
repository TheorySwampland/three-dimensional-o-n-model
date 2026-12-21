# 弱外端的局部密度及停止以后的换端

**研究推导，待复核。** 继续使用[单列的准备 (1)](bound.md)及 W。现令完整盒倍率 $L=L_R\to\infty$。第一节的局部高次可积性也适用于足够大的固定完整倍率。取
$$
    \bar h=h(Q_R)/|Q_R|>0,\qquad h_R(z)=h_z/\bar h,\qquad
    d\nu_R=\frac1{N\bar h}\sum_{b}d\mu_{wb},\qquad B=b/R,\qquad
    \mathcal T_R=\frac1{m_R}\sum_x T_x\delta_{x/R}.
$$
终点及所测时间区均在任意固定紧集内。格点上带位置的密度按边长 $1/R$ 的胞作常值延拓。这里先处理外端响应的一致可积性，再要求磁极限的短距上界。

## 由时长反向控制外端权

对任意固定有界位置区 $D/R$ 和任一非负有界紧支窗 $k$，记
$$
      k_b=N^{-1}k(b/R),\quad
      D_x(k)=\frac{U_x(w,k)}{2 b_R\bar h},\qquad
      U_x(w,k)=\sum_b k_b U_x(w,b).
$$
存在 $\epsilon>0$，使 $h_R,D_x(k)$ 在局部 $L^{1+\epsilon}$ 一致有界。特别 $h_R$ 的每个弱聚点 $h$ 在紧集有正下界，均值归一化保留。

证明。取格点集 $A\subset D$。由[停后稀疏集 (1)](adaptive.md)在更大盒作零时刻停止，且令选择集为确定的 $A$，有
$$
       \frac1N\sum_{x\in A}D_x(k)
          \lesssim_k (|A|/N+1/R)^\gamma
          \lesssim_k (|A|/N)^{\gamma/3} .                           \tag{1}
$$
最后一式对非空集用 $N=R^3$，空集直接为零。

另一方向，逐点有
$$
       m_R h_x\lesssim
                    \sum_{z\in x+Q_R} U_x(w,z)
                               \qquad (x\in D).                     \tag{2}
$$
这是[固定标记点下界 (4)](../interiorbox/mark.md#在同一个点换腿)在一个给定尺度的证明。说清所需的局部性。在全格三个分离小窗取两端和标记点，均在 $Q_{R/4}$ 内，间隔和直径为 $R$ 的固定比例。由[有限桥三点 (1)](../../embedding/association/harmonic-bridge.md#结论)，三点和至少 $c R^9 b_R g_R$。只留路径在 $Q_{L_1 R}$ 内。用六面估计，出盒质量对每对端点至多 $C g_R/L_1$。用[近端平滑矩 (1)](../interiorbox/envelope.md)的二阶，在固定其中一个端点后将另一端和标记盒放入一座与固定端分离的胞。该胞可按最初三个窗的摆放取定，$m(CR)\lesssim_C m_R$。Cauchy 给出盒损失至多 $C R^9 b_R g_R/\sqrt{L_1}$，$L_1$ 充分大即可。未出盒项在删去外边后权不减。先在该自由盒选一个标记点，使两端的和至少 $c R^6 b_R g_R$，再平移自由盒令标记点成为 $x$。在原改图按 Ginibre 加回其它边可保留下界。最后用[同号三角](../../large-charge/collisionlimit.md#两条格点比较)
$$
              h_x U_x(i,j)\le F_{xi}U_x(w,j)+F_{xj}U_x(w,i)
$$
及 $F_{xi},F_{xj}\lesssim g_R$，即得 (2)。全程只在与 $R$ 成固定比例的内窗用二点下界。

若完整倍率要预先取为只依窗口几何的充分大固定值，(2) 的证明还可先缩小尺度。任取 $\rho<\rho'<3$，在二进 $u\le cR$ 上最大化 $u^{\rho'}b_u$。则 $u$ 在指数 $\rho'$ 下合格，常数独立于 $c$ 和原合格常数 $C_0$。由 $b_{cR}\ge b_R$、$b_u\le C_0(R/u)^\rho b_R$，有 $u\ge c'(c,\rho,\rho',C_0)R$，故 $m_u\gtrsim m_R$。这里 $c$ 取固定二进数。对这种统一合格的尺度先选前段的截断倍率 $L_1$，再取 $c$ 使 $L_1 c\le1$。把前段计算用在 $u$，所得左边 $m_u h_x$ 已足够。故固定倍率可先选取，结论中的比较常数仍允许依赖原合格性。

取 $k$ 在 $D+Q_R$ 的定标位置上为一，由 (2) 及 (1) 得 $h_R$ 同样的集合估计。对两个密度各自的高水平集，即得某个指数大于一的弱型界，再减小指数即为所需强型界。$h_R$ 在固定紧集上的正下界由[固定倍率 (2)](bound.md#固定倍率的准备)。此法没有对所有内半径假定外端权满足局部平均值不等式。

## 磁链及内窗

再要求沿共同聚点的磁极限 $G$ 满足
$$
                 G(t)\lesssim t^{-\sigma}\quad(0<t\le1),
                                \qquad \sigma<2 .                   \tag{3}
$$
在 $X_i/X_R\lesssim(i/R)^\delta$、$\delta>1$ 的列，由 $g_i\lesssim X_i/i^3$ 直接有 (3)。于是[宽指数磁链](../branch/range.md)适用，取该页的一荷核 $G$、二荷核 $K$ 及磁链系数 $\alpha>0$。特别 $K\le4\alpha^2 G^2$，且 $G$ 在分离紧集连续、正，原点附近可积。格点处仍使用 (1) 中对应的单列指数 $\rho$。

对普通内窗有
$$
    \frac{F_{xk}}{g_R}\longrightarrow(Gk)(x/R),\qquad
    \frac{U_x(k,l)}{2 b_R g_R}\longrightarrow
                          \alpha(Gk)(x/R)(Gl)(x/R).                  \tag{4}
$$
第一式在紧集一致，第二式以 $x$ 的格胞平均绝对误差理解。这里 $k,l$ 是非负光滑紧支窗。第一式由六面估计及[单列行和](bound.md#固定倍率的准备)，第二式由[改图的普通内桥证明 (3)](../interior/response.md#内部的普通腿及二荷腿)。具体地，全格分离三点极限由磁链给出。由全格时间矩极限及非负性，可按共同窗去除碰撞。固定阶的内桥时间矩用[允许标记与端点碰撞的完整分格](../branch/chain.md#实际时间的幂)。其证明在改图上也成立，因每格分离项的正荷型可按 Ginibre 放大到全格。改图与全格对留在完整大盒内的步列作比较，出盒部分按无标记质量和高矩消去。

第二式在固定窗上还有一致上界。两腿都在 $O(R)$ 内，按较短距 $d$ 和较长距 $t$ 分开，用[近腿 (1)](../../embedding/association/residence-power.md#结论)的
$C B(d)X_t/t^3$。这里 $B$ 取[平滑定义](bound.md#固定倍率的准备)，零距改取一并调整常数。短腿行和至多 $C m_R$，长腿行和至多 $C X_R$，因为 $\sum_{t\lesssim R,\ t\text{ 二进}}X_t\lesssim X_R$。这些估计仍容许先固定窗口尺度，再送 $R$。

## 一访及停后的一枚标记

在 $\nu_R$ 下选共同聚点。则存在局部 $L^{1+\epsilon}$ 密度 $\lambda$，使
$$
        \int \mathcal T_R(dx)\,\delta_B(db)\,d\nu_R
           \longrightarrow \lambda(x)G(x-b)\,dx\,db,\qquad
                  \lambda\ge(\alpha/2) h .                          \tag{5}
$$
在[自选集合](adaptive.md)允许的任一到达步停止时，记已知的 $|Y_R|\le1$，未停取零。$\mathcal T_R^+$ 为停后绝对时间的定标测度。对任何非零非负窗 $k$ 和另一非负窗 $l$，及紧支连续测试 $\psi$，有
$$
      \int Y_R\!\!\int\psi(x)
          \left[l(B)-\frac{(Gl)(x)}{(Gk)(x)}k(B)\right]
                                  \mathcal T_R^+(dx)\,d\nu_R
                          \longrightarrow0                         \tag{6}
$$
一致于规则。特别允许在读到若干可见时间标记之后选择下一步作停止。

先说明 (6) 所需的探针恢复。照[有序时间的换端 (2)](../interior/renewal.md#任意停止以后的一枚标记)，取覆盖各内窗及标记区的非负磁窗 $f$，按实际内区二点归一为 $F_{ff}=1$。普通内桥的磁场四点 Wick 由全格夹逼至 $J$，因为每一条出大盒的无标记项在相应共同窗下趋零。留下的路只用未改边。于是加一枚远端 $w$ 的[固定同号比较 (1)](../../large-charge/uniformtilt.md)给
$$
         \tfrac12\langle\bar\sigma_w M_f^2\bar M_f\rangle_J
                       =(1+o(1))F_{wf} .
$$
按[同图两链](../../large-charge/rejoining.md#只披露首链)的两种读取次序，先读 $w\to f$ 一条链，删后 $F_{ff}^p$ 的下降在该概率下趋零。先读 $f\to f$ 链，所余远腿 $F^p_{wf}\le F_{wf}$，平均相对损失趋零。此时乘入近链任一有界区总时间除以 $m_R$，由该链的时间二矩和 Cauchy 仍为小量。反读回去，这正给出删远链后 $U_x^p(f,f)$ 的损失在 $x$ 及远链的平均下趋零。近链时间二矩可由上节的全格高矩上界得到。带一次标记的读数使用 (4)。由逐项损失非负，可以替换为覆盖区中预先选定的 $k,l$ 并使用任一前缀。这里的归一化只除实际外端质量，不需对它给与全格远腿的比较。

所以 (4) 两种读数在停后恢复到相应极限，误差按真终点桥和 $x$ 的空间计数平均趋零。令容差缓慢趋零，相应例外集合的平均体积比例趋零，可由[自选小集 (1)](adaptive.md)消去它们上的停后时间。其余位置使用[活动端 (1)](../clock/active.md#当前图的一次比较)。内点 $x$ 处的 $F^p_{xk}/g_R$ 有正下界，按 $l-[(Gl)/(Gk)]k$ 取的二次型和它与 $k$ 的交叉读数都趋零。精确比例 $F^p_{xl}/F^p_{xk}$ 与写出的比例相差至多容差的常数倍，所以 (1) 左侧的校正项由同一容差乘活动端普通腿支付。活动端一访及其普通腿分别由大胞近端一次矩和[停时换端 (2)](adaptive.md#已读图仍保有一枚偶极的点)积分上控。Cauchy 即得 (6)，与[原换端证明](../interior/renewal.md#任意停止以后的一枚标记)相同。

在起步时即停止，(6) 给出 (5) 的乘积形状。固定一个非负非零 $k$，$\lambda$ 是 $D_x(k)$ 的弱极限除以 $Gk$，故有 (1) 的局部高次可积性。由同号三角
$$
       2D_x(k)\,\frac{F_{xk}}{g_R}
                   \ge h_R(x)\frac{U_x(k,k)}{2b_R g_R}
$$
及 (4) 的有界收敛与 $h_R$ 的一致可积，得 (5) 下界。本页未先假定 $\lambda\le C h$。
