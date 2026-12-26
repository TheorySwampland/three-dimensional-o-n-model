# 球内测度和有孔终点积分的两面比较

**研究推导，待复核。** 在[球内键接合](collar.md)的几何中，使用[开域上界](../wallfield/open.md)及[有孔下界](../wallfield/patch.md)。以下每个充分大的 $h$ 先固定，$L,N$ 同时趋于无穷。诸常数可依赖于不随 $h$ 改动的几何、固定处方和荷上界。先不用最细层配分，只有停止层积分。

## 共同内球

每个端取半径 $\sigma=a^{3/4}\ell^{-3}$ 的球，把各球坐标移至实际微观点，即[真空键接合](collar.md#坐标)中的 $z_{i,L}$。查所有顶点在球内的格胞。记 $dY_i$ 为这些站上的复标量 Lebesgue 和全部内键的 Haar 概率。记 $V_h^\infty$、$\pi_h$ 为[周期比较](../localcost/period.md#记号与结论)所用的折叠站项及真空常数，精度 $\eta_h=C_M a^M$，此处指数可预选大于一。下文的 $M$ 专指[余场上限](collar.md#坐标)。记
$$
    D=\mathcal Q\setminus\bigcup_i\overline{B_i(\sigma)} .
$$
开盒与各球在 $L$ 列上允许平移、壁坐标取整或 $o(1)$ 改动，极限位置固定。

令 $U$ 为拉回的真空键，$gX$ 为其主面。采用[内区单点行 (14)](../step/terminal.md#仅用球内数据的权重)，按给定 $N,h,L$ 保留其中的孤立磁核，普通无移除行和 Maxwell 面核可取固定 $h$ 的极限。给各球正测度
$$
    d\mu_i=
     \mathbf1_{\{|Z|\le\ell^2,\ |X|\le\ell^6\}}
     \exp\{-\mathcal J_i(Z,U)-L^3\pi_h |B_i(\sigma)|\}\,dY_i .        \tag{1}
$$
它非零且有限。站与面窗按单项检查。球内记录 $u_i$ 正是[真空分片场](collar.md#坐标)，平移球心后读数。故可用[内球抵消](gate.md)的 (1)，速度为 $L^3$，其中 $d_i$ 用[缩球费用 (4)](neck.md#依赖边界的常数)，写出 $H_{i,N,L,K}$。这里没有要求 $\mathcal J_i$ 逐站一致有界，极点处它含 $X\cdot\mathcal M Y_i$。距球壁至多 $\sigma/2$ 的行才用一致的 $C_h$ 界，见[确定面 (8)](../step/terminal.md#完成-maxwell-平方)。

## 一只盒上的积分

记 $\mathcal U$ 为确定圆周键。在外区只用 $V_h^\infty(Z,U\mathcal U)$，只计站邻域完整落在外区的项。定义
$$
    \mathscr S=\sum_i\mathcal J_i+
                  \sum_{x\ \text{外区内站}}V_h^\infty(x,Z,U\mathcal U).
$$
全盒取
$$
      d\Upsilon=\exp(-\mathscr S-L^3\pi_h|\mathcal Q|)\,dY
$$
并记 $V_L=\mathsf b(gX)+G_L$ 为真面密度，$G_L$ 同[确定场](collar.md#坐标)。以下用 $\langle F,V_L\rangle$ 作测试，$F$ 为紧支盒内的光滑实窗。以 $L^{-3}$ 乘原终点准确线积分配对也同样可用，因在固定 $h$ 下场的一次积分有共同上界，边与立方的相对位置只差 $O(a/L)$。取两种限制

* $\Upsilon^+$ 在全盒只查 $|Z|\le\ell^2,\ |X|\le\ell^6$，胞外壁自由。
* $\Upsilon^-$ 允许 $|Z|\le C_*\ell^2,\ |X|\le C_*\ell^6$，$C_*$ 充分大。在外壁另加[贴壁条件](../wallfield/wall.md#内盒与结论)，即最外层切向键在 $c_*g$ 的小弧，壁上标量在单位盘。

取足够小的 $d_0$，在各 $B_i(d_0)$ 上 $G=g_i$。设 $S_{h,\mathcal Q}(F)$ 为[缩球上界 (5)](neck.md#依赖边界的常数)在固定 $\sigma,M,\mathcal Q$ 的上确界，取遍允许的内场和全场。则有
$$
 \limsup_{K\to\infty}\limsup_{L,N\to\infty}
 \left[\frac{\log\int e^{L^3\langle F,V_L\rangle}d\Upsilon^+}{L^3}
             -\sum_i H_{i,N,L,K}\right]
                 \le S_{h,\mathcal Q}(F)+\eta_h|D|.                 \tag{2}
$$

设 $v$ 是[光滑径向端试场](part.md#试场逼近)，支撑紧含于 $\mathcal Q$。给定一组紧支盒内的光滑测试，$\mathcal O$ 是其读数的开集且 $v\in\mathcal O$。则
$$
 \liminf_{h\to\infty}\liminf_{K\to\infty}\liminf_{L,N\to\infty}
 \left[L^{-3}\log\Upsilon^-(V_L\in\mathcal O)
                         -\sum_i H_{i,N,L,K}\right]
                           \ge-\mathcal I_\rho(v).                   \tag{3}
$$
可同样处理实倾斜，在右边加 $v(F)$。两式都一致于共同格网的任意平移。上式 (2) 也适用于紧支在同一紧集且一致收敛的测试列，用其极限定义右端。

## 任意内表的上界

将 $\Upsilon^+$ 的积分按 (1) 分离。先给定任意内表序列，使 $u_i$ 分别收敛到 $w_i$。按[球内键的紧性](collar.md#坐标)，这些极限无散，球心处也无源。对外区每个新读的键以 $U\mapsto U\mathcal U$ 作换元。外区主面为 $g(X+Y)$，模至多 $C g\ell^6$，故可用[开域界 (3)](../wallfield/open.md#开域和结论)。贴壁处的站项已略去，缺少的自由站和键有 $o_h(L^3)$ 个，参考体积至多为 $\exp(o_h(L^3))$。这里仍保留外表必须可与给定内表合成一份全盒真空表的限制。

具体考察所有可行 $V_L$ 的聚点。真空密度 $\mathsf b(gX)$ 在全盒上有 $M$ 的共同上限，沿子列弱星收敛。散度检验可以穿过球壁，故其极限 $W$ 在盒内无散。还可同时取 $G_L\to G$。于是 $V=G+W$ 满足 $\operatorname{div}V=\rho$，在球内恰为 $g_i+w_i$，在 $B_i(d_0)$ 都有 $|V-g_i|\le M$。条件外积分的 $L^{-3}$ 对数上极限至多为
$$
      \eta_h|D|+\sup_V\left[\int_{\mathcal Q}F\cdot V-\int_D A(V)\right]
        \le \eta_h|D|+S_{h,\mathcal Q}(F)-\sum_i d_i(w_i).
$$
其中内球测试由一次积分和弱收敛给出，外区真空项恰为 $-\pi_h|D|$，因其余已进 (1)。

若边界随列移动，先把上界用在任意紧含于 $D$ 的有限个互不相交小盒，省略厚度趋零的界面。其余区域每体积至多 $C_h$，遗漏体积可任意小。更明确地，给一份可达极限的弱邻域，按[局部开盒选择](../wallfield/open.md#从弱邻域到积分)在这些小盒上实施估计，再用弱紧球上的有限覆盖。原来能合成内表的外场只取其在这些小盒的限制，故所有可达极限仍有以上约束。由[条件积分 (3)](gate.md#条件积分)得 (2)。

## 薄层积分的重取

给定 $\tau\in(0,\sigma/10)$，在每个内球中只保留半径 $\sigma-4\tau$ 内的全部坐标 $y_i$。记 $\mathcal J_i^0$ 为 $\mathcal J_i$ 中整个读数都在保留区内的项，确定数据保持不动。对 (1) 向 $y_i$ 的投影有
$$
     (\mu_i)_{y_i}
        \le \exp\{C_h\tau L^3+o_h(L^3)\}
             \exp\{-\mathcal J_i^0-L^3\pi_h |B_i(\sigma)|\}\,dy_i     \tag{4}
$$
在原可行投影上成立。因为改变的行全在离球心至少 $\sigma/2$ 的带中，每行至多 $C_h$，自由标量盘对数和键参考体积也有此界。总数至多 $C_h(\tau L^3+L^2)$。和其它地方一样，保留的 $\mathcal J_i^0$ 无须有同一界。

给定一组 $y_i$，把 $\Upsilon^-$ 的目标积分中**所有其余坐标**积分掉，先不计因子 $\prod_i\exp\{-\mathcal J_i^0-L^3\pi_h |B_i(\sigma)|\}$，记所得为 $W^-(y)$。由 (4)，
$$
    \Upsilon^-(V_L\in\mathcal O)
        \ge e^{-C'_h\tau L^3-o_h(L^3)}
                          \int W^-(y)\prod_i d\mu_i .               \tag{5}
$$
这样可在证明 $W^-$ 下界时使用整份旧内表和它的极限，同时无需对重取同一组内壁坐标作重数计算。

## 给定内表的下界

沿任意整份内表序列，仍记球内记录极限为 $w_i$。需要时再抽确定场收敛。给 $v$ 选[依赖内表的紧支试场 (6)](neck.md#依赖边界的常数) $v_\sigma$。它在各球外有 $C M$ 模界，因 $M\sigma^2$ 是固定正数 且 $v$ 固定。在球内为 $g_i+w_i$。由一致逼近，只要 $h$ 充分大，$v_\sigma$ 的全部指定读数都落在 $\mathcal O$ 内并留有共同余量。由[球内的实原函数 (1)](collar.md#小的实原函数)取接合表 $U^{\rm b}$，保留键精确相同。

在外区以 $\mathcal U U^{\rm b}$ 作总角背景。用[有孔域的下界 (4)](../wallfield/patch.md#输入和结论)，取所给目标 $v_\sigma|_D$。该证明中每个放周期样本的小盒严格在 $D$ 内，取盒后才取 $L$。小盒外先保留原背景，周期接合后所有主面仍在 $C g\ell^6$ 内，标量在 $C\ell^2$ 内，再逐键除去 $\mathcal U$ 即得真空表。因 $\mathcal U$ 在外区主面本身也在同一量级，允许的终点常数 $C_*$ 可以预先选好。每盒改动只差内部支撑的一份实余边界及站规范，因此在小盒以外仍可直接使用 $U^{\rm b}$。

薄层内全部自由键及外区未铺处，在所给中心另取长 $c g$ 的弧，标量取单位盘，$c>0$ 足够小。最外壁的中心为一。弧扰动的主面差为有界角的实外差分，可在保留键取零延拓，差分求和后光滑读数的改动一致为 $o_h(1)$。周期样本覆盖及精度按[弱邻域](../wallfield/patch.md#穿量弱收敛与对数积分)选取，连同薄层和球内的弱收敛使整盒读数在 $\mathcal O$ 中。若边界随列移动，仍先在 $D$ 选内部小盒，余下至多增加 $o_h(L^3)$ 个站。

薄层靠内侧的站项及弧盘积分每站至多损失 $C_h$。外区贡献按有孔下界，减去外区已付的真空常数，故
$$
 \begin{aligned}
   \liminf L^{-3}\log W^-(y)
     &\ge -\int_D A(v_\sigma)-\eta_h|D|-C_h\tau\\
     &\ge -\mathcal I_\rho(v)-\sum_i d_i(w_i)
                       -o_h(1)-\eta_h|D|-C_h\tau .
 \end{aligned}
$$
末行的 $o_h(1)$ 指 $h\to\infty$，一致于内表。用 (5) 和[条件积分 (3)](gate.md#条件积分)，先在固定 $h,\tau$ 下处理 $L,N$ 和 $K$ 的极限，后送 $\tau\downarrow0$，最后送 $h\to\infty$，得到 (3)。加实倾斜只须在读数中加入该窗，事先另定任意小的读数误差。
