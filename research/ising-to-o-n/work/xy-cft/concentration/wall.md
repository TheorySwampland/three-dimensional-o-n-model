# 闭合外部下整盒高频的定量传递

**条件推导，待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$。假设[标准柱曲率](../../os/vector/twist.md)一致有界，无需标度极限。以下把[六条短方臂](../screen/crossbox.md#中间的六个截面)的定性消失改成定量估计，源可有固定比例大小。关键顺序是先在**同一张图**改用六枚截面的联合测试，再恢复根部小段侧墙，最后才作分片乘积比较。这样不会把修补的误差乘以狭缝倒宽的指数。

## 两个半径

所有长度以 $R$ 格步为单位，$Q_t$ 暂指格半径 $\lfloor tR\rfloor$ 的立方体。固定 $0<\beta<r<s$。令 $U$ 读 $Q_\beta$ 内全部真角，$|U|\le1$，定义
$$
       m_{r,s}(U)=E^{\rm free}_{Q_s}|E[U\mid\partial Q_r]|,\qquad
       m_{r,\infty}(U)=E|E[U\mid\partial Q_r]| .
$$
两式的内核相同。取离 $Q_\beta$ 固定比例距离的一张坐标面，记 $\mathcal H$ 为面及背对 $Q_\beta$ 的完整半空间，反射范数在**未改图**中计算。若
$$
          \|E[U\mid\mathcal H]\|_2\le e^{-\lambda},
                              \qquad 1\le\lambda\le R ,
$$
则
$$
       \boxed{\quad
           m_{r,s}(U)+m_{r,\infty}(U)
                      \le C\exp\{-c\log^{3/2}(2+\lambda)\}.
       \quad}                                                       \tag{1}
$$
只用任意负幂时，后面的递推只须固定有限层。常数允许依赖这些固定比例和柱曲率界。

## 带内核预测的小删边误差

以下半径均在一固定正紧区间。先取
$$
          \beta<r'<s'<v<u<r<s
$$
相邻间隔至少 $g$，其中 $s=\infty$ 时忽略末项，$0<g<c_0$。$J=\partial Q_v$。考虑两张只在 $Q_v$ 外部相异的图，$P_1$ 由 $P_0$ 删去一些键得到，改动前后均含 $Q_v$ 的全部内部边。删键集位于固定条数、每条长 $O(R)$ 的直线段的 $\gamma R$ 邻域，$0<\gamma\ll d\le g$，$\gamma R$ 充分大。$H$ 模至多一，支于 $Q_v$ 的严格外部。删键距 $J$ 和 $H$ 均至少 $dR$。则当 $\gamma^{2\epsilon}d^{-1-2\epsilon}\le c_1$ 时，
$$
  |E_{P_0} U H-E_{P_1} U H|
         \le e^{C g^{-2}}\gamma^{2\epsilon}d^{-1-2\epsilon}
                                              m_{r',s'}(U).          \tag{2}
$$
$\epsilon>0$ 来自[删一小盒的严格幂](../smoothing/strip.md#接线后删去远处小盒)。只需删键到下文的内部切口也有该间距，本页的改动均满足。

给出常数。用 $O(\gamma^{-1})$ 只半径 $O(\gamma R)$ 的小盒覆盖改动。每步在联合记录 $D=(J,\operatorname{supp}H\text{ 上的角})$ 上相对密度上界的对数至多 $C(\gamma/d)^{1+2\epsilon}$，于是
$$
                  (P_0)_D\le e^\zeta (P_1)_D,\qquad
                  \zeta=C\gamma^{2\epsilon} d^{-1-2\epsilon}.
$$
同样的估计允许先同时删掉另一组键，用于其端点与当前改动相隔 $dR$ 时的记录。所有比较由增边单调性回到原图的标准柱。

取 $G$ 为 $s',v$ 正中间的立方穿壁键，$B_G$ 为删边的未归一 Boltzmann 因子。令
$$
        V(J)=E_{P_1}[B_G\mid J]/E_{P_1} B_G ,
                \qquad E_{P_1}V=1 .
$$
内部条件核 $E[U\mid J]$ 在两图上相同，有
$$
                 |E[U\mid J]|
                          \le e^{C g^{-2}} m_{r',s'}(U)V(J).
$$
确实先在 $\partial Q_{r'}$ 取条件预测，对 $\partial Q_{r'}$ 和 $J$ 的联合律，删去 $Q_{s'}$ 的出边和 $G$ 两道切口，所得边缘独立，第一端为 $m_{r',s'}$ 所用自由边缘，第二端为 $V$ 倍原边缘。每道切口分成 $O(g^{-2})$ 个直径远小于 $gR$ 的片，用[删边比较](../../ising-ii/annulus/twist.md#任意记录与删边集合)和[分片计数](../entropy/log.md#面片的四段移动)即得所写系数。

两图预删 $G$ 后对其端点使用上界，测试加回 $G$ 的正因子 $B_G^{-1}$，得 $E_{P_0} V=E_{P_0}B_G/E_{P_1}B_G\ge e^{-\zeta}$。故
$$
             \int V\,|d(P_0)_D-d(P_1)_D|
                     \le 2e^\zeta-1-e^{-\zeta}\le C\zeta .
$$
这就是[加权删除](../screen/crossbox.md#两次用到的细管删边)，在此保留间隙的依赖及 $m_{r',s'}(U)$，证明 (2)。$U$ 的支撑只须在 $\partial Q_{r'}$ 内，不必是 $o(R)$ 格。

## 真截面先合并

取 $0<\eta\ll\delta\ll g$，$\eta R$ 充分大。起始图为全格加 $Q_s$ 的穿壁删边，$s=\infty$ 时不删。暂取模一的 $H$ 只依赖 $\partial Q_r$。以 $Q_u$ 为核心，每面向外接一条长度 $8\lfloor\delta R\rfloor$、横截面等于原面的短方臂。侧墙指各臂在两条横轴上出臂的键，截面 $C_i$ 在臂根外 $4\lfloor\delta R\rfloor$ 处，$C_*=\bigcup_{i=1}^6 C_i$。

1. 删去各臂的全部侧墙，记新图为 $P'$。这些键位于 $Q_u$ 十二条棱的 $O(\delta R)$ 邻域，离 $J$ 及 $\partial Q_r$ 至少 $c gR$。由 (2) 付 $e^{C g^{-2}}\delta^{2\epsilon}m_{r',s'}(U)$，已吸收 $g$ 的固定负幂。**不删臂的外盖**。
2. 在 $P'$ 中，$C_*$ 已是完整分隔。因为 $Q_u$ 每条出边都通向一条方臂，出臂只可经过臂末，内核和 $H$ 所在外部给定 $C_*$ 后独立。于是
$$
              E_{P'}U H= E_{P'} U h(C_*),\qquad
                          h=E_{P'}[H\mid C_*],\quad |h|\le1 .
$$
3. 在 $P'$ 中恢复各方臂最靠根部 $\lfloor\eta R\rfloor$ 的侧墙。同时，若 $s<\infty$，将 $Q_s$ 的外切口也只保留每面两条横轴各退 $\lfloor\eta R\rfloor$ 格后的中央片，其它出边恢复。记所得图为 $P''$。这次改动在两只立方体的棱线 $O(\eta R)$ 邻域内，到 $J$ 和全部 $C_i$ 至少有 $c\delta R$ 的余量。对同一 $h(C_*)$ 用 (2) 得误差至多
$$
             e^{C g^{-2}}\eta^{2\epsilon}\delta^{-1-2\epsilon}
                                               m_{r',s'}(U) .
$$

这里要求 $\delta^{2\epsilon}g^{-1-2\epsilon}$ 与 $\eta^{2\epsilon}\delta^{-1-2\epsilon}$ 充分小。所有取整在余量中吸收。由此，
$$
 \begin{aligned}
       m_{r,s}(U)
          &\le e^{C g^{-2}}\big(\delta^{2\epsilon}
                     +\eta^{2\epsilon}\delta^{-1-2\epsilon}\big)
                                                     m_{r',s'}(U)\\
          &\quad+\sup_{|h|\le1}|E_{P''}U h(C_*)| .
 \end{aligned}                                                       \tag{3}
$$
在 (3) 的最后一项中已无需 $C_*$ 仍是分隔。也无需在 $\delta R$ 宽的薄层中比较两张图的整套边缘后，再让 $\eta$ 变小。

## 最后一项的半空间比较

存在固定 $D$ 使
$$
       \sup_{|h|\le1}|E_{P''} U h(C_*)|
                      \le C\exp(C\eta^{-D}-c\lambda\eta^D).
                                                                    \tag{4}
$$
先取六片各一枚测试 $h_i$ 的乘积。与 $C_i$ 同组放置相应一条方臂尚未恢复的侧墙，若有原外切口，其六个中央片各自另为一组。每组删边的 Boltzmann 因子除以原全格期望记为 $b_i$，外切口中央片无其它测试。于是只需估计全格上的
$$
                          E\left[U\prod_i b_i h_i\right] .
$$
总归一化分母 $E\prod_i b_i\ge1$，由[互离删边比](../smoothing/pair.md#反向比较的方向)。删边组总数至多十二，每组含固定数量平面片。

这些支撑连同 $Q_\beta$ 有[坐标分割树](../channel/slide.md#结论)，每条切缝宽至少 $c\eta R$。先逐一取下 $Q_s$ 六张外片，它们在自身法向离其余外片至少 $\eta R-O(1)$，离所有内组至少 $c gR$。再逐一取下各臂组。第 $i$ 组最低纵坐标为 $\lfloor uR\rfloor+\lfloor\eta R\rfloor+1$，其它臂组在该方向至多 $\lfloor uR\rfloor+1$。核心有更大间距。

照[整组法向移动](../channel/slide.md#如何移动整个盒组)及[缝宽显式的平移传播 (6)–(7)](../channel/closed.md#缝宽显式进入平移传播)，把除 $U$ 外的各组都送至 $\mathcal H$ 深处。说明该论证对无界归一因子仍保留的常数。用固定次数坐标及面对角法向平移，长度至多 $C R$，每个移动参数的终点允许 $c\eta R$ 范围，移动全程各组之间及分割缝均保持至少 $c'\eta R$。每次移动只扩大或缩小当前分割缝。同侧内部距离不变；此前已移远的组按相应方向跟随分隔所属的一侧。所需移动次数和最远移动倍数只由盒数和初始尺度上界决定。这样可先向外增宽再换分割轴，避免在宽 $\eta R$ 的固定窄条带内沿切向长距离传播。

在当前空隙内保留两端各 $c''\eta R$，中间正转移给出右半平面上的有界全纯延拓。两端范数平方由本侧与镜像的全部删边因子乘积期望上界，因普通测试模至多一，原组与镜像组间也有 $c''\eta R$ 距离。由[分片计数 (4)](../entropy/log.md#面片的四段移动)，总上界 $M=\exp(C\eta^{-2})$。面对角反射只是格点正交对称，不改变面片数。终态将 $\mathcal H$ 作反射面，所有外组再用同一估计，故配对至多 $M e^{-\lambda}$。按 $M$ 归一，在宽度从 $c'\eta R$ 到 $C R$ 的各步用[该传播式 (7)](../channel/closed.md#缝宽显式进入平移传播)，每步只损失指数中的 $\eta$ 的固定幂，网点截断由 $\lambda\le R$ 及进一步减小幂前因子处理。逆序固定次数后，得乘积测试上界 $C\exp(C\eta^{-D}-c\lambda\eta^D)$。

在 $P''$ 上，每块 $C_i$ 与其余 $C_j$ 及 $Q_\beta$ 相隔至少 $c\delta R$。各块外面可放一张距离两端各 $c'\delta R$ 的中间长方体壳。由[分隔壳的迹范数](../../ising-ii/compact.md#不同参考律之间的分解)与同样的删边分片，其与余下记录的联合密度在合适的两份参考下有 $\exp(C\delta^{-2})$ 的迹范数上界。这在 $P''$ 的削弱图上仍成立，所有用于比较的曲率均可按增边放回原图。逐次用[共同高斯取号 (2)](../channel/round.md#多个分离端)恢复六片的任意联合测试，只取固定次平方根并付 $\exp(C\delta^{-2})$，得 (4)。此处的指数费用没有乘到 (3) 第一项。

## 递推

取 $B>1+1/(2\epsilon)$，取 $\alpha>0$ 使 $\alpha B D<1/4$，并可取 $\alpha B<1/4$。置
$$
                      \delta=\lambda^{-\alpha},\qquad
                      \eta=\delta^B .
$$
因 $\lambda\le R$，所有短段仍有充分多格步。对 $\lambda$ 充分大、$g\ge c'(\log\lambda)^{-1/2}$，(2) 的两个小量条件都满足。由 (3)、(4)，某个 $\sigma>0$ 满足
$$
           m_{r,s}(U)\le e^{C g^{-2}}\lambda^{-\sigma}m_{r',s'}(U)
                                         +C e^{-c\sqrt\lambda}.      \tag{5}
$$
在 $\beta,r$ 之间依次向内选 $j=\lfloor c_2\sqrt{\log\lambda}\rfloor$ 批半径。每批包含下一次的 $r',s'$ 和本次用的 $v,u$，按等距安排，所有间隙至少 $g=c_3/(1+j)$，其中 $c_3$ 只由固定几何决定。第一次若 $s<\infty$，也取 $c_3<s-r$。取 $c_2$ 充分小，则每步系数至多 $\lambda^{-\sigma/2}$。最内一步用 $m\le1$，得到 (1)。有界的 $\lambda$ 直接增大常数即可。

若不跟踪 $g$ 的次数，可对给定目标幂预先固定任意多道间隙，再让 $\lambda$ 趋大。每步只需一次与 $\lambda$ 无关的删边常数乘 $\lambda^{-\sigma}$，同样得到任意指定负幂。应用到真记录的格点差分见[闭合真外部的位置估计](wall-motion.md)。
