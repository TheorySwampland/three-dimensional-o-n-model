# 任意转动两平面的真实二次势

**研究推导，待复核。** 沿用[四分量真实压强](determinant.md#同一优待平面的整个区间)。在 W 下对三维最近邻零场单位球面 $N=4$、偶周期磁化率端点及原温度的周期热力学极限，取 $3/2<\rho<2$ 宽二荷纪录的共同子列。以下把[有序矩阵势](../blocktilt/ordered.md#结论)的真实剂量从小区间扩大至同向势的磁极点之前，同时允许每个位置任取一个实二维优待平面。

## 结论

取有界、紧支、分片 Lipschitz 的实对称无迹四阶矩阵窗 $T$，有限片的界面在所用大盒的 $r$ 邻域体积为 $O(r)$。设
$$
        T(x)^2=v(x)^2 I,\qquad v\ge0 .
$$
非零处写成 $v(2P-I)$，$P$ 是任意秩二正交投影，允许随位置改变。令 $\lambda=\alpha\|\sqrt v G\sqrt v\|_{\rm op}>0$。在 $|t|\lambda<1$ 时有
$$
 \boxed{\begin{aligned}
         \lim_R Z_R(t,T)&=\det\nolimits_3(I-tH_T)^{-1/2},\\
         G_{t,T}&=G^{1/2}(I-tH_T)^{-1}G^{1/2}.
       \end{aligned}}                                              \tag{1}
$$
第二行指在真实势 $tV_R(T)$ 下，任意固定批光滑磁窗的联合律及所有矩趋于协方差 $G_{t,T}$ 的中心高斯。盒可先放大到含全部磁窗支撑。各式的剂量收敛在实紧子区间一致，并可作任意固定次导数。这里的半径用 $v$，不要求与变方向后真正的首极点相同。

## 同向实势支配每份配对

按[有序切口 (3)](../blocktilt/ordered.md#不同位置的矩阵次序)用定标的实际停留 $dL_\gamma$，记
$$
  l_\gamma=\int v\,dL_\gamma,\quad
  B_\gamma=\tfrac14\operatorname{tr}\Big(\int T\,dL_\gamma\Big)^2,\quad
  J_\gamma(z)=\prod_{\rm 依次}e^{z\,\Delta L_\gamma T},\quad
  \tau_\gamma(z)=\tfrac14\operatorname{tr}J_\gamma(z).
$$
$J_\gamma$ 在开桥上同样定义。$0\le B_\gamma\le l_\gamma^2$，$\tau_\gamma(z)=1+z^2 B_\gamma/2+O(|z|^3l_\gamma^3)$ 于 $|z|l_\gamma\le1$。因 $T$ 实对称，每个奇异值在 $e^{-|\Re z|l_\gamma}$ 与 $e^{|\Re z|l_\gamma}$ 之间，对数和为零。对指数函数在两个端点之间作线性上界，得
$$
       |\tau_\gamma(z)|\le\cosh(|\Re z|\,l_\gamma).
                                                                    \tag{2}
$$
这一步只用四阶行列式为一，不用共同的二阶张量因子。

写 $m_T=\mathbb E_0\sum_\gamma B_\gamma=\langle V_R(T)^2\rangle$，期望为零势完整真空圈。$m_v$ 指同向 $vD$ 的二次项。由[方向变化的定心差 (4)](../blocktilt/ordered.md#在真实剂量取绝对值)，
$$
    0\le m_v-m_T\le C .                                             \tag{3}
$$
那里对二阶方向向量的估计改在矩阵内积 $\operatorname{tr}(AB)/4$ 下使用即可，因 $T$ 的该范数等于 $v$。若方向跳过分片边界，距 $r$ 的一档以 $r^{4-2\rho}$ 求和。

固定 $k$ 条开桥的配对及磁端轴号。其积分在[零势共同表](../forecast/interval.md#保留开桥和余图) $\nu_{k,0}$ 上取，磁窗先由一只有界正体窗包络，另保留有界的端点乘子。令
$$
      F_R(z)=e^{-z^2 m_T/2}\prod_{e\ {\rm 开桥}} [J_e(z)]_{a_e b_e}
                                \prod_{\gamma\ {\rm 余圈}}\tau_\gamma(z).
$$
以 $P_R(s)$ 表同向 $vD$ 且开桥全取第一轴的式子。对实 $s\ge0$，由 (2)、(3)，
$$
       |F_R(s)|\le e^{Cs^2/2}P_R(s),\qquad
          P_R(s)d\nu_{k,0}= Z_R(s,vD)d\nu_{k,s}.                   \tag{4}
$$
实际所有配对均可用同一包络，余圈不包括已开的桥。

## 正实点的复邻域

固定 $0<s<1/\lambda$，令 $z=s+\zeta$，$|\zeta|$ 充分小。取 $a>0$ 使 $(1+s)a$ 充分小。对 $l=l_\gamma\le a$，取对数零点附近的分支。令
$$
        d=l^2-B_\gamma,\qquad
        H=\log \tau_\gamma(s)-\log\cosh(sl).
$$
在这个范围 $\tau_\gamma(s)>0$。由 (2) 及二阶展开，
$$
                  H\le\min(0,-s^2d/2+C_s l^3).
$$
而由解析展开后三次以上项的一次差，
$$
 \log\frac{|\tau_\gamma(z)|}{\cosh(sl)}
       -\frac12\Re(z^2-s^2)l^2
     \le H+C_s|\zeta|d+C_s|\zeta|l^3
     \le C'_s|\zeta|l^3.                                         \tag{5}
$$
末步以 $2C_s|\zeta|/s^2$ 取 $H$ 第二个上界，其余取零。这里保留了真方向的亏损，使 $d$ 不必有任何先验指数矩。

令 $\chi$ 是[小圈截断](../forecast/score.md#命题)，$B_R^v=\sum\chi(l_\gamma)l_\gamma^2-m_v$，$W_R=\sum\min(l_\gamma^3,l_\gamma)$，$M$ 是全部开桥对 $v$ 的定标时间和。对 $l>a$ 用 (2)，并为 $\chi(l) l^2$ 支付 $C_s|\zeta|\min(l^3,l)$。合并 (3)、(5) 给
$$
       |F_R(z)/P_R(s)|
            \le C_s\exp\{C_s|\zeta|(M+|B_R^v|+W_R)\}.              \tag{6}
$$

## 在零点使用不同的窗

在 $s=0$ 时，(6) 右侧的 $B_R^v$ 改用
$$
                  B_R^T=\sum\chi(l_\gamma) B_\gamma-m_T .
$$
这直接由原点的对数展开和大圈的 (2) 得出。$B_R^T$ 在 $\nu_{k,0}$ 下有全部固定阶的一致矩，且在任一极限有小参数双侧指数矩。证明如下。

将每个矩阵元写成正负部之差，在 $B_\gamma$ 中按
$2ab=(a+b)^2-a^2-b^2$ 展开，只需有限多个非负窗 $0\le w\le v$，其中 $a,b$ 为同一矩阵元的正负部在该圈上的积分。$m_T$ 同步展开。各窗的
$$
             \sum_\gamma\chi(L_\gamma(w))L_\gamma(w)^2-m_w
$$
在零剂量正是[余图中心量 (4)](../forecast/radius.md#给余图补入中心量)，在共同聚点有双侧小指数矩。零势共同表与选用哪个窗无关。改用 $\chi(l_\gamma)$ 只损 $4W_R$，因为差异只发生在 $l_\gamma>1$ 且 $L_\gamma(w)\le2$ 时。按同一式及 Hölder 即可。格点上全部固定阶的矩用[区间矩 (1)](../forecast/interval.md#保留开桥和余图)及截去大圈的界。

## 取限与识别

按[真实区间的转移 (4) 至 (6)](../forecast/interval.md#实转移)和[去掉区间假设](../forecast/branch.md#去掉区间假设)，(4) 的同向图可在每个所用实点使用。先在固定 $s$ 的 $\nu_{k,s}$ 下，用 (6) 取 $F_R(z)/P_R(s)$ 在小复盘上的联合解析函数聚点。标记轴和端点乘子可同步保留。界的右端在每个极限中有足够小参数的指数矩，见[解析半径 (4)](../forecast/radius.md#给余图补入中心量)，故极限函数的积分解析。在格点上并不需要一致指数矩。

对同一小区间的任意实点 $t\ge0$，用
$$
                  |F_R(t)|/P_R(s)
                     \le C_t P_R(t)/P_R(s)
$$
和同向图的实转移，便可将实际积分传到刚取的解析极限。确实限制在 $M+|B_R^v|+W_R\le H$ 时密度比有界，补集按目标 $\nu_{k,t}$ 的矩付费，最后送 $H\to\infty$。为传递 $j$ 次固定导数，可在 $t$ 处以 (6) 对应的右侧统计量加一的倒数乘充分小常数作 Cauchy 半径。导数绝对值至多为该量加一的 $j$ 次幂乘 $C_{t,j} P_R(t)$，由目标图的高矩仍可去尾。对负实点改 $T$ 为 $-T$ 即可。各固定阶实导数因再下一阶有局部上界而在紧子区间上一致收敛。

说明零点附近导数的局部一致界。在 (5) 中若对所有实 $s$ 都改扣 $\Re(z^2-s^2) B_\gamma/2$，则 $H\le0$ 就够，余项常数在实紧区间一致。(6) 因而可统一用 $B_R^T$ 作格点导数估计。任意 $s$ 下 $B_R^T$ 的全部固定阶上界仍按[区间矩 (1)](../forecast/interval.md#保留开桥和余图)用于矩阵元两点权，再按 $S_3$ 支付大圈。这里只在零点要求 $B_R^T$ 的极限指数矩。

因而在整段上每份标量及带固定磁腿的真实积分，扣去原图二次项后，所有聚点都实解析。由[一般对称阵的逐项公式 (1)](../blocktilt/ordered.md#结论)及[行列式 (1)](determinant.md#任意对称无迹方向的分离级数)，它们的零点 Taylor 级数正是 (1) 的行列式乘对应磁 Wick 值。由 $-v I\le T\le v I$ 有 $\|H_T\|\le\lambda$，故这些参考式在整段解析。唯一性给出全部聚点相同。最后除以严格正的空磁表即得归一磁矩，联合高斯由矩确定。
