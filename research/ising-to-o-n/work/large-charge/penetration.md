# 硬端贯穿给出的一臂下界

在三维最近邻铁磁 XY 取 $\beta_\chi$，记全格自由态点积、体和及平面和为
$$
 G(x)=\langle s_0\cdot s_x\rangle,\quad
 X_R=\sum_{Q_R}G,\quad Y_s=\sum_{x\in Q_s,\ x_1=0}G(x),\qquad
 Q_j=[-j,j]^3\cap\mathbb Z^3 .
$$
$W_j$ 为 $Q_j$ 外全部角度锁到零时的中心磁化，包括 $j=0$。记 $T=\mathcal T_R$ 为长 $2R+2$、横向半径 $4R$ 的自由侧壁标准柱曲率。下文常数只依赖临界模型。

## 结论

设 $r=\lfloor R/16\rfloor$，$W=W_{\lfloor r/4\rfloor}$，
$$
 S=\frac{R^2 W^2}{T},\qquad
 B=1+\sum_{j=1}^R G(je_1),\qquad \overline W=\frac1r\sum_{j=0}^r W_j .
$$
则对 $R\ge 128$，
$$
 \boxed{\displaystyle
 S\ge c,\qquad
 Y_s\le C\left[
 S^2(B+\overline W/W)+s^2 W^2\right]\quad (1\le s\le r/4).}             \tag{1}
$$
$Y_s$ 可直接取全格读数。$B\le C\log(2R)$，$\overline W$ 保留了贯穿路在首达前靠近出发端的代价。

特别地，若 $T$ 创历史纪录，置 $H=X_R/R^2$，则
$$
 \boxed{\displaystyle
 W^2\ge c\min\left\{
 \frac{H^{4/5}T^{3/5}}{R^{7/5}},
 \frac{H^{2/3}T}{R^{5/3}},
 \frac{(HT)^{2/3}}{R^{4/3}\log^{1/3}(2R)},
 \frac{\sqrt H\,T}{R^{3/2}\sqrt{\log(2R)}}
 \right\}.}                                                             \tag{2}
$$
这些界与 $W^2\ge cT/R^2$ 可同时使用。例如由 $T\le C R$、$H\le C$，(2) 给出 $W^2\ge c H^{4/5}T/R^{9/5}$，在 $H$ 有正常数下界的纪录上有幂次增益。证明将[首达时的终点改换](profile.md)用于两个硬端之间的开放路径，在每个历史中直接读取带源横向核。

## 把侧壁移到终点

记 $D=Q_{4r}\setminus Q_r$，在其内、外侧各接零角固定端。删去两端以后，记由内、外端带来的纵场分别为 $u,v$，每条出界键贡献 $\beta_\chi$。写 $b=u+v$，$K=K_b$ 为 $D$ 上横向正弦核，$T_0=u^\mathsf T K v$。则
$$
 T\le C T_0 .                                                            \tag{3}
$$
事实上将标准柱第一端场分为有界个横向半径 $r$ 的贴片。由[分片次加](../lee/series.md)逐片估计。把每片看成位于时间零的固定端，补足其周围自由立方盒，然后把其中心的 $Q_r$ 全锁到该端，$Q_{4r}$ 以外全锁到另一端。另一原端与贴片的距离超过 $4r$。由[相位 Rayleigh 比较](../lee/phase/rayleigh.md)这只会增大每片曲率，所得正是上述环带曲率。贴片未覆盖的原第一端外腿在单片估计时已去掉。

中间读取面为 $F=\{x:|x|_\infty=2r\}$。在这个环带中按[首击递推 (1)](../lee/phase/stop.md)从 $u$ 出发，终止质量用 $v$，总权为 $T_0$。归一化后记为 $\mathbb P$。每步记当前位置 $z_\alpha$ 及本次跳步前的削弱参数 $p^\alpha$，写
$$
 K_p=K_{p b}\quad\text{在边强度}\quad \beta_\chi p_i p_j\quad\text{下},\qquad
 U_w(p,z)=\sum_y K_p(z,y)p_y w_y .
$$
记 $\tau$ 为首次到达 $F$ 的时刻，$i=z_\tau$。对 $\alpha\le\tau$ 有 $p^\alpha_y=1$ 于 $F$ 上。由横向核随源不增、Ward 等式及磁化增边比较，
$$
 U_v(p^\alpha,z_\alpha)\le m_{p^\alpha}(v)_{z_\alpha}\le W,\qquad
 m_{p^\alpha}(b)_y\le W\quad(y\in F).
                                                                            \tag{4}
$$
第一式只保留远端场后，位置到该端仍至少有 $2r$。第二式则用两个端都在距离 $r$ 以外。

## 首达前的访问数

对 $z\in D$ 令 $V_z$ 为全过程访问次数。任意步到达 $z$ 时，原终点的剩余质量满足
$$
 U_v(p,z)\le C p_z\,m_{\mathbf1}(v)_z .
$$
确实，先在 (4) 第一式中只保留 $v$。对该磁化应用一次首击递推，每个邻点后缀的磁化用未减弱值控制，未减弱邻点的磁化至多为 $C m_{\mathbf1}(v)_z$，由接到公共幽灵点后的[点积三角不等式](../infrared/charged.md)及单键下界得到。直接停止项中的 $v_z\le C m_{\mathbf1}(v)_z$ 也由单键下界成立。另一方面若将终点改在 $z$，立即停止项至少 $c p_z$，因一次局部降权的配分比有一致正下界。对所有前段求和得
$$
 T_0\,\mathbb E V_z\le C m_{\mathbf1}(v)_z\,(K u)_z
       \le C m_{\mathbf1}(v)_z\,m_{\mathbf1}(u)_z .                       \tag{5}
