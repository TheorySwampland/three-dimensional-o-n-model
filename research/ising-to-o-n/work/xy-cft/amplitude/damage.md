# 一普通端和一场端的停时估计只需二点损失

**研究推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，假设[非零全格距磁场极限](../normalization.md)。记零场全格复二点的轴值为 $g_r=a_r^2$，二荷二点的平方根为 $b_r$，$d_r=b_r/g_r$。由[二荷指数](../pole/exponent.md)，
$$
                  1<q=2\Delta<D_2\le 3/2,\qquad \alpha=D_2-q .
$$
距离用最大范数。取下面两种情形之一。

* **内区。** [外部同向场](external.md)的有限图在 $Q_N$ 内完整，纵场 $h\ge0$ 支在盒外，$W=W_{\lfloor N/8\rfloor}$，$s\le N/1000$。在 $Q_{\lfloor N/100\rfloor}$ 内取 $k=3$ 的体格或 $k=2$ 的一张坐标格面。
* **平面。** [无限平行硬端](../pressure/plate.md)的中面，$W$ 为中面磁化，$k=2$，$s$ 不超过层间距的一半。以下对普通图作横向自由穷竭，中面读数都可按该文取极限。

均要求 $W\le\epsilon_0 a_s$，$\epsilon_0$ 固定充分小。$V$ 是相应 $k$ 维格面或体格中的一块，直径不超过 $R$，$1\le R\le s/100$。普通端 $a$ 在同一格面或体格，$\operatorname{dist}(a,V)\in[R/2,4R]$。凡用到的 $V$ 邻近点仍在选定区域。写
$$
      \Lambda_j=j^k b_j,\qquad
      \mathcal I=\frac1W\int d\mu_{ah,h}.
$$
即按从 $a$ 至全场的[真实单色横向路](../arm/vacuum.md)作积分，$\mathcal I(1)\le1$。在任一到达步停下，不读此步的停留及是否终止。以 $p$ 表读去此前缀后各点的剩余振幅，$T_i^+$ 是停下后该路在 $i$ 处的实际时间。可使用独立随机性；未停下时置 $p=1$、$T^+=0$。

## 结论

记 $G_p$ 为当前振幅下的**带场复点积**，包含两端振幅。以 $G$ 表示未削弱值。对 $i,j$ 在 $V$ 的固定小倍 $R$ 邻域内有
$$
 \boxed{\qquad \mathcal I\big(G(i,j)-G_p(i,j)\big)\le C g_R .\qquad}       \tag{1}
$$
对任一停时已知的 $E\subset V$，每个固定 $0<\theta<1-D_2/k$ 有
$$
 \boxed{\qquad
      \mathcal I\left(\frac{\sum_{y\in E}T_y^+}{\Lambda_R}\right)
        \le C_\theta \left(R^{-1}+\mathcal I(|E|)/R^k\right)^\theta .
       \qquad}                                                         \tag{2}
$$
特别取 $1\le l\le R/100$，$\mathcal A_l(y)$ 为所选维度上 $l\le|v-y|\le2l$ 的格点。令
$$
       B_l(p)=\left\{ y\in V:
                 \operatorname{Av}_{v\in\mathcal A_l(y)}
                              G_p(y,v)<c_*g_l \right\}
