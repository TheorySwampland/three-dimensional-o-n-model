# 自由长柱的荷二占用矩与逐荷能隙的幂次改进

**研究稿，待复核。** 三维零场最近邻铁磁 XY，单点 Haar 概率，边权 $\exp[\beta\cos(\theta_x-\theta_y)]$。在 $\beta=\beta_\chi$ 取全格自由极限，令 $z_x=e^{\mathrm i\theta_x}$，用最大范数，
$$
 G(x)=\langle z_x\bar z_0\rangle,\quad K(x)=\langle z_x^2\bar z_0^2\rangle,\quad
 \mathcal B_r=\sum_{|x|\le r}G(x)^2,\qquad
 \mathcal K_r=\sum_{|x|\le r}K(x).
$$
取 $B_R=[-4R,4R]^2\cap\mathbb Z^2$，侧壁自由，时间步为一层。用[主文](proof.md)的传递核，横边两端层各占半权。记 $E_q=\log(\lambda_0/\lambda_q)$ 为扇区范数定义的能量，$m=E_1$，$\psi_0,\psi_1$ 为零荷和一荷取非负 Fourier 系数的单位首向量。令
$$
 a_x=\langle\psi_1,z_x\psi_0\rangle,\quad
 a_*=\max_{x\in B_R}a_x,\qquad S=\sum_x a_x^2,\quad B=|B_R|a_*^2.
$$

## 结论

设 $0<\varepsilon\le\tau<1/2$ 且
$$
 G(x)\lesssim(1+|x|)^{-1-\varepsilon},\qquad
 K(x)\lesssim(1+|x|)^{-2-2\tau}.
$$
[荷二严格幂](chargedrop.md)和[磁二点严格幂](magneticpower.md)给出一组这样的固定参数。置
$$
 p=1-\frac{\varepsilon}{1-\tau},\qquad
 \nu=\min\left\{
 \frac{2-1/(2+2p)}{1+\varepsilon},
 \frac{2p+4/3}{1+p+\varepsilon(p+1/3)}
 \right\}.
$$
对任意 $\delta>0$ 及一切整数荷、整数 $R\ge1$，
$$
 \boxed{\qquad E_q(R)\ge c_\delta |q| R^{-\nu-\delta} .\qquad}         \tag{1}
$$
常数可依赖模型、上述指数和幂界常数。第二个指数严格小于 $5/(3+2\varepsilon)$，故无条件将[自选尺度](scale.md)的 $5/3$ 降低了一个固定正数。若所有磁场子列极限的四点均为 Wick 型，则[行列式传递](conedrop.md)及[荷二增长判据](chargecriterion.md)允许令 $\varepsilon,\tau$ 从下趋于 $1/3,1/2$，得到 $E_q\gtrsim_\delta |q| R^{-39/32-\delta}$。这些结论还不能推出先固定大荷的目标。

设 $m\le1/(10R)$，$k=\lfloor1/m\rfloor$，$H=kG(k e_1)$。则对整数 $1\le r\le R$，
$$
 \boxed{\quad
 \max\{\sqrt R,(RH)^{2/3}\}
 \le C B\left[
 (\log(2R))^{C}\sqrt{\mathcal B_r\mathcal K_r}
            + S\sum_{j\ge1} G(\max(r,j)e_1)
             \right].
 \quad}                                                               \tag{2}
$$
前一项使用普通链在随机首达点附近的势。矩估计保留了真实长柱的归一化，不以全格的远距幂界除以柱内的指数小量。

## 抽出两个远端

固定 $R$ 及横向点 $o$。在有限自由柱用 $u=(-N,o),v=(N,o)$ 的普通单份物理流链，按柱中二点函数归一。令 $L_x$ 为沿链访问点 $x$ 的次数，重复计入。先送有限自由柱两端至无穷，再令 $N\to\infty$，以下 $\limsup_*$ 总按此次序。对 $1\le r\le R$，确定权 $h$ 支于某个半径 $r$ 的格盒与柱的交，时间限制在 $[-R,R]$。置 $D=\sqrt{\mathcal K_r}\|h\|_2$，范数用计数测度。对每个整数 $l\ge2$，有
$$
 \boxed{\quad
 \limsup_*\mathbb E_{uv}\left|\sum_x h_x L_x\right|^l
 \le (Cl)^{Cl}\left[D^l+a_*^2\|h\|_1^2 D^{l-2}\right].
 \quad}                                                               \tag{3}