$$
$F$ 上至少有一次访问，故 (3)–(5) 先给 $S\ge c$。

对 $\alpha<\tau$，令 $k_\alpha=2r-|z_\alpha|_\infty$。由全格轴向压缩 $G(z_\alpha-i)\le G(k_\alpha e_1)$。设
$$
 Z_*=\sum_{\alpha<\tau}G(k_\alpha e_1).
$$
在 $k\le r/2$ 的层上 (5) 中两个磁化均至多为 $W$。其余层 $G(k e_1)\le C/r$，而出发端的磁化上界可取 $W_{r-k-1}$，另一端仍可取 $W$。每层点数为 $O(r^2)$，故
$$
 \mathbb E Z_*\le C S(B+\overline W/W).
$$
取 $J=C_1 S(B+\overline W/W)$，常数充分大使事件 $\mathcal A=\{Z_*\le J\}$ 的概率至少为一半。

## 全格初值和终点改换

每个 $i\in F$ 选择一个包含它的立方体面，在该面内取从 $i$ 向两坐标各一侧延伸 $s$ 格的正方形 $D_i$，使它留在 $F$ 上。全格对称性给 $\sum_{y\in D_i}G(y-i)\ge Y_s/4$。在 $i+Q_{\lfloor r/2\rfloor}$ 中，自由盒点积与全格点积之差的绝对值至多 $W^2$。为证，将盒外自旋条件化，用[全对齐上界](../ising-ii/annulus/twist.md)将全格值放大至正边界值。正边界下的横向核与纵向截断核均不超过自由盒的零场单分量二点，见[正场比较](../lee/phase/stop.md)，而两个磁化均至多 $W$。自由盒可增边至 $D$，再用同一正场比较 $2K(i,y)\ge G_D(i,y)-m_i(b)m_y(b)$，得到
$$
 Y_s\le C\sum_{y\in D_i}K(i,y)+C s^2W^2 .
$$
按[单点删减 (3)](deletion.md)，每次只降低 $p_{z_\alpha}$。该式对目前的非齐次场仍成立，因为证明只用非负场、降权单调性及单次配分比下界，后者只需场强有统一上界。由零场增边，删减式的第二个核至多是 $G(k_\alpha e_1)$。故逐条历史上
$$
 Y_s\le C s^2 W^2+C U_{\mathbf1_F}(p^\tau,i)
     +C\sum_{\alpha<\tau}G(k_\alpha e_1)U_{\mathbf1_F}(p^\alpha,z_\alpha).   \tag{6}
$$
特别是即使一条轨迹反复靠近出发端，$s^2W^2$ 项也只在初始时付一次。

乘 $\mathbf1_{\mathcal A}$ 后对原路径律取期望。在任一步及首达时，将原终点所余权重用 (4) 放大至 $W$。对首达项改用 $F$ 上的停止权后，所余全部未归一化路径权为 $u^\mathsf T K \mathbf1_F\le C R^2 W$。对较早项，沿前段累计 $G(k_\alpha e_1)$，本步计入后仍不超过 $J$ 才保留此步，否则置零。该截断只读此前及当前的信息，在 $\mathcal A$ 上所有所需项均保留。改用 $F$ 上的停止权后，每条到 $F$ 的完整路径累计计重至多 $J$，故早期项总权至多 $J u^\mathsf T K\mathbf1_F$。这些非负求和也可先按路径长度截断。因而
$$
 Y_s\le C s^2 W^2 + C\,\frac{R^2W^2}{T_0}(1+J).
$$
代入 (3) 和 $S\ge c$ 即为 (1)。

## 尺度选择

由[滑动红外界](../infrared/scale.md)和逐坐标压缩，$Y_s\ge c s H$，且 $H\le C$。选取 $s\asymp\min\{R,H/W^2\}$，比例常数充分小，即可吸收 (1) 中 $s^2W^2$；若该取值不足一则 $W^2\gtrsim H$。在后一情形 (1) 的 $W^2\ge cT/R^2$ 同时成立，从而
$W^2\gtrsim (HT/R^2)^{2/3}$，这里用 $W\le1$。其余情形均有
$$
 H\min\{R,H/W^2\}\le C S^2(B+\overline W/W).                          \tag{7}
$$
在纪录点，由[正边界上界](../os/vector/twist.md)及临界红外估计，对 $1\le j\le r$ 有 $W_j^2\le C T/j$，小半径用 $T\ge c$。故 $\overline W\le C\sqrt{T/R}$，且 $B\le C\log(2R)$。对 (7) 左侧取较小的一项，右侧放大为较大的一项乘二，四种组合分别解出 $W^2$ 的下界即得 (2)。

若置 $h_*M(h_*)=T/R^3$，强一臂下界 $W\gtrsim M(h_*)$ 等价于 $S\gtrsim\chi_T(h_*)/R$，其中 $\chi_T=M/h$。这里仍未达到该界。临界输入在于滑动红外比较、$G(ke_1)\lesssim 1/k$ 与 $T$ 的全尺度下界。
