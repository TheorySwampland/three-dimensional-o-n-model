# 同一张有完整内盒的图上，远腿的二荷比必须小到负幂

**研究推导，待复核。** 三维临界自由 XY，假设 W 且无纯接触子列。以下得到一组**必要**的有限图。$R$ 取[单侧端段增益 (1)](join.md)的无穷子列。有固定 $\delta,\kappa>0$、有限格图上的半径 $p_z\in[0,1]$ 和非负远端权 $f_z\le1$，使
$$
 \begin{gathered}
       J_{ij}=\beta_\chi p_i p_j,\qquad
       p_z=1\quad(z\in Q_{R^\kappa}),\qquad
       \operatorname{supp} f\subset
                  \{z:R/8\le |z|\le C R\},\\
        H_y=\sum_z f_z G^J_{yz},\qquad
        U_y=\sum_{z,z'} f_z f_{z'}\langle z_y^2\bar z_z\bar z_{z'}\rangle_J,\\
 \boxed{\quad
        \inf_{y\in Q_{R^\kappa}}H_y\ge R^{1+\delta},\qquad
        \sup_{y\in Q_{R^\kappa}}\frac{U_y}{H_y^2}\le R^{-\delta}.
       \quad}                                                       \tag{1}
 \end{gathered}
$$
$Q_t$ 半径向下取整，位置名带下标时 $z_i=e^{\mathrm i\theta_i}$。外盒可取任意充分大。$f_z$ 还可取为一个固定比例外窗的指示乘 $p_z$，外窗允许平移。$H_y$ 始终是格点计数求和的**未归一**读数。尤其在此种强度和盒尺度下，若能给其中一个内点建立 $U_y\ge R^{-o(1)}H_y^2$，就排除了此反设。

## 同时对根部和完整内盒取样

令 $s\asymp R^{1/3}$，在[时间秩 (1)–(4)](rank.md)中取边长 $R/64$ 的起点胞 $E$，远端集合改取 $W_R=E+B_R$，其中 $B_R$ 见[接合估计](join.md)。于是 $|E|\asymp R^3$，每对根和远端仍在 $R$ 量级的分离区。秩上界原样成立，因为 $s=o(R)$。取有限自由盒后，对每个 $x\in E$ 以
$$
               v^{[x]}(z)=m_s^{-1}
                 \mathbf1_{\{z\succ x,\ |z-x|>s\}}
$$
读根闭迹，写 $H_x^p=F^p_{x W_R}$，$U_x^p=U^p_x(W_R,W_R)$，均含端点半径。按 [单侧端段下界](join.md) 得某个 $d>0$ 使
$$
       \mathbb E_x H_x^p\ \ge R^{1+d},\qquad
         \mathbb E_x (1-p_y^2)\lesssim b_s
                            \quad (|y-x|\le s/2).                  \tag{2}
$$
第一式因为全部允许的路在 $x+Q_s$ 外第一坐标严格小于 $x_1$，可减小原指数以取充分大有限盒。第二式由[根闭迹削弱 (3)](../interior/damping.md#二点和一访)取同一端点 $y,y$，损失至多为该根闭迹离开 $x+Q_s$ 的质量。用[根闭迹触面上界](../interior/root.md#完整的两条路)及六面求和，在每个固定 $R,s$ 先取穷竭。因半径终值还可能含超过任意固定盒的远处势，上界只用一次出盒事件。故这两式在充分大有限盒上同时成立。

联合选 $x,p$，以 $H_x^p$ 乘原取样权，按总和归一化，记为 $\mathbb Q$。由 (2)、$H_x^p\le C X_R$ 及 $b_s\lesssim X_s/s^3$，
$$
 \begin{aligned}
       \mathbb Q\{H_x^p<R^{1+d/2}\}
             &\lesssim R^{-d/2},\\
       \mathbb E_{\mathbb Q}
             \sum_{|y-x|\le R^\kappa}(1-p_y^2)
             &\lesssim R^{3\kappa}\,X_R b_s/R^{1+d}
                         \lesssim R^{3\kappa-d+o(1)} .
 \end{aligned}                                                       \tag{3}
$$
而[时间秩 (4)](rank.md#按单根远腿取样)给任意固定 $p_*>1$ 下
$$
       \mathbb E_{\mathbb Q}\frac{\sqrt{U_x^p}}{H_x^p}
          \lesssim_{p_*}
               \frac{\sqrt{X_R m_s}}{R^{1+d}}\,(X_R/X_s)^{1/(2p_*)}
          \le R^{-d+1/(2p_*)+o(1)} .
$$
先取 $p_*$ 充分大，再取 $\kappa<d/100$，由 Markov 得到同一组 $x,p$，使
$$
        H_x^p\ge R^{1+d/2},\quad U_x^p/(H_x^p)^2\le R^{-d},\quad
              \sum_{|y-x|\le R^\kappa}(1-p_y^2)\le R^{-d/2}.          \tag{4}
$$

## 恢复内盒的全部半径

将这份图平移使 $x=0$，固定外窗 $f_z=p_z\mathbf1_{W_R}(z)$（随图共同平移）。把 $Q_{R^\kappa}$ 中的全部半径恢复成一。说明 (4) 前两式损失至多 $1+o(1)$。恢复以前内点的端点半径已经是 $1-o(1)$，且所有改变了的正边的对数增量之和至多 $C R^{-d/2}$。原值为零而不改动的边可以删去。对任一总正荷至多二的固定源，未归一有源质量的对数关于 $\log J_e$ 的导数是该边有向副本总数的均值。沿恢复过程此均值由[有源重数的一致界](../../large-charge/twotrail.md#单点次数与访问概率)控制。真空同样成立。若有源质量为零，连通性没有改变，恢复后仍为零。因此固定源的所有非负求和也满足相同的比较。这里没有用无源配分的绝对误差去近似一个可能很小的有源量。

## 传播到其它内点

在恢复的图上对 $y\in Q_{R^\kappa}$ 有
$$
      H_y\ge G^J_{0y}H_0,\qquad
          U_0\ge\tfrac16 K^J_{0y} U_y,\qquad
          K^J_{ij}=\langle z_i^2\bar z_j^2\rangle_J .                \tag{5}
$$
第一式由[普通腿三角乘积](../../infrared/charged.md#条件下界)。为看第二式，取整数荷 $A=2\cdot0-2y$，$B=2y-z-z'$。由[双份下界](../../infrared/charged.md#证明)，
$$
          C_J(A+B)C_J(A-B)\ge C_J(A)^2 C_J(B)^2.
$$
在 $C_J(B-A)$ 中与真空叠加，差方向有四枚正腿全在 $y$，负腿是 $0,0,z,z'$。从 $y$ 的四枚腿中选两枚，同时将它们到两枚指定零点负腿的开迹反向。对六个选择求和，给出
$$
             C_J(B-A)\le 6 C_J(A)C_J(B) .
$$
确实每个输入恰有一组正腿接到这两枚零点腿，对固定选择反向可逆，输出端口限制可舍去，见[同时移动两根腿](../../large-charge/dipole.md#输入和交换)。重合标签分别计数。除去公因子后对 $z,z'$ 求和，即得 (5)。

可以在 (4) 先恢复 $Q_{4R^\kappa}$，只改变固定体积因子。为使以下比较直接成立，还可将四换成任意充分大固定常数。对普通二点，用[六面比较](../speed/arm.md#在入盒后作三角)及轴值夹逼。对二荷有一个不需逐点二荷自由盒比较的下界。以 $r=R^\kappa$，固定 $y$，对[纯二荷自由盒恢复 (2)](../interior/root.md#完整的两条路)按位置平均后选点。取一批中间点 $z$ 到 $0,y$ 的距离均在 $[2r,6r]$，数目至少 $c r^3$。相对于全格的两个二荷读数损失之和至多
$$
                     C r^3 b_r^2 (b_{\lfloor Lr\rfloor}/b_r)^{1/2}
$$
于恢复了一座足够大的 $Q_{(L+10)r}$ 后。二荷的合格性及固定倍率比较由[区间比较](../clock/dipole.md#格点输入)给出。取 $L$ 固定充分大，便可使某个 $z$ 同时满足 $K^J_{0z},K^J_{zy}\gtrsim b_r^2$。在 (5) 的第二式中把远端两腿都换为 $y$，给出 $K^J_{0y}\gtrsim b_r^4$。因此在整个小盒
$$
          G^J_{0y}\gtrsim g_r,\qquad
           K^J_{0y}\gtrsim b_r^4,\qquad
            \frac{U_y}{H_y^2}\lesssim
                  \frac{U_0}{H_0^2}\, b_r^{-4}g_r^{-2}.
$$
即使只用 $b_r\gtrsim r^{-3}$ 与 $g_r\gtrsim r^{-2}$，损失也至多 $C r^{16}$。按上述 $\kappa<d/100$，(4) 仍给 (1)，例如取 $\delta=d/4$。
