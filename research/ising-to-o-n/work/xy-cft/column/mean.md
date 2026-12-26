# 径向二点先取几何平均后的有限峰检测

**原格推导，待复核。** 三维临界自由 XY。针对[大环上的径向振荡](../relative/plate.md#一枚平方可积窗时只剩大环的径向振荡)，改用一套格轴二点资料。在对数半径上对二点的对数作一次带限平均。任意两枚平方可积窗，宽度、位置全都不受限。所有按多项式折扣的峰，均可用一张固定且有限的光滑双窗表检测。平均保留一切伸缩不动场的二点与指数。它改动了实际读数，不将平均核视为原磁矩或另一个已知反射正的协方差。

## 径向核和全部试验

取整数 $b\ge2$，记 $\ell=\log b$。对所有实数 $t$ 令
$$
     g_0(t)=\log\langle z_0\bar z_{\lfloor e^t\rfloor e_1}\rangle,
       \qquad g=\rho*g_0,\qquad A(t)=g(t+\ell)-g(t).
$$
$t<0$ 时 $g_0=0$。取非负、偶、积分一的 Schwartz 核 $\rho$，其 Fourier 变换紧支。可将非零实偶带限 Schwartz 函数平方再归一。频带宽度任意预设。由[全尺度单位 (1)](../operator/field.md#全尺度单位)有 $1/2<h<\beta<3/4$，$0\le u\le t$ 时
$$
       -2\beta(t-u)-C\le g_0(t)-g_0(u)\le-2h(t-u)+C.
$$
在全实轴有 $|g_0(t)-g_0(u)|\le C(1+|t-u|)$。故 $|g-g_0|\le C_\rho$，$g$ 服从同样的两侧幂界。$g$ 各正阶导数和 $A$ 均有统一上界，且作为温和分布有紧 Fourier 支撑。

取 $t_i=i\ell,\ i\ge0$。给两枚测试 $f_1,f_2$ 支在 $[-1,1]^3$，$\|f_j\|_2\le1$。允许任意实宽度 $L_j\ge1$ 和中心 $x_j\in\mathbb R^3$。令
$$
 \begin{aligned}
    H&=1+\max_j(|x_j|+L_j),\qquad
       r=|x_1+L_1 u-x_2-L_2 v|,\\
    K_i(r;L_1,L_2)
       &=\exp\left[g(t_i+\log r)
             -\tfrac12\sum_{j=1}^2g(t_i+\log L_j)\right],\\
    F_i&=\int f_1(u) f_2(v)K_i(r;L_1,L_2)\,du\,dv,\qquad
                          \Delta_i=F_{i+1}-F_i .
 \end{aligned}                                                      \tag{1}
$$
$r=0$ 的零测集取值无关。给定 $\nu>0$ 及任意 $p>0$，定义
$$
     d_i=\sup H^{-\nu}|\Delta_i|,\qquad
     e_i=\max\left\{(1+i)^{-p},\,
                  \sup_{j\ge0}\frac{d_j}{(1+|j-i|)^p}\right\} .
                                                                    \tag{2}
$$
**结论。** 存在 $C<\infty,\ c>0$ 及固定有限组单位宽度光滑双窗 $\mathscr T$，使对每个 $i$，
$$
 \boxed{\begin{aligned}
      \sup_{H\ge M} H^{-\nu}|\Delta_i|
             &\le C e_i M^{-\nu/2}\qquad(M\ge2),\\
      d_i=e_i\quad &\Longrightarrow\quad
         \max_{\mathscr T}|\Delta_i|\ge c d_i .
 \end{aligned}}                                                    \tag{3}
$$
第一式的上确界包括一切窗形，特别允许频率、宽度与位移一起变。第二式只用相同的一枚非负光滑小窗，取有限组两中心距离。没有假设峰恰在某张指定表出现。

## 带限函数的相对导数

以下在所有整数上用到 $A$。置
$$
    D_j=\max_{0\le s\le\ell}|A(t_j+s)-A(t_j)|,\qquad
    E_i=\sup_{j\in\mathbb Z}\frac{D_j}{(1+|j-i|)^p}.
$$
$E_j\le(1+|j-i|)^p E_i$。逐个长度 $\ell$ 的区间作差，
$$
    |A(t_i+s)-A(t_i)|\le C_p E_i(1+|s|)^{p+1}.
                                                                    \tag{4}
$$
取 Schwartz 核 $\psi$，使 $\widehat\psi$ 在 $\widehat\rho$ 支撑的一个邻域等于一。因为 $A=\psi*A$，对任意 $k\ge1$，在卷积微分中可减去常数 $A(t_i)$，得
$$
     \sup_{-1\le s\le\ell+1}|A^{(k)}(t_i+s)|\le C_k E_i .          \tag{5}
$$
用更大固定紧段时只改变常数。

证明 $E_i\le C e_i$。对任一 $j\ge0$，取 $s\in[0,\ell]$ 使 $D_j$ 实现。以非负光滑测试 $\varphi_\delta$ 置于单位宽度下两个相距 $e^s$ 的中心。测试是固定小球窗缩到半径 $\delta$ 并保持二范数一，故积分为 $c_0\delta^{3/2}$。所有配对距离满足 $|\log r-s|\le C\delta$，$K_j$ 在这里有固定正上下界。由
$$
       \frac{K_{j+1}}{K_j}
          =\exp\left[A(t_j+\log r)
                   -\tfrac12\sum_{a=1}^2 A(t_j+\log L_a)\right],    \tag{6}
$$
两宽度均为一时，指数与 $A(t_j+s)-A(t_j)$ 之差至多 $C\delta E_j$。$A$ 有界，故
$$
         |\Delta_j|\ge c_1\delta^3 D_j-C_1\delta^4 E_j .
$$
这些常数与 $\delta$ 无关。于是
$$
                   D_j\le C_\delta d_j+C_2\delta E_j .
$$
取 $\delta$ 使 $C_2\delta<1/2$。对 $j<0$，$D_j\le C$，故对于 $i\ge0$，负指标对 $E_i$ 的贡献至多 $C(1+i)^{-p}$。对非负指标将上式除以 $(1+|j-i|)^p$ 后取上确界，吸收得
$$
                              E_i\le C e_i .                       \tag{7}
$$
此处折扣用多项式，才能直接对带限核的导数尾用 (4)。

## 大窗和远移的统一上界

先说明 (1) 的绝对值一致有界。设 $L_1\le L_2=L$。由双幂及 $g_0$ 在负半轴的约定，
$$
       K_i(r;L_1,L_2)
          \le C (L_1/L)^h
                   \left[1+(L/r)^{2\beta}\right] .                 \tag{8}
$$
固定 $u$ 后，$r/L$ 是 $v$ 到某个点的距离。$4\beta<3$，故 (8) 在两单位窗上有共同二范数界，乘任意固定次的 $\log_+(L/r)$ 后仍成立。窗本身只须二阶可积。因而 $d_i$ 一致有界。

用 (4)、(6)、(7)，以及 $A$ 一致有界，
$$
    |K_{i+1}-K_i|
       \le C e_i K_i
          \left[(1+\log H)^{p+1}
                            +(\log_+(L/r))^{p+1}\right].
                                                                    \tag{9}
$$
这里 $r\lesssim H$，故大距离的对数由第一项吸收。对两单位窗用 (8) 及 Cauchy，得
$$
                 |\Delta_i|\le C e_i (1+\log H)^{p+1}.
$$
这就是 (3) 的第一式。

若 $d_i=e_i$，则 $E_i\ge c d_i$，事实上同一证明在 (9) 中使用 $E_i$ 替代 $e_i$ 也成立。还可直接在 $i$ 附近找到 $A$ 有固定相对振幅的一处。由 (3) 第一式取 $M$ 固定足够大，只在 $H\le M$ 中选几乎实现 $d_i$ 的表。又由 (8)–(9) 的 $4\beta<3$，$r<r_*$ 部分的贡献在 $r_*\downarrow0$ 时为 $o(e_i)$，一致于这些试验。于是对固定紧段 $J$，包含 $\log r_*$ 至 $\log(C M)$ 以及零，
$$
              \max_{s\in J}|A(t_i+s)-A(t_i)|\ge c' d_i .
$$
否则 (6) 在剩下的区域太小。将 $J$ 按固定小网格取样，由 (5)、(7) 保留至少一半下界。对每个网点以两个距离 $e^s$ 的单位宽度小窗作上节同一试验，取窗口半径固定充分小，仍有 $|\Delta_i|\gtrsim d_i$。有限个网点即给 $\mathscr T$。

## 固定点与限制

若 $\Phi_{b^i}\to P$，则对任意固定实 $s$，
$$
            g(t_i+s)-g(t_i)
        \longrightarrow
          \int\rho(v)\log
               \frac{a_P(e^{s-v})^2}{a_P(e^{-v})^2}\,dv ,
$$
由[变倍率收敛 (1)](choice.md#单位随倍率的变化)及 $g_0$ 的有界增量。伸缩不动时右侧为 $-2\Delta s$，所以一切这类场的二点均未改动。对只在倍率 $b$ 下不动的场，$A(t_i+s)$ 的极限也为常数，故 $d_i\to0$。后一步由 (8) 去大窗和碰撞带，再在固定紧段使用一致收敛。

若要恢复任一聚点的原始轴二点，可用一列逼近恒等的核分别作试验。固定的一份带限卷积没有证明其对任意非固定场的径向核单射。本页也不从二点信息识别具有相同磁维数的不同不动场，不把 (3) 用作未经平均的[原两窗](../relative/plate.md)的估计。
