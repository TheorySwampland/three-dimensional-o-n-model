# 用角图上一访的逐项积连接不相邻的尺度

**研究推导，待复核。** 在三维零场最近邻铁磁单位球面上，固定整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)先取该温度的周期热力学极限。用
$$
 \begin{aligned}
 z_i&=s_i^1+\mathrm i s_i^2,\qquad
 G(i,j)=\langle z_i\bar z_j\rangle,\quad g_l=G(0,le_1),\\
 b_l^2&=\langle z_0^2\bar z_{le_1}^{\,2}\rangle,\qquad
 X_l=\sum_{j\in Q_l}G(0,j),\qquad Q_l=[-l,l]^3\cap\mathbb Z^3,\\
 B_l&=\max_{1\le d\le l}(d/l)^\rho b_d,\qquad
                m_l=l^3 B_l,\qquad 3/2<\rho<3 .
 \end{aligned}
$$
这里不假定 W，也不要求半径格条件或磁红外振幅的正下界。

## 结论

令 $r$ 是充分大的二进半径，$B_r\le C_0 b_r$。对每个 $0<\alpha<2/3$，有固定 $L<\infty$，使得在任意 $s\ge Lr$ 有
$$
 \boxed{\quad
    (s^2 b_s)^{3\alpha}(s^2 B_s)^{5-3\alpha}
                          \ \gtrsim\ (r^2 b_r)(s g_{2s})^{12}.
       \quad}                                                       \tag{1}
$$
固定常数可依赖模型、$\rho,C_0,\alpha$。特别地，
$$
 \boxed{\qquad s^2 B_s\gtrsim
               (r^2 b_r)^{1/5}(s g_{2s})^{12/5} .\qquad}            \tag{2}
$$