$$
只需证明 $h\ge0,D>0$。这里与[首达递推 (3)](passage.md)中逐步抽削弱参数的链步列律相同。给一条步列，在每点把所有已抽参数相乘。某点出现 $n$ 次时，按出现次序参数 $u_i$ 附带权 $u_i^{n-i}du_i$，其乘积变量的第 $j$ 阶矩为 $j!/(n+j)!$。配分比沿步列约消，只看各点的乘积变量。于是得到[普通配对步列权 (3)](twotrail.md)，端点参数初始均为一，局部停止计一次。

展开左侧，按 $l$ 个标签的重合分组。对 $d$ 个不同位置 $x_1,\ldots,x_d$，每处重数 $l_i\ge1$，$\sum l_i=l$，用[异色切口与有源重数 (3)–(4)](wirebubble.md)，如[单端链任意阶证明](eulermoment.md#从任意多点到算子范数)末节。每处切一次开链接合，利用 $L^{l_i}\le(l_i-1)!\,L e^L$，在 XY 展开 $s^1s^2$ 得双荷。于是 $\mathbb E_{uv}\prod_i L_{x_i}^{l_i}$ 由 $(Cl)^{Cl}$ 乘以下各项之和控制，
$$
 \frac{C_\Lambda(\sigma u+\sigma' v+\sum_i 2\sigma_i x_i)}
      {G^\Lambda_{uv}},
 \qquad \sigma,\sigma',\sigma_i\in\{-1,1\}.
$$
$C_\Lambda$ 是有限自由柱的 Fourier 矩，点名表示一枚单位荷，只需中性荷表。取 $N>2R$。

对分子用[真空交换 (3)](dipole.md)抽出 $u$ 的普通配对。与 $v$ 配对时直接消去分母。若与某一标记配对，再抽出 $v$ 的普通配对，允许配回同一标记。两对的系数满足
$$
 \limsup_*\frac{G^\Lambda_{ux}G^\Lambda_{vy}}{G^\Lambda_{uv}}
       =a_{\bar x}a_{\bar y}\exp[m(t_y-t_x)]\le C a_*^2 .
$$
这里 $x=(t_x,\bar x),y=(t_y,\bar y)$，用了 $mR\le1/10$ 和固定截面上的首投影。每个位置选择都在固定有限集内。余下的矩均非负。第一类中保留 $d$ 枚双荷。第二类中至多两处不再是双荷，可能各留一根普通腿或同一点的两腿均已抽掉。

对 $h_{x_i}^{l_i}$ 只留一次 $h_{x_i}$，其余至多 $\|h\|_2^{l_i-1}$。去掉各点不同的限制，按固定符号求和，每个完整的双荷给出 $\sum h_x z_x^2$ 或其共轭。余下普通腿处直接以模一估计，失去双荷的每个位置至多付 $\|h\|_1$。由 Hölder 和[荷二矩 (2)](hardycharge.md)，每枚完整双荷至多付 $(Cl)^C D$。若只失去一处，用 $\|h\|_1 D\le(\|h\|_1^2+D^2)/2$ 并注意 $a_*\le1$。因 $\|h\|_2\le D$，合并分组、符号及配对的 $(Cl)^{Cl}$ 个选择即得 (3)。

## 首达附近与远处分别计费

写 $i$ 为首次到零层的位置，$\sigma_0$ 为该步时刻，$z(n)$ 为位置。对任意零层确定点 $w$ 取 $h_x=G(x-w)\mathbf1_{\{|x-w|\le r\}}$，则 $D\le\sqrt{\mathcal B_r\mathcal K_r}$，$\|h\|_1/D\le C r^{3/2}$。先用 (3)，按所有 $w$ 求和后取 $l=\lceil 2+\log(2R)\rceil$ 次方根。因 $|B_R|(1+C r^3)$ 至多是 $R$ 的固定次多项式，
$$
 \limsup_*\mathbb E_{uv}\max_w \sum_{|x-w|\le r}G(x-w)L_x
       \lesssim (\log(2R))^C\sqrt{\mathcal B_r\mathcal K_r}.
$$
这就允许令 $w=i$。在距离超过 $r$ 的部分，负时间 $-j$ 处单次至多贡献 $G(\max(r,j)e_1)$，用[每层期望与可和支配 (4)–(5)](passage.md)，得
$$
 \limsup_*\mathbb E_{uv}\sum_{n<\sigma_0}G(z(n)-i)
 \lesssim (\log(2R))^C\sqrt{\mathcal B_r\mathcal K_r}
                     + S\sum_{j\ge1}G(\max(r,j)e_1)=:W .
$$
尾和由磁二点严格幂收敛，$W\gtrsim1$。

设 $f$ 为零层的任意确定非负权。用[改换终点鞅 (4)](visit.md)，在概率至少 $7/8$ 的事件上，直到首达（含当次）所有位置到 $f$ 的剩余读数至多 $C a_*\sum_y f_y a_y$。该证明对任意 $f$ 适用，因为首达之前停止于此终点集的局部项恒为零。选定 $N$ 及自由柱长均充分大，再由 Markov 保留一条同时满足势至多 $C W$ 的记录。沿它逐次用[单点删减 (3)](deletion.md)的零场版本，由增边将从削弱点到首达位置的核换成全格 $G$，得
$$
 \min_{w\text{ 在零层}}\sum_y G_{\rm cyl}(w,y) f_y
 \le C a_*\Big(\sum_y f_y a_y\Big)W .
$$
具体地，左端的有限柱读数在 $w=i$ 处至多为首达时的剩余读数，加上每个早先位置的剩余读数乘 $C G(z(n)-i)$ 之和。零层参数始终为一。固定 $R$ 有限个起点可一同取柱极限。

记 $d(y)$ 为到侧壁最外圈的距离加一。分别取 $f_y=d(y)^{-1/2},d(y)^{-2/3}$。由[距离权](profile.md)与[自选尺度 (4)](scale.md)，左边分别至少 $c,cH^{2/3}$，而 $\sum f_y$ 分别至多 $CR^{3/2},CR^{4/3}$。代入即得 (2)。

## 选取半径

$S\ge c$ 由[首达 (5)](passage.md)得到。先设 $S\le R^{1-\tau}$，取 $r=\lceil S^{1/(1-\tau)}\rceil$。两种幂界给
$$
 W\lesssim(\log(2R))^C r^{1-\varepsilon-\tau}+S r^{-\varepsilon}
       \lesssim (\log(2R))^C S^p.
$$
故
$$
 \max\{\sqrt R,(RH)^{2/3}\}\lesssim(\log(2R))^C B^{1+p}.              \tag{4}
$$
若 $S>R^{1-\tau}$，则 $B^{1+p}\ge R^{2-2\tau-\varepsilon}$。此幂大于 $1/2$ 且大于 $2(1-\varepsilon)/3$，又 $H\lesssim m^\varepsilon\lesssim R^{-\varepsilon}$，所以 (4) 仍成立。

由[一荷首投影 (2)](scale.md)，$B\le C R^2 m H$。在 (4) 的第一项用 $H\lesssim m^\varepsilon$ 得第一个指数。第二项先约去 $H^{2/3}$，得到
$$
 1\lesssim (\log(2R))^C R^{2p+4/3}
                       m^{1+p+\varepsilon(p+1/3)} .
$$
若 $m>1/(10R)$ 则直接成立，因两个指数都至少一。吸收对数，最后用[整数荷凸性](../lee/spectrum.md)得 (1)。临界性用于两种全格幂界及距离权的自由盒下界。证明没有把同一份流的访问次数当作两副本交换后的访问次数，也没有给出荷数上的超线性增益。
