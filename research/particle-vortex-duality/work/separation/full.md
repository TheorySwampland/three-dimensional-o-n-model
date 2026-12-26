# 整格压强检验的两个放宽

**条件推导，待复核。** 三维最近邻自由 XY，沿用[升温压强](../current/screened.md)和[自由柱硬端](../current/hard.md)的几何及 $v_r^2=X_r/r^3$。以 $F_{b,r}(w)$ 表整格齐次逆温 $b$ 加第一色场 $w$ 后 $A=Q_r,B=\partial Q_{8r}$ 的全正混合压强，$w$ 支于 $Q_{6r}\setminus Q_{2r}$。下文分别放宽热传递中的磁尺度条件和原格首态保留中的柱条件。

## 只测实际温度的一次整格压强

令 $0<b<\beta_\chi$，$0<rm_{\rm ax}(b)\le C_0$。非负 $w$ 只要求 $\sum w_i\le H/v_r$，$H\ge1$。则存在只依赖 $C_0$ 的常数 $\epsilon,c>0$ 使
$$
        \boxed{\qquad F_{b,r}(w)\le\epsilon
                    \quad\Longrightarrow\quad
                a(b)\ge c H^{-2}r^2 v_r^2 .\qquad}                 \tag{1}
$$
这里不加柱曲率条件，也不要求其它半径通过检验。用[全正端的单腿替换 (3)](../../../ising-to-o-n/work/xy-cft/surface/warm.md#一枚普通腿的递推)，在 $B$ 外对每个 $y$ 有
$$
          M_A(y)\le \tfrac12\sum_i w_i G_b(i-y)
                         +2(e^\epsilon-1) M_{Q_{8r}}(y).
$$
直接在[硬端层和](wall.md#原格层原子)取 $s=r$。其中 $W<\infty$ 只用硬端分到单点，$W\ge c r$ 只用[无柱条件的平面命中 (4)](../mass/patch.md#把平面命中读成一个强极限)及全正最大性。用 $N_0$ 个 $Q_r$ 平移覆盖 $Q_{8r}$，则
$$
             c r\le W\le C H\sqrt{a(b)}/v_r
                            +2N_0 e^{8C_0}(e^\epsilon-1)W .
$$
取最后的系数至多 $1/2$ 即得。若 $rm$ 有正下界，立即给 $a(b)\asymp_H X_r/r$、$\chi(b)\asymp_H X_r$ 和 $M=\mu$。

若另外有临界柱界，允许 $b=\beta_\chi$ 及零质量，则[任意距离下界 (2)](wall.md#任意距离的下界)仍由这一次整格检验推出。的确，对远端另接自由角，给定 $B+$ 时 $A+$ 的密度不变，未给定时密度只增，由星边补入的 Ginibre。因此增广图上的同一压强不增，上一段替换也可在该图使用，按该页 (7)–(8) 即得。这里的长距离下界还可去掉对数。对 $n\ge300r$，由[原格串联 (1)](../mass/certificate.md#原格不等式)，
$$
          \tau(Q_r,\partial Q_{jr})\ge
                     c(1+j)^{-2}e^{-mjr},\qquad j=\lceil n/r\rceil .
$$
取的都是本温耦合，使用该式证明中的 $\tau_*$。把外端分成 $C(1+j)^2$ 片，逐片放大至一个 $Q_r$ 的平移，中心在相应面上。由硬场次可加与立方对称，该页 $s=r$ 的 $V_{jr}$ 至少为 $c(1+j)^{-4}e^{-mjr}$。故在 (8) 后按同一办法吸收，得
$$
                  G_b(ne_1)\ge
                       c_H v_r^2 (1+n/r)^{-4}e^{-mn}\quad(n\ge r).
$$
对[带孔检验](wall.md)同样可这样去掉对数，只须改用 $j=\lceil n/s\rceil$ 并取 $s=\lfloor r/256\rfloor$。

## 传给整个升温区间

在[升温压强 (1)](../current/screened.md)的三维临界柱界及热单标条件 $T_R=R^3p_R,\ d_0<2$ 下，取 $0\le\beta_\chi-b\le L/T_R$。对 $1\le r\le R$ 和 $0\le w_i\le H/(r^3 v_r)$，有
$$
           0\le F_{b,r}(w)\le F_{\beta_\chi,r}(w)
                                      +C_{H,L}(r/R)^\zeta,
                    \qquad \zeta>0 .                               \tag{2}
$$
这里去掉了 $\Delta_*<1$，常数不再要求对 $H$ 有二次上界。

只需更改[逐键舍去近端 (5)](../current/screened.md#对每枚键舍去较近的一端)之后的求和。取边长 $N\ge100r$ 的环面，按起点将边分成 $O((N/r)^3)$ 组，每组在边长 $r/10$ 的盒中，有界 $r$ 可逐键。选择一端 $E=A$ 或 $B$，使整组距它至少 $r$。将两端先用有限非负场近似，记 $D_E$ 为给这一端加场后的增量。沿齐次温度线，在每一组 $\mathcal E$ 有
$$
    \sum_{\mathcal E}D_A D_B\langle E_e\rangle_w
       \ge-\sum_{\mathcal E} D_E\langle E_e\rangle_w
       \ge-C_{H,L}T_r .                                             \tag{3}
$$
首式只用 Ginibre。为证次式，分别在有和无 $E$ 端场的图中，用[双真空配对 (1)](wick.md#两种真空配对)在热变量上取原点一阶系数。热表是 $\mathbf1_{\mathcal E}$，磁表为 $w$，两端中只保留远端 $E$。当 $\mathcal E$ 距 $w$ 超过 $r$ 时，直接用[有远端的热预测](../current/screened.md#一枚键附近的软磁场)逐键求和。其余情形 $\mathcal E$ 和 $w$ 都在 $Q_{10r}$ 中，距 $E$ 至少 $r$（可减一格）。把远端场换成一枚自由角 $\alpha$ 与该端的星形强边，磁场项取 $\sum w_i\cos(\theta_i-\alpha)$。每个磁阶按正负腿展开，$\alpha$ 只作为模一外测出现。两种真空减除中的磁二点对 $\alpha$ 不变，故同一系数估计成立。环面只用嵌入 $Q_{10r}$ 内或稍加厚的局部分盒，所有预测仍在齐次小自由盒内，见[环面热表](../thermal/pressure.md#环面上的热表)。实磁分母至少一，由展开非负。两组三角余弦和都减去相同的全格当温均值，故得 (3)。各图上不需每一枚热键在软场中都有尺度 $p_r$ 的独立上界。

在 $b$ 到 $\beta_\chi$ 之间积分，再取无限硬端，即付 $C_{H,L}(N/r)^3(r/R)^{3-d_0}$。回到全格按[同一远端增量](../thermal/increment.md)另付 $C(r/N)^\gamma$，取 $N/r$ 为 $(R/r)^{(3-d_0)/(3+\gamma)}$ 的充分大固定倍，得 (2)。

特别在[临界整格压强检验 (2)](../current/screened.md)下已有临界柱界。给定固定 $q$，先选自由盒替换的门槛和相应的整格门槛，再固定 $H$，最后按 (2) 取 $r/R$ 足够小。[整格至自由盒](../current/screened.md#从整格到自由盒)及[双端锁角](../current/hard.md)余下的证明只用 $v_r\gtrsim v_R$、真实质量紧性和局部固定倍率界。质量紧性可改用[无磁假设的接线判据](../mass/certificate.md#质量紧性读数与有限证书)。因此其全部柱荷谱底等号、$I_{\rm mag}=G^*$、$M=\mu$ 在 $d_0<2$ 上成立，不需 $\Delta_*<1$。在正质量段还由 (1) 给出单磁的真实原格层原子下界。