外端不要求二荷纪录。若 $X_s\lesssim s^3 g_s$，右侧的 $g_{2s}$ 可统一换成 $g_s$，因为 $g_{s/2}\lesssim g_s$，再用轴值对数凸性。对于 $N=3,4$ 已有[无条件逐项积及跨距 (3)](../reconnect/product.md#任意两尺度的二荷下界)，在这个外端条件下可以直接取 $s^2 b_s\gtrsim r^2 b_r(sg_s/(rg_r))^2$。这里处理其余分量时用的是**同一张条件角图上的逐项积**，指数有损失。

## 条件核和停留

在充分大的偶周期图上先给定初始平方振幅 $a_i=|z_i|^2$。下标 $a$ 表条件角矩，带实际半径。设
$$
  H_a(o;i,j)=\langle z_o^2 \bar z_i\bar z_j\rangle_a,\qquad
  L_a(o;i,j)=G_a(i,j) H_a(o;i,j).
$$
由[固定半径的逐项积 (1)](../reconnect/product.md#有限图上的结论)，固定 $a,o$ 时，$L_a(o;\cdot,\cdot)$ 半正定。按非负窗作二次型，另记 $\mathbb E$ 为真实初始振幅的平均。先固定 $r,s$，文中涉及体积的上界都取热力学上极限，下界取下极限。

以 $\mu_{ij}^a$ 表从 $i$ 至 $j$ 的普通角桥，质量 $G_a(i,j)$。在任意点集 $D$ 上记总停留为 $T_D$，单点时只写点名。由[时间切口 (5)](../traceaxis/active.md#普通链的绝对时间)及[共同表](../traceaxis/color.md#一份公共的底层测度)，有
$$
 H_a(o;i,j)=2\int T_o\,d\mu_{ij}^a ,\qquad
              \mathbb E \mu_{ij}^a=\mu_{ij},
$$
末式是按步列和实际时间比较的原球面桥。还将使用
$$
 \mathbb E\!\int G_a(i,j)^3\,d\mu_{ij}^a
       =\mathbb E G_a(i,j)^4
           \le \mathbb E\langle z_i^2\bar z_j^2\rangle_a
           \lesssim b_d^2,\qquad d=1\vee|i-j|_\infty .              \tag{3}
$$
第一步不等式是[双角比较](../slow/angle.md#有限图)，额外半径至多一。末步用最大坐标反射，重合点取常数。

## 内外两窗各自的上界

固定参考尺度 $l$，用 $D=Q_{Cl}$，$C$ 是足够大的固定常数。三处 $o,i,j$ 均在 $D$ 时，
$$
 \limsup_{\rm vol} l^{-9}
       \mathbb E \sum_{o,i,j\in D} L_a(o;i,j)
                     \lesssim B_l^{5/3} l^{-2/3}.                   \tag{4}
$$
对 $o\in Q_{\eta l},\ i,j\in (1+4\eta)l e_1+Q_{\eta l}$ 的部分，固定 $\eta=1/100$，则有
$$
 \limsup_{\rm vol} l^{-9}
       \mathbb E \sum_{o,i,j\text{ 如上}} L_a(o;i,j)
               \lesssim b_l^\alpha B_l^{5/3-\alpha}l^{-2/3}.       \tag{5}
$$
平移中心非整数时沿第一坐标向上取整。

按 $d\in[h,2h)$ 分二进档，取 $D_0$ 为 $o$ 的允许区域，$\int_h$ 表对所用档的 $i,j$ 按 $l^{-6}$ 求和，含初始振幅和未归一角桥的积分。固定任意大阶 $k>2$。有
$$
 \begin{aligned}
       \int_h 1&\lesssim (h/l)^2 l^{-1},\\
       \int_h G_a(i,j)^3 &\lesssim (h/l)^3 b_h^2,\\
       \int_h T_{D_0}^k&\lesssim_k l^{-1} m_l^k .
 \end{aligned}                                                       \tag{6}
$$
前两行按位置数、普通红外界和 (3) 即可。末行放开两端到整座 $D$，再按[弱腿的时间矩 (1)](../twoplane/weak.md#任意有限分量原图上一根弱腿的时间矩)用真实球面桥。此处 $B_{Cl}\lesssim B_l$，两端总质量乘 $l^{-6}$ 至多 $C/l$。在 (5) 的构型另有
$$
                 \int_h T_{D_0}\lesssim
                        (h/l)^3 l^{-1} l^3 b_l .                  \tag{7}
$$
事实上在 $o$ 的第一坐标向右 $l/2$ 处反射，$z_o^2$ 的反射范数为 $b_l$。$z_i z_j$ 的反射范数至多 $C/l$，因为与两枚镜像的全部跨距至少为 $l$，用[四标签三角式](../../large-charge/labelexchange.md#三角不等式)及红外界。再按 $o$ 求和，得到 (7)。

令 $\chi=(2/3-\alpha)/k$。对于 (4) 用 $\alpha=0$ 的同一计算，不用 (7)。由 Hölder 得
$$
 \begin{aligned}
     l^{-3}\int_h G_a(i,j)T_{D_0}
      &\le l^{-3}
       \left(\int_h G_a(i,j)^3\right)^{1/3}
       \left(\int_h T_{D_0}\right)^\alpha
       \left(\int_h T_{D_0}^k\right)^\chi
       \left(\int_h 1\right)^{2/3-\alpha-\chi} \\
      &\lesssim_k b_l^\alpha B_l^{5/3-\alpha} l^{-2/3}
                    (h/l)^{(7-2\rho)/3+\alpha-2\chi}.
 \end{aligned}
$$
这里 $b_h\le (l/h)^\rho B_l$ 于 $h\le l$，$h$ 大时只需放大固定常数。取 $k$ 使末项的幂为正，按档合计即得 (4)–(5)。

## 交叉项的正底

令 $O=Q_{\eta s}$，$J=(1+4\eta)s e_1+Q_{\eta s}$，$W$ 为 $J$ 上的均匀概率。给每个 $o\in O$ 取 $p_o$ 为 $o+Q_{Cr}$ 上的均匀概率，$C$ 取到足以使用[弱腿下界 (5)](../twoplane/weak.md#第二端放到固定倍数的大胞)。令 $s/r$ 充分大，固定这个 $C$。则
$$
       \liminf_{\rm vol}|O|^{-1}\sum_{o\in O}
              \mathbb E L_a(o;p_o,W)
                       \gtrsim b_r\,g_{2s}^2 .                     \tag{8}
$$

在 $O$ 取互离的边长 $r$ 格胞 $D$ 共至少 $c(s/r)^3$ 个，$D'$ 为上引下界所需的固定倍数放大。对每个 $D$ 和 $j\in J$ 写
$$
    h_j(D)=\sum_{o\in D} G(o,j),\qquad
        \int_*=\mathbb E\sum_{i\in D'}\int d\mu_{ij}^a .
$$
在 $o\in D$ 时 $D'\subset o+Q_{Cr}$。对 $r$ 使用纪录及[弱腿的两阶时间 (4)–(5)](../twoplane/weak.md#第二端放到固定倍数的大胞)，得
$$
      \int_* T_D\gtrsim m_r h_j(D),\qquad
          \int_* T_D^2\lesssim m_r^2 h_j(D).
$$
在 $\{G_a(i,j)<\delta h_j(D)/r^3\}$ 上，$\int_*$ 的总质量至多 $C\delta h_j(D)$。因此由 Cauchy，取 $\delta>0$ 固定充分小，该事件外仍承载第一项下界的一半。于是
$$
 \liminf_{\rm vol}
      \sum_{o\in D,\ i\in D'}\mathbb E L_a(o;i,j)
                \gtrsim m_r h_j(D)^2/r^3
                \gtrsim m_r r^3 g_{2s}^2 .
$$
末步因 $|o-j|_1\le2s$，可用[轴向与面对角反射](../onset/radial.md#最大坐标上的反射)的普通二点下界。先在所有 $D$ 合计，除以 $|O|\,|Q_{Cr}|$，再以 $W$ 平均 $j$，便得 (8)。这里对 $G_a(i,j)$ 的截断只用单桥质量，未要求它和条件一访正关联。

## 合并

在每份 $a,o$ 的矩阵上作 Cauchy，再对 $a,o$ 作 Cauchy。内窗对角项的初始振幅平均与 $o$ 无关，先把 $o$ 平移到 $Q_r$ 均匀平均，放大到 (4) 中的整盒即可。外窗对角项恰由 (5) 控制。由 (8) 得
$$
     b_r^2 g_{2s}^4\lesssim
               b_r^{5/3}r^{-2/3}
                            b_s^\alpha B_s^{5/3-\alpha}s^{-2/3}.
$$
移项后取三次方，得到 (1)。当只需要 (2) 时可对两个对角项都用 (4)。

例如令 $2<\rho<3$。若 $r$ 至 $s$ 都是二进半径，$r$ 刷新 $l^\rho b_l$ 的二进历史上界，$(r,s]$ 无刷新，且 $s/r\ge L$，则
$$
       (\rho-2)\log(s/r)\le
          \tfrac45\log(r^2b_r)+\tfrac{12}5\log(1/(s g_{2s}))+O(1).
$$
确实由轴值不增有 $s^2 B_s\lesssim(r/s)^{\rho-2} r^2 b_r$。沿[上指数二的外列](edge.md#结论)，$s g_{2s}$ 的负对数在整段至多为外尺度对数的小阶。这里尚有 $r^2 b_r$ 的正幂损失，不能据此断定全部空档总长也是小阶。
