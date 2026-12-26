# 远距真角的位移信息及反向熵衰减

三维自由 XY，$\beta_\chi$，假设[标准柱曲率](../../os/vector/twist.md)一致有界。令 $d=1/2+\epsilon$ 如[整盒反射对角](decay.md)，$1/2<d<1$。在一条坐标轴上用宽 $L$ 空带分开两端。第一端为半径 $r$ 的格点盒，第二端为半径 $s$ 的盒，或为整个另一侧坐标半空间。可任取其中子记录。设 $r,s\ge1$，$L\ge 10\max(r,s)$，半空间时省去 $s$。记
$$
   u=r/L,\qquad v=s/L,\qquad
   A=
     \begin{cases}
       u^{2d}v+v^{2d}u,&\text{两只盒},\\
       u^{2d},&\text{第二端为半空间}.
     \end{cases}
$$

## 一格平移

将其中一端表相对另一端作整数位移 $x$，仍按原来各自的坐标编号。联合律记为 $P_x$。允许对两端合用一个不读取位置的任意随机核。对 $|x|_\infty, |y|_\infty\le L/8$，
$$
   \boxed{\qquad
        H^2(P_x,P_y)\le C A |x-y|^2/L^2 .
      \qquad}                                                       \tag{1}
$$
这里 $H^2$ 为密度平方根差的积分平方范数。若位移为直径至多 $l$ 的任意独立随机表 $J$，其支撑在上述范围内，观测 $V$ 给定 $J=x$ 时律为 $P_x$，则
$$
                          I(J:V)\le C A l^2/L^2 .                   \tag{2}
$$
这是[有正间隔的移位信息](../channel/position.md)在小端尺寸上的改进，不要求位移先验为均匀分布。

