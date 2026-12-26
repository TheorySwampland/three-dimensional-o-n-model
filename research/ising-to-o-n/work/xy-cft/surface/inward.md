# 对任一远处同号团的内盒磁模板

**条件定理，研究推导待复核。** 三维临界零场自由 XY，取[非零全格距磁极限](../normalization.md)以及[整格中间正场压强检验](../wall.md)。按[一次小压强](warm.md)可用[自由环硬端替换](../winding/replace.md)。不需要反演或应力可见。这里把[同号内团与外模板](../winding/group.md)的几何倒过来。远团可任意围住内盒，也可以延伸到每个预定倍数以外。

写 $C(B)=E z^B,\ a_r^2=C(0-re_1)$，其中 $z_x=e^{\mathrm i\theta_x}$，位置表按整数荷相加。$Q_r$ 为中心零点、半径 $r$ 的格点立方体。对每个固定 $k\ge1$ 和 $L\ge1$，有常数 $D,H,C_*>0$ 如下。给 $k$ 枚正腿 $B$ 全在 $Q_{Hr}$ 外，$r\ge1$。令
$$
                   h_B(l)=C_{Q_l}(B),\qquad f_B(T)=C(B-T),
$$
下标表示把所列点全部固定为角零。$h_B(l)$ 同样可只锁住 $\partial Q_l$，只须 $B$ 在盒外。在 $Q_{Lr}$ 内选任意 $k$ 个点 $T$，有
$$
 \boxed{\qquad
       c\,\delta^D h_B(r)
               \le a_r^{-k} f_B(T)\le C_* h_B(r)
                   \qquad(1/r\le\delta\le1).
          \qquad}                                                   \tag{1}
$$
左端要求 $T$ 两两距离至少 $\delta r$，右端允许完全重合。$B$ 的位置之间没有任何分离要求。

对任意两种固定正倍率，$h_B$ 在这两处的值也可比，只须按倍率增大所需外端距离常数。证明用同一个 $T$ 及固定倍率下 $a_r$ 的可比性即可，因而可与 (1) 同时按 $k$ 归纳。

## 一次移动和有限位置的粗界

在归纳中扩大所需的 $H$ 不影响结论。以下几何里的固定倍数可以依赖 $L$。设 $T_*$ 为 $Q_{Lr}$ 内任一互离至少 $\delta r$ 的表。在任意固定倍数的盒中，有
$$
         r^{-3k}\sum_{\operatorname{sep}(T)\ge\delta r} f_B(T)
                         \le C \delta^{-D_0} f_B(T_*).              \tag{2}
