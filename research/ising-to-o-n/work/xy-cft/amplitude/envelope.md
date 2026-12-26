# 不用全格距极限的平面估计

**研究推导，待复核。** 三维自由 XY 的 $\beta_\chi$。取零场轴值
$$
       g_s=\langle z_0\bar z_{se_1}\rangle_0,\quad
       b_s=\sqrt{\langle z_0^2\bar z_{se_1}^2\rangle_0},\qquad
       L_s=\max_{1\le l\le s}(l/s)^\rho b_l,\qquad 0<\rho<2 .
$$
下文常数可依赖 $\rho$。不要求两核固定倍率可比，亦不要求磁场收敛。取任意依第三坐标而定的非负场，选一座水平层。仍以 $G(x,y),H_{iy}(x),k_r,m,U$ 表[该层的正场读数](layer.md)，$\star$ 是共同场点。存在 $\epsilon>0$，使
$$
 \boxed{\qquad
 m\le\epsilon \sqrt{g_s}\quad\Longrightarrow\quad
 \begin{cases}
     k_r\le C L_r^2,\\
     H_{\star y}(x)\le C m L_r &(|x-y|_\infty\ge r),\\
     U\le C m^2 L_r/g_r,
 \end{cases}
 \qquad 1\le r\le s .\qquad}                                       \tag{1}
$$
此外在该层任一边长 $r$ 的方块 $F$，[一枚层内起点到全场 (2)](planar.md)仍以 $r^2 L_r$ 为时间单位。若 $b$ 有增长比较 $b_l\le C(s/l)^\rho b_s$，则 $L_s\asymp b_s$。

## 保留反射中的实际普通腿

先设 $B=\max_{r\le s}\sqrt{k_r}/L_r$，有限且不小于一。由 $b_l$ 单调，$L_l$ 也单调，且 $L_l\le(r/l)^\rho L_r$。在 $r\le s$，有 $g_r\le G(0,r e_1)\le g_r+m^2\le 2g_r$，以 $G_r$ 记中项。对 $y=r e_1$，用[层内三角与中垂面](layer.md#层内的初步比较)得
$$
             U\le 2m\sqrt{k_r/G_r}\le2\epsilon B L_r .
$$

对层内任意三点，$|u-x|_\infty,|v-x|_\infty\ge l$，$l\le s$，有
$$
        H_{uv}(x)\le C B L_l\sqrt{G(x,u)G(x,v)}.                   \tag{2}
$$
这里直接用[逐腿反射 (1)](../../large-charge/pointmirror.md#反射和链)。该证明中不假设倍增。反射面的法向量只须两个层内坐标，连接两个相反轴点时取另一个层内轴作中继。所用同侧比较和反射正性在有场时均已于[平面比较](layer.md#层内的初步比较)说明。普通 Wick 与交换仍在共同自由点的图上作。特别，内部中继的两点不小于原来两个端点到中心的较大者，故在三角式中仍保留两个实际的 $G$。唯一出现的二荷反射上界为 $k_{\lfloor l/8\rfloor}\le C B^2 L_l^2$，小 $l$ 用 $H_{uv}(x)\le G(x,u)G(x,v)$。

对层内两两距离至少 $l$ 的四点，$D=x-y,A=i-j$，还有
$$
    C(2D+A)\le C B^2 L_l^2
           [G(i,j)+\sqrt{G(x,j)G(y,i)}].                            \tag{3}
$$
这是同文[六点交换 (7) 至 (10)](../../large-charge/pointmirror.md#两个方向的六点交换)。当 $G(x,y)\ge\sqrt{G(x,j)G(y,i)}$ 时，(2) 消去交换式中的一项分母，普通 Wick 消去另一项。否则为防止出现小分母，沿第二个层内方向放两枚相距原中心各 $l$ 的辅助点，再在第一轴取反射范围。各反射平方来自边长 $l$ 的方形，已属上面不用小分母的情形。故该处的 $K(x,y)/G(x,y)$ 上界变成 $C B^2 L_l^2/G_l$。所用交换、普通 Wick 及向外移镜时范数递减均不需零场条件，且 $G(x,j),G(y,i)\le G_l$，得到 (3)。

## 只取一种短偶极宽度

在[分离二荷证明](layer.md#分离二荷的固定阶上界)中，$p$ 枚双荷互距至少 $\delta r$，取同一个辅助宽度 $l=\lfloor c_{p,\delta} r\rfloor$。由[单点预测 (6)](../../continuity/prediction.md#逐点的尺度比较)，可以令
$$
             G_l \ge C_*(p+2)^4 G_{\lfloor\delta r/2\rfloor} .
$$
只对大 $r$ 需要这一步。此后以 $G_l$ 为偶极的单位，**不**将它换成 $g_r$。新辅助点和本地中心只要不同，普通配对至多 $G_l$，跨中心的配对还有上式的小量。短偶极下界仍为各自单位积的一半。用 (2)、(3) 后，所有新增普通腿各付 $\sqrt{G_l}$，双荷付 $B L_l\le C_{p,\delta} B L_r$。同一辅助点若重复出现，是同号标签。因此所引文分离上界为 $C_{p,\delta}(B L_r)^p$。此后用[场路分格及插值](layer.md#层内分格与吸收)，只需 $p(2-\rho)>2$。在边长可比于 $r$ 的方块上平均时，零场的分离二荷二点由 $b_{\lfloor c r\rfloor}^2\lesssim L_r^2$ 控制。故 $B^2\le C+C\epsilon^{(p-2)/(p-1)}B^2$，得 (1) 第一行。

再令 $Z$ 为 $1$ 加最小的数，使 $H_{\star y}(x)\le Z m L_r$ 于 (1) 范围内成立。在[保留真实场端的递推](planar.md#一枚特别端的费用)中仍用同一个 $G_l$，只将 $\star$ 的权改为 $Z m/\sqrt{G_l}$，其余普通腿各付 $\sqrt{G_l}$。最后得到该文 (4) 的上界 $C_k Z^{1/k} m r^2 L_r$。在距 $x$ 可比于 $r$、每点 $w$ 满足 $|x-w|_1\le r$ 的一座边长可比于 $r$ 的方块上平均。因为 $G(x,w)\ge G_r\ge G(x,y)$，同号三角及 (2) 给
$$
             H_{\star y}(x)\le H_{\star w}(x)+C m L_r.
$$
这保留了实际普通腿而无需比较 $g_{cr}$ 与 $g_r$。原分格和单点切口于是给 $Z\le C_k(1+Z^{1/k})$。得 (1) 次行及方块的全部固定阶上界。最后仍取 $|x-y|_1=r$ 的轴点，由同号三角给第三行。

## 每个半径前缀中的应用

令 $X_R=\sum_{Q_R}\langle z_0\bar z_x\rangle_0$。由[每个前缀的普通增长纪录](../drift/record.md#全部前缀)，任一大半径 $R$ 均可在 $[R^{c_0},R]$ 取一枚 $s$，使
$$
       X_l/X_s\le (l/s)^{3/2+\delta}\qquad(1\le l\le s)
$$
且 $g_s\asymp X_s/s^3$。固定 $3/2<\rho<2$，结合[二荷的严格上幂](../drift/power.md)，有 $L_s\le C s^{-\eta}g_s$，$\eta>0$。事实上 $b_l\lesssim l^{-\eta}X_l/l^3$，缩小 $\eta$ 再求最大即可。因此在所有这些半径，平面和齐次场的同点二荷均有 $C m^2 s^{-\eta}$ 上界，允许磁化达到该半径的普通磁单位的一个固定倍数。