$$
其中 $c_*$ 充分小。则
$$
                   \mathcal I(|B_l(p)|)/R^k\lesssim g_R/g_l
                              \lesssim (l/R)^{q'} .          \tag{3}
$$
末式指数取任意 $q'<q$。这些估计不要求从 $a$ 到场的路径在几何上避开小盒；(2) 中的集合甚至可以由前段全部实际步列决定。

## 一枚共同自由点

把纵场接到共同自由点 $\star$，在增广图用 $\nu_{a\star}$ 表零场复单位的普通桥，$\star$ 处照常配对。在首次到达 $\star$ 以前连同最后一条场边的读出，正好给 $\mu_{ah,h}$，因为剩余 $\star$ 到自身的闭迹总质量为一，见[共同自由点停下](../pressure/ghost.md#在共同自由点停下)。所以停止后的振幅逐点不少于整条增广桥读完后的振幅 $\tilde p$，其中 $p_\star=1$。在增广图的点积记号下，Ginibre 及[四点删路式 (2)](../pressure/mass.md#在原测度保留一条配对)给
$$
 \begin{aligned}
   W\mathcal I(G(i,j)-G_p(i,j))
       &\le\int \big(G(i,j)-G_{\tilde p}(i,j)\big)\,d\nu_{a\star}\\
       &\le \tfrac12 C(a+\star-i-j)\\
       &\le \tfrac12[G(a,i)m_j+G(a,j)m_i]\lesssim Wg_R .
 \end{aligned}
$$
这里 $C$ 为增广图荷矩，$m_i=G(i,\star)\le W$。这是 (1)。未读的 $G(y,v)\gtrsim g_l$ 在内区由[保留留盒普通桥](../arm/transfer.md#真实外端)和 Ginibre，在平面由[整层比较](layer.md#层内的初步比较)。故有 (3)。将平均换为单个指定的 $v=y+le_1$ 仍然成立，$e_1$ 取格面内方向。

## 逐点磁矩和全程上界

以下只用不随尺度变化的固定阶数。对选定区域内直径至多 $10R$、每处一枚 $\pm1$ 或 $\pm2$ 标签的表 $P$，以 $l_i$ 为各标签距其它标签的最小距离截到 $[1,R]$。若净荷绝对值为 $H=0$ 或 $1$，则
$$
          C_h(P)\lesssim (W/a_R)^H
                       \prod_{\rm 普通} a_{l_i}\prod_{\rm 二荷} b_{l_i}.
                                                                         \tag{4}
$$
内区见[各自宽度的外场辅助偶极](external.md)。平面沿用该论证，辅助点全在同层。具体地，在 $1\le l\le t\le 10R$，二点与 $g_l$ 可比，同距中性二荷二点至多 $Cb_l^2$，距 $x$ 为 $l$ 的 $u$ 满足 $C(2x-u-\star)\lesssim W b_l$，见[弱场层 (1)](layer.md)及[实际场腿 (1)](planar.md)。对距 $x$ 分别为 $l,t$ 的 $u,v$，有 $C(2x-u-v)\lesssim b_l g_t$。确实两枚 $x$ 都直配普通腿时同时撤场，用[一枚远腿](../../large-charge/onefar.md)；只有一枚直配时先留该直配和另一枚 $x$ 的场腿，余下的磁化至多 $W$，故总量至多 $C W^2 b_l$；都接场时至多 $U W^2$，$U\lesssim b_l$。这些正是所引[式 (2)](external.md#当地的三点)及两枚中性二荷所需的输入。六腿交换、短偶极乘积下界和去荷只用上述读数，逐项仍成立。

对任一固定 $0<\xi<k-D_2$，$T$ 表全程时间，有
$$
     \mathcal I\left[
        \sup_{y\in V,\,1\le l\le R}
            \frac{T_{V\cap(y+Q_l)}}{\Lambda_R(l/R)^\xi}
                \right]^n\le C_{n,\xi}\qquad(n\ge1).                 \tag{5}
$$
这里以及下文的幂矩均指幂在积分号内。确实，$m$ 个互距至少 $cl$ 的时间标记在同一边长 $l$ 的格胞，割开各次停留，使各标记为沿桥交替的二荷，端点 $a,\star$ 各一普通腿。放开配偶后由 (4) 付 $C_{m,c} W b_l^m$，因为 $a$ 到全部标记都与 $R$ 同阶。真实路径只在增广桥的最初一段，故也有此上界。如[层内分格](planar.md)对大固定 $m$，把每个 $l$ 格胞分成 $L^k$ 个子格，若按时间比例抽 $m$ 标记得到两两至少 $l/L$ 分离的概率不足一半，则某个子格承载固定正比例。选 $D_2<\rho<k-\xi$，先取 $m$ 使 $m(k-\rho-\xi)>k$，再取固定大 $L$，用 $\Lambda_{l/L}/\Lambda_l\lesssim L^{\rho-k}$ 吸收，得每格 $m$ 阶矩至多 $C_m\Lambda_l^m$。有界尺度用 $T_y\le1$。逐个二进尺度覆盖、求和即得 (5)，小阶用 Hölder。

## 只需在一枚辅助腿上保留实际二点

这里把[停时稀疏集](sparse.md)需要的未动盒替换为一个数值条件。固定 $0<\theta<\theta'<1-D_2/k$，$M$ 为充分大的奇数。令 $d=t/R$，$t$ 为正整数，$d$ 充分小，$\nu\ge d$。先设 $|E|\le\nu R^k$，并要求
$$
                  G_p(y,y+t e_1)\ge c_* g_t
                           \qquad (y\in E).                          \tag{6}
$$
写 $Y_E=T_E^+/\Lambda_R$。则
$$
             \mathcal I(Y_E^M)\le C_M d^{-16}\nu^{M\theta'} .         \tag{7}
$$
另在 $d=1/R$ 时无须 (6)。

令 $l=\lfloor c R\nu^{1/k}\rfloor$，$c$ 固定充分小，可设 $t/l$ 充分小，因 $k>1$ 且 $\nu\ge d$。由 (5) 与[时间抽点](sparse.md#已读位置留下空隙)，标记不能充分分离时对 (7) 的贡献至多 $C_M\nu^{M\theta'}$，只须处理两两至少 $l$ 分离的 $M$ 个切口。记停点 $u$、前缀权 $d\beta$，在当前图中用 $C_p$ 表所有标签含振幅的荷矩。余下时间可放大至整个增广桥的余段，在时间切口赋同号双腿，按顺序交替正负；放开指定配偶后所得上界是有限个
$$
       \frac1{W\Lambda_R^M}\int d\beta\sum_{x_1,\ldots,x_M\in E}^{*}
                      C_p(P),\qquad
            P=2\sum_i \sigma_i x_i-u-\star,\quad\sum_i\sigma_i=1.
                                                                         \tag{8}
$$
原来的负终端是共同自由点，故即使 $u$ 在选定格面之外也只需在恢复原端点 $a$ 之后估计几何量。

令 $I=\{i:\sigma_i=1\}$、$j=|I|$、$z_i=x_i+t e_1$、$Q=\sum_{i\in I}(x_i-z_i)$。由 (6) 及跨中心二点至多 $Cg_l$，有 $C_p(Q)\gtrsim_M g_t^j$，用[短偶极乘积](match.md#每次另选辅助位置)。在 $P-Q$ 从 $u,\star$ 各反向一条差方向链。则
$$
      C_p(P)C_p(Q)\le
          \sum_{\xi,\zeta} C_p(P+u+\star-\xi-\zeta)
                             C_p(Q+\xi+\zeta-u-\star),
$$
$\xi,\zeta$ 是 $\{x_i,z_i:i\in I\}$ 中的两个不同标签。即使同点也保持外腿振幅数目，最后才用 $p_z^2\le1$ 消去同址异号。设 $j'$ 是选中 $x_i$ 标签的个数。第一因子有 $M-j'$ 枚双荷、两枚普通腿，至多两枚双荷的最近邻距小于 $l/2$。由恢复原图及 (4) 至多
$$
                           C_M g_t b_t^2 b_l^{M-j'-2}.
$$

第二因子按[两条弱链](../../non-gaussianity/fourarm/pair.md#右输出的两条弱链)保留到 $u,\star$ 的两条路、及落在同一双荷上的其余路。所有这些路合计涉及至多四个标记坐标。这些坐标可以放回整个 $V$，其余坐标各付 $\nu R^k$。不涉及 $u,\star$ 的已分离组由 Ginibre 与普通二点、三点上界，每枚正双荷付 $C b_t g_t$，每枚正普通腿付 $C g_t$。保留组放开配偶并积回前缀时，$u$ 恢复成 $a$，因为 $a$ 有指定标签，仍能以同一停时识别已读段，见[活动端公式](../../non-gaussianity/clock/active.md#截止到任一前缀)。此时保留组中若含 $i$ 枚双荷，$0\le i\le2$，则由 (4) 至多付
$$
 \begin{cases}
      C W b_t,& u,\star\text{ 两路落在同一双荷},\\
      C W b_t^i g_t,& \text{其它情形}.
 \end{cases}
$$
事实上 $a$ 距全部标记及辅助点都与 $R$ 同阶；第一行只剩 $a$ 这一普通点，第二行另有两枚普通点。$a$ 的权 $a_R$ 与外场的 $W/a_R$ 抵消。故第二因子合计付 $C_M W b_t^{j'}g_t^{j-1}$，另计坐标求和。带回 (8) 后至多
$$
      C_M\nu^{M-4}
          (b_t/b_R)^4 (b_l/b_R)^{M-4}\le C_M d^{-16}\nu^{M\theta'}
$$
由 $D_2<\rho<k(1-\theta')$ 及充分大的 $M$。这就证明有 (6) 时的 (7)。

在 $d=1/R$ 直接改取 $Q=0$，不引进辅助点。两条差方向链的终端是两枚正标记腿。若两者同点，第一因子去掉一枚双荷，至多 $C_M b_l^{M-1}$，第二因子积回前缀至多 $C W b_R$。若异点，第一因子至多 $C_M g_l b_l^{M-2}$，第二因子至多 $C W g_l$ 由 (4)。只须放回两个坐标，故 (8) 至多
$$
   C_M\nu^{M-2}\left[
         (b_l/b_R)^{M-1}
             + \frac{g_l^2}{b_R^2}(b_l/b_R)^{M-2}\right] .
$$
其中 $b_R^{-2}\lesssim R^4$，有界个因子可另用 $b_l/b_R\lesssim R^2$，仍得 (7)。这里用到前端 $a$ 与场端 $\star$ 在恢复时**都已固定**。没有对 $u$ 或 $u$ 处的外场作任何假定。

## 下降到最小尺度

若 $\mathcal I(|E|)/R^k\le\nu_0$，$d\le\nu_0\le1$，且逐点满足 (6)，则用 $|E|/R^k$ 的二进分档、(7) 及 Hölder 得
$$
 \mathcal I(Y_E)
      \lesssim_M d^{-16/M}
       \sum_{\nu=\nu_0,2\nu_0,\dots}
                     \nu^{\theta'}(\nu_0/\nu)^{1-1/M}
      \lesssim_M d^{-16/M}\nu_0^{\theta'} .
$$
取 $d$ 与 $\nu_0=\max(1/R,\mathcal I(|E|)/R^k)$ 同阶，先保留满足 (6) 的点。对余下不满足 (6) 的点，(3) 的单点版本给体积比例均值至多 $C d$，使用 $q>1$。令 $t$ 逐次减半取整，每次只保留此前没取、当前满足 (6) 的点，体积比例均值仍为当前 $d$ 的常数倍以内。最后在 $t=1$ 允许留下全部未取点。取 $M$ 充分大使 $\theta'-16/M>\theta$，几何求和得 (2)。若最初 $\nu_0$ 大于固定小量，用 (5) 即可。

平面所有证明可在足够大的有限横截面作出。固定测试域后，(4) 的上界由补回无限层，二点下界只涉及有限位置，故可统一使用。对路径以[平行硬端的热力学极限](../pressure/plate.md#热力学极限)送极限，当前二点在给定有限步列与实际停留后亦收敛。对阈值事件可把 $c_*$ 缩小或放大固定倍，(2) 本身无需在阈值处取极限。
