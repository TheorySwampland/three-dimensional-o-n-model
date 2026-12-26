# 每一条物理伸缩轨道上的有限总增量

**条件定理，研究推导待复核。** 三维最近邻自由 XY 在 $\beta_\chi$。采用[同一磁场决定的有限直臂 (7)](../selection/contact.md#同一磁聚点的有限臂)及[所有方向条带率 (5)](../comparison/tilted.md#条带率由磁聚点决定)。额外输入只有[有限臂下界 (8)](../selection/pulse.md#幂次下界和全时间窗)，本页没有构造其所需的运动表。与[平静窗的结论](quiet.md)不同，这里允许任意磁场聚点，整条轨道上不要求平静。

## 量和次序

令 $P$ 为方差单位的磁场聚点，$S_tP$ 表伸缩 $e^t$ 再归一。沿任意实现 $s_i\to\infty$，$Y_{s_i}\to P$。写
$$
 \begin{aligned}
     z_P(t)&=Z_{S_tP}(2),&
     f_{P,v}(t)&=e_{S_tP}(v)/v-z_P(t),\\
     h_P(t)&=\lim_{v\downarrow0} f_{P,v}(t),&
     B_P(t)&=\pi\int_0^t h_P(u)\,du .
 \end{aligned}
$$
$Z$ 是磁矩形率，$e$ 是单位物理半径的直臂极限。这里 $Y_s$ 为磁场律，带括号的 $Y(t)$ 仍表示原格直臂总量。取定 $b_0>0$ 充分小，$b_j=2^{-j}b_0$。使用[真实的双肩势](../modular/fillet.md#公式) $M_b$、[实角](../selection/transport.md#读数) $U_b$、幂平均 $H_b$、[径向次序 (5)](slide.md#半径方向的次序)中的 $\mathcal G_b(t)=G_b(e^t)$。设 $I$ 是任意固定紧区间。则
$$
 \boxed{\begin{aligned}
     & h_P(t)\ge0,\qquad \int_{\mathbb R} h_P(t)\,dt\le C,\\
     & \lim_{b\downarrow0}\limsup_i
             \int_I|\mathcal G_b(s_i+t)-h_P(t)|\,dt=0 .
 \end{aligned}}                                                     \tag{1}
$$
$C$ 与 $P$ 无关，每个点允许 $h_P(t)=+\infty$。在磁场聚点与 $t$ 的乘积上，$h_P(t)$ 下半连续。对任一实现，总可以再取子列，使有单一 $|m|\le C$，对 $V_b(x,y)=M_b(e^x,e^y),U_b(x,y),H_b(x,y)$ 三种选择同时成立
$$
 \boxed{\quad
      \lim_{b\downarrow0}\limsup_i
        \sup_{x,y\in I}
            \left| V_b(s_i+x,s_i+y)-m-\tfrac12[B_P(x)+B_P(y)]\right|
                    =0 .
 \quad}                                                             \tag{2}
$$
这里先固定开角再送格距。下一步用[有隙试验的势值](potential.md)证明 $m$ 只依赖磁场。

## 固定角以后的一致上盖和下盖

设额外输入为
$$
       \liminf_{s\to\infty}(F_v(s)-X(s))\ge-C v^\gamma
                 \qquad(0<v\le v_*,\ \gamma>0) .                   \tag{3}
$$
取任一固定紧支双标签试验，包括[三档半径](../fixed/kernel.md#三档半径)。令 $v_k=e^{-k}$，$\epsilon_k=\eta v_k^{16}$，$\eta$ 取固定充分小。按[局部输运 (2)](local.md#结论)，对某一足够大的固定 $k_0$，有
$$
           \sup_{k\ge k_0}\limsup_{s\to\infty}
                             |M(s,\epsilon_k)|<\infty .              \tag{4}
$$
确实上界由开角单调及固定角的[局部上盖 (1)](local.md#结论)。下界在 $s-D(k-k_0)$ 读 $\epsilon_{k_0}$，每长 $D>16/c$ 对数线性地缩小一档，读到 $s$。在第 $l$ 档按 (3) 和输运只付 $C D(v_l^\gamma+\sqrt{v_l})$，可求和。对每个给定的 $k$ 只需有限步，故可以先送 $s\to\infty$。初值有与 $k$ 无关的下界。

这也给未经卷积的角势
$$
       \sup_{0<b\le b_0}\limsup_{s\to\infty}
            \sup_{x,y\in I}|M_b(e^{s+x},e^{s+y})|\le C_I .        \tag{5}
$$
先取 $\epsilon_k\le b$，则幂平均被 $M_b$ 上盖。由[单半径变分 (1)](../modular/fillet.md#公式)，向任一坐标的正方向移动，负增量由相应区间上的 $\tfrac\pi2(\mathcal G_{b_0})_-$ 支付，因为 $\mathcal G_b\ge\mathcal G_{b_0}$ 而作功非负。该固定角的负部在任一固定长度窗口上一致可积，指积分有共同有限上界，见[固定半径的单肩估计](local.md#两个任意紧比半径)。因此在 (4) 取比 $s$ 早一个固定长度的中心，使所有标签都在目标坐标以前，再移到所需位置。上界仍由固定角取得。特别地，对任何一只固定的小角，(5) 的对角上盖和下盖可在所有充分晚的半径上用同一常数，只有起点时间依赖角度。

## 总量与径向极限

由[有限直臂的移动半径结论](../selection/contact.md)和[条带率的全方向极限](../comparison/tilted.md)，固定 $v>0$ 时
$$
 F_v(s_i+t)-X(s_i+t)\longrightarrow f_{P,v}(t)
$$
在每个紧时间段上一致。把任一移动 $t_i\to t$ 代入两式即可，连续性由同一列对角逼近。故 $f_{P,v}$ 随 $P,t$ 联合连续。由凹性 $f_{P,v}$ 在 $v\downarrow0$ 时上升，(3) 保证 $h_P\ge0$。这也证明下半连续性。

把[输运 (2)](local.md#结论)在 $s_i+I$ 上积分，只留 $[\Sigma(F_v-X)]$ 及误差，$0<\epsilon_k^{1/16}\le v$。先令 $i\to\infty$，由 (4)，
$$
              \frac\pi2\int_I[\Sigma f_{P,v}]_t\,dt
                            \le C+C|I|\epsilon_k^{1/32} .
$$
$C$ 对区间长度一致。先送 $k\to\infty$，再送 $v\downarrow0$，用单调收敛，最后放大 $I$。标签两份总质量为二，故有 (1) 的第一行。

为证第二行，先对任意非负 $\psi\in C_c^1$ 用[局部反向割线 (3)](../selection/near.md#不含整盘增量误差的反向比较)。在 $b=\pi/n$ 时选 $v=b^8$，得到
$$
 \limsup_i\int\psi(t)
          [\mathcal G_b(s_i+t)-h_P(t)]\,dt\le C_\psi\sqrt b .         \tag{6}
$$
按开角的径向次序，用相邻两只 $\pi/n$ 夹住，对一切小 $b$ 同样成立。

再证明下界。记 $\mathcal U_\lambda$ 为[单肩误差](../modular/solo.md#误差)，$\mathcal L(b)=1+\log(1+|\log b|)$。在每个时间窗 $J=s+I$ 上，
$$
              \sum_{j=0}^n\int_J\mathcal U_{2b_j}(t)\,dt
                                      \lesssim_I 1+\log(1+n).        \tag{7}
$$
确实使用[原始函数 (1)](../modular/variation.md#单个开角)，以非负光滑函数覆盖该窗并分部积分。[局部估计 (7)](local.md#在一张固定表内吸收双臂误差)的一倍臂及角幂读数控制原始函数和小角幂项，三种有正幂的余量求和均有界。远处的角权关于 $j$ 求和至多 $C\mathbf1_{\theta\ge b_n/64}$，用同处的 $Y^{\rm ret}_{b_n/64}$，窗口上只付 $C_I\mathcal L(b_n)$。

[半径方向 (3)](../modular/angle.md#半径方向)与[硬截角 (8)](local.md#真实割线少掉的小角)给
$$
       \int_J(\mathcal G_{b_j}-F_{w_j}+X)_-
            \lesssim_I b_j^{1/32}+4\int_J\mathcal U_{2b_j},
                 \qquad w_j=b_j^{1/16}.
$$
对 $n\le j\le2n$，有 $\mathcal G_b\ge\mathcal G_{b_j}$ 当 $b\le b_{2n}$，又 $F_{w_j}\ge F_{w_n}$。因此
$$
  \limsup_i\int_I(\mathcal G_b(s_i+t)-h_P(t))_-\,dt
        \le \int_I(h_P-f_{P,w_n})\,dt+
              C_I\left[b_n^{1/32}+\frac{1+\log(1+n)}n\right].
$$
令 $n\to\infty$，即得负部结论。再在 (6) 取覆盖 $I$ 的固定函数，负部用稍大的支撑区间，便得正部结论。未在移向小角时假设整份 $Y$ 局部有界。

## 移动两只实际半径

在任意含零的固定紧区间 $I$，由[异号作功的求和 (4)](reverse.md#任意有限个角档)，有
$$
       \sup_k\limsup_i\sum_{j=0}^k
          \int_I\sup_{y\in I}
                 W_{b_j}(e^{s_i+x},e^{s_i+y})\,dx\lesssim_I1 .
$$
右边使用 (5) 和 (1) 第二行，固定首角的径向负部仍由固定窗上盖控制。对所有整数端点区间和 $j$ 取同一子列，使各积分及 $M_{b_j}(e^{s_i},e^{s_i})$ 分别收敛。于是
$$
        \lim_{j\to\infty}\lim_i\int_I\sup_{y\in I}
                         W_{b_j}(e^{s_i+x},e^{s_i+y})\,dx=0          \tag{8}
$$
对整数端点成立，其余固定区间用上极限。对角势的各极限随 $j$ 不增，且由 (5) 有共同下界，记极限的极限为 $m$。

由单半径变分，从对角原点沿两个坐标段走到 $(x,y)$。用 (8) 和 (1)，得 (2) 在 $b=b_j$ 时的双肩势版本。对任意中间角用相邻档的单调夹逼，实角用 $M_b\le U_b\le 2M_{2b}-M_b$。幂平均还需处理趋零的积分下端。用[固定角局部界 (1)](local.md#结论)的 $C_I\mathcal L(b)$ 作支配，在每只固定 $b$ 上先送 $i$。所得被积项对每个 $z\in(0,1)$ 的上极限由 (5) 的统一常数控制，然后按 $p z^{p-1}dz$ 在 $b\downarrow0$ 时再作一次支配收敛。即得 (2) 最后一项。