先不作后处理。两端边缘的独立积为 $Q$，设 $k_x=dP_x/dQ$。为证 (1) 只须一步，可以把当前位置重设为零并保留固定比例的空带。先看两盒情况。分别在离盒约 $L/8$ 的内侧留白末端取一张格面，定义[中间层预测](box.md#整份真角与中间层)的 $f_a,g_b$ 及其范数 $F_a,G_b$，此处两张面不同，以平移识别它们的整层二阶空间。仍有该文 (3)、(4)，因宽距比只改固定常数。记一步正转移为 $T$，面内格平移为 $U$。对任意单位坐标步 $e$ 及 $|j|\le c L$，
$$
          k_{je}(a,b)-1
                      =\langle f_a, S_j g_b\rangle,\qquad
        \|\Delta^m S_j\|\le C_m L^{-m}\quad (0\le m\le3).            \tag{3}
$$
两面原来相隔 $D\asymp L$。法向 $S_j=T^{D\pm j}$，横向 $S_j=T^D U_{\pm j e}$。差分对 $j$ 取。第一式为整面转移公式，后式由[联合谱锥](../../ward/flux/cone.md)给出，横向一步乘子模至多动量模，法向可直接用正时间谱。可以使所有留白固定，实际位移放在两面之间。

置 $G=\{F_a\le1\text{ 或 } G_b\le1\}$，$B=G^c$。由 (3) 和[两盒平方积分的分区](box.md#整份真角与中间层)，
$$
   \|\mathbf1_G L^m\Delta^m(k_{je}-1)\|_{L^2(Q)}
                    \le C\sqrt A,\qquad
   \int_B(1+F_aG_b)dQ\le C(uv)^{2d}\le C A.                        \tag{4}
$$
具体在 $F_a\le1$ 的一半，先用第二端的最大相关界于 $L^m(\Delta^m S_j)^* f_a$，再对第一端积 $F_a^2$。另一半对调次序即可。若第二端为整半空间，先以真端首层代表整侧，保留余下层给定首层后的同一核。只取一个第一端的 $f_a$，(3) 按 $k_{je}(a,\cdot)-1=S_j^*f_a$ 理解，$D$ 为留白面到首层的距离。此时 $G=\{F_a\le1\}$，(4) 第二个积分改为 $\int_B(1+F_a)dQ\le C A$，因为 (3) 直接给给定 $a$ 后对首层的二阶界。

写 $w_j=k_{je}$，$M=\max_{|j|\le c'L}|w_{j+1}-2w_j+w_{j-1}|$，其中 $0<c'<c$。由三阶差分望远镜及 (4)，
$$
             \|\mathbf1_G L^2 M\|_2\le C\sqrt A,\qquad
             \int_B(w_0+L^2 M)\,dQ\le C A.
$$
对第二式，两盒时可直接逐点用 (3)。整半空间时用同一望远镜，先在每个 $a$ 下对首层取二阶范数，再在 $B$ 积分。由[非负数列的平方根差分](../channel/position.md#平方根的一阶差分)，逐点有
$$
                  L^2|\sqrt{w_1}-\sqrt{w_0}|^2
                                     \le C(w_0+L^2 M).
$$
据此在 $B$ 上积分。在 $G\cap\{w_0<1/2\}$ 上用同式，其 $Q$ 质量由 (4) 至多 $C A$，故对 $L^2 M$ 用 Cauchy 后仍只付 $C A$。在 $G$ 剩余处直接以 $2L^2|w_1-w_0|^2$ 上盖，使用 (4)。得一步界。有限个小 $L$ 放大常数即可。沿坐标小步使用三角不等式得 (1)，换成共同后处理只压缩 Hellinger 距离。用[任意先验的二进分割](../channel/position.md#任意先验下的位置信息)即得 (2)。

## 反向相对熵

只对两只盒，设它们半径均至多 $r$，$\rho=r/L$，允许对每端分别作私有通道。用未移位的联合律 $P$ 和独立真实边缘积 $Q$，则
$$
      \boxed{\qquad
            D(Q\Vert P)\le C\rho^{2+2\epsilon}\log(e/\rho).
                       \qquad}                                      \tag{5}
$$
这也给出严格超过二次的幂。与[正向互信息 (2)](box.md)合用，两种方向可同时控制。

记 $\gamma=2+2\epsilon$。在[长距传递 (6)](reverse.md#实节点间的插值与长距传递)中保留小端尺寸，以 $L$ 为该文间隙。令 $k=dP/dQ$，$w=\min(t,L)$。由[真实两盒的 Hellinger 幂 (1)](box.md)，对 $t\ge1$ 及任意整数 $l\ge1$，
$$
   Q\{k\le e^{-t}\}\le C\min\{\rho^\gamma,\,
                              e^{-c w/l}+(\rho/l)^\gamma\}.
$$
第一项直接由原位 Hellinger 界。第二项在距离 $m+l(L-m)$ 的辅助位置使用同一估计和解析传递，$m=\lfloor L/8\rfloor$。故取 $l$ 为 $c' w/\log(e w/\rho)$ 的整数部分，足够大时使用第二项，其余使用第一项，得
$$
      Q\{k\le e^{-t}\}\le C\rho^\gamma
                        \min\{1,(\log(e w/\rho)/w)^\gamma\}.
$$
在 $1\le t\le L$ 积分，先留至 $\log(e/\rho)$，余下对 $\log t$ 和 $\log(e/\rho)$ 分别积分，因 $\gamma>1$ 至多 $C\rho^\gamma\log(e/\rho)$。在 $t>L$ 使用穿壁键给的 $k\ge e^{-Cr^2}$，故积分至多
$$
                  C\rho^\gamma L^{2-\gamma}(\log(eL^2))^\gamma
                         \le C'\rho^\gamma .
$$
在 $k\ge e^{-1}$ 上则 $k-1-\log k\le C(\sqrt k-1)^2$，得 (5)。这里的对数损失来自将绝对小量继续传到小于 $\rho^\gamma$ 的量级。