$$
证明按[平均移动](../winding/group.md#将有间隙的平均移到确定位置)。在 $B$ 选一枚 $b$，其余为 $B'$。固定已有 $k-1$ 个互离负端 $V$，以 $B'-V$ 作背景，写
$$
                    K(u,v)=C(B'-V+u-v)/C(B'-V).
$$
当 $u,v$ 均在所用固定倍数的盒中且离 $V$ 至少 $\delta r$，有
$$
   c\,\delta^{D'} G(u,v)\le K(u,v)
        \le G(u,v)+ C\delta^{-D'}a_r^2 ,
                 \qquad G(u,v)=C(u-v).                            \tag{3}
$$
事实上按 $u$ 的实际伙伴分组，上界除直配项之外只需
$$
        \sum_{z\in V} G(u,z)
                  \frac{f_{B'}(V-z+v)}{f_{B'}(V)} ,
$$
由归纳假设及 $G(u,z)\lesssim\delta^{-2}a_r^2$ 即够，$k=1$ 时和为空。下界对转置核取相同上界，使用 $K(u,v)K(v,u)\ge G(u,v)^2$ 以及盒内 $G(u,v)\gtrsim a_r^2$。所用普通核界来自[两尺度界](../../infrared/scale.md)与正则变化。

取一张与 $V$ 保持同一间隙的可选点表 $E$ 及目标 $y$，用[背景二访 (4)](../winding/quorum.md#用一访和二访消去局部权)从 $b$ 到 $y$ 得
$$
 \left(\sum_{z\in E} K(b,z)\right)^2
  \le 4 K(b,y)\sum_{z\in E}\frac{K(b,z)}{K(z,y)}
                                       \sum_{t\in E}K(z,t)
  \le C\delta^{-2D'}r^3 K(b,y)\sum_{z\in E}K(b,z).
$$
末步是 (3) 加普通二点行和。乘回背景后，将原有 $k$ 个平均逐次移动至另外 $k$ 座从原盒外及目标盒外选出的互离小盒，再逐次移至目标表，即有 (2)。辅助盒可放在固定扩大倍数内，只是为使用 $k-1$ 阶结论需再放大 $H$。若 $\delta r$ 在有界范围，直接使用最小整格间距一。

需要一个与 $B$ 距离完全无关的初始粗界。任一固定大盒 $D=Q_{Cr}$ 内，令 $J=\max_{T\in D^k} f_B(T)$。则
$$
                  J\le C' r^{b_k} f_B(T_*)                         \tag{4}
$$
对 $D$ 内任一 $T_*$ 成立。事实上从取到 $J$ 的表开始，每次把一个 $x$ 改成 $y$。由[双副本乘积下界](../../infrared/charged.md#证明)
$$
       f_B(T-x+y)\, C(B-T-x+y)
                            \ge f_B(T)^2 G(x,y)^2 .
$$
左边第二个因子按新增正端 $y$ 的[实际伙伴分组](../stress/ring.md#保留真实配对)，至多 $(k+1)J$，因为删去一对后余下的是同一 $B$ 对 $D$ 内的 $k$ 枚负腿。即使两点同址也可保留标签，或直接约去同址异号对。由 $G(x,y)\gtrsim r^{-2}$，对 $f_B/J$ 至多作 $k$ 次带幂下界的平方，得 (4)。若把这一步换成 $J\le1$，$B$ 可无限远移会妨碍后面的初值吸收。

## 向外走的一串薄层

固定 $1\le L_0\le 4L+10$。从 $l_0=\lceil L_0 r\rceil$ 向外走到 $(L_0+1)r$ 以内。对当前半径 $l$，取 $s_0\le s\le c r$，在厚带
$$
           E(l,s)=Q_{l+s}\setminus Q_{l-s-1}
$$
中有
$$
        h_B(l)\le C(r/s)^{6k}(r^3a_r)^{-k}
                      \sum_{T\in E(l,s)^k} f_B(T).                  \tag{5}
$$
这正是[薄层替换 (6)](../winding/group.md#一层上允许碰撞的费用)。将 $\partial Q_l$ 分片，硬盒递归只用到明腿远离全部选择的小盒，没有要求明腿位于层内。此处 $B$ 在层外仍然符合。需 $s_0$ 充分大固定。若仅有有界 $r$，直接在 (4) 中用 $D\supset Q_{16l}$ 及[整盒硬端替换 (2)](../winding/replace.md#结论)即可。最小几个不能用硬端替换的尺度，可把 $l$ 放大到阈值后用单调性，并预先增大 $H$。

对 (5) 右端去掉前面的 $C(r/s)^{6k}$，分两部分。间距至少 $\epsilon r$ 的用 (2)，同时要求目标表间距至少 $\delta r$，代入 (2) 的是 $\min(\epsilon,\delta)$。余下部分满足
$$
   (r^3a_r)^{-k}\sum_{\substack{T\in E(l,s)^k\\
                         \operatorname{sep}(T)<\epsilon r}} f_B(T)
                        \le C\epsilon h_B(l+2s)
                           \qquad(1/r\le\epsilon\le1).              \tag{6}
$$

确实与该文 (7) 相同，在更**外**的半径 $l+2s$ 条件化，把 $z^B$ 换成模至多 $h_B(l+2s)$ 的内表读数。对相近两标签用 $O(\epsilon^{-3})$ 个半径 $O(\epsilon r)$ 的盒覆盖，分别将两点求和扩成小盒与 $E(l,s)$ 的交，均用非负荷矩。按真实零场 Wick 及 Hölder，每个小盒的和除以 $r^3a_r$ 后固定阶范数至多 $C\epsilon^2$，其它标签只付常数。故损失为 $O(\epsilon)$。这一步不在固定外角下对内盒使用零场 Wick。

令 $s_j=\lfloor c2^{-j}r\rfloor,\ l_{j+1}=l_j+2s_j,\ \epsilon_j=\epsilon_0 2^{-(6k+2)j}$。取 $c$ 充分小保证全部位置留在所需范围。只要 $s_j\ge s_0,\ \epsilon_j r\ge1$，(5)、(6) 给
$$
    h_B(l_j)
       \le C2^{b j}\delta^{-D_0}a_r^{-k} f_B(T_*)
                          +2^{-1-2j}h_B(l_{j+1}),
$$
其中 $\epsilon_0$ 取足够小固定，$b$ 有限。可走 $N\gtrsim \log r$ 步。末项系数至多 $2^{-N^2}$。由整盒硬端替换后用 (4)，有
$$
                h_B(l_N)\le C r^{b_k}a_r^{-k} f_B(T_*).
$$
所用 $D$ 包含 $Q_{16l_N}$，仍是固定倍大。代回得
$$
             h_B(\lceil L_0r\rceil)\le
                   C\delta^{-D_0} a_r^{-k} f_B(T_*) .              \tag{7}
$$

## 恢复上界

取 $L_0=1$ 即得 (1) 下界。对任一 $T$ 落在 $Q_{Lr}$ 中，在 $\partial Q_{\lceil4Lr\rceil}$ 条件化，两侧条件独立，各自用全正边界值控制，故
$$
           f_B(T)\le C a_r^k h_B(\lceil 4Lr\rceil).
$$
这里内团 $T$ 的全正上界为 $C a_r^k$，由[内团硬替换 (1)](../winding/group.md)及普通 Wick 对固定比例分离的两组点使用即可，允许同号点重合。再在 (7) 取 $L_0=4L$，目标表 $T_*$ 选在 $Q_{r/4}$ 内固定比例互离。对该表改在 $\partial Q_r$ 条件化，同理有 $f_B(T_*)\le C a_r^k h_B(r)$。这就给出 (1) 上界。若 $r$ 有界到无法安放分离表，可令 $T_*$ 全在零点，用 (4) 和有界半径上的 $a_r\asymp1$，并直接给定 $Q_r$，同样成立。完成归纳。
