# 从完整面上的一次补偿到真实余图的局部上界

**条件推导，待复核。** 三维最近邻铁磁 XY 固定 $\beta_\chi$，全格自由态，不预设有序端点。将 [Ising 的分隔面二次补偿](../../walsh/finite/separator.md#ising-的二次型)改到单份 XY 的真实开桥。这里给出只涉及一张完整立方体表面的充分条件。它可以同时处理首越和首入。下文先证普通历史和完整盒的内点上界，再在[首入换端](pass.md)中使用。补偿本身仍开。

## 一张面

以 $G$ 记全格点积二点，$g_s=G(se_1)$，$X_s=\sum_{Q_s(0)}G$，$a_s=X_s/s^3$。有限图的点积二点写作 $K$，普通桥写作 $\mu$，总量 $K$。允许外部逐边削弱或删除，使用剩余振幅时把边端乘积吸入耦合，外部两点的半径吸入源。对格盒的表面 $F=\partial Q_s(c)$ 和非负源 $w$，记
$$
   \mathcal B_K(w;F)
        = \max_{\lambda\ge0,\ \operatorname{supp}\lambda\subset F}
                \big[2K(w,\lambda)-K(\lambda,\lambda)\big]
        = \sup_{\lambda\in\mathcal P(F)}
                         \frac{K(w,\lambda)^2}{K(\lambda,\lambda)} .
$$
$F$ 取最大范数恰为 $s$ 的点，$\mathcal P(F)$ 为其上的概率权。末式由单射线优化。

考虑以下格点条件。存在固定 $A\ge2$ 和 $C_*>0$，对任意充分大 $s$、任何在 $Q_{As}(c)$ 内保留全部原格耦合的有限自由子图，皆有
$$
  \boxed{\qquad
       \mu_{ww}\{\gamma\cap F\ne\varnothing\}
                   \le C_* \mathcal B_K(w;F).
       \qquad}                                                       \tag{H}
$$
这里只需 $w=\alpha\delta_x+\beta\delta_y$、$\alpha,\beta\ge0$，且 $x,y$ 到 $F$ 的距离均至少 $s/2$。点可在面内或面外，包括同侧。允许外部逐边减弱至零。以下 $A$ 可以任意增大。

暂记 $H_F(x,y)$ 为 (H) 左侧把两端改成 $x,y$ 的量。对两个单点源分别记 $\mathcal B_x,\mathcal B_y$。由
$\mathcal B_K(w;F)^{1/2}\le\alpha\sqrt{\mathcal B_x}+\beta\sqrt{\mathcal B_y}$
及路径反读，优化两权比得到
$$
                    H_F(x,y)\le2 C_*\sqrt{\mathcal B_x\mathcal B_y}.
                                                                    \tag{1}
$$
允许一侧为零。若 $F$ 分开两端，左侧就是 $K(x,y)$。在同侧，左侧保留实际命中，不把它换成删面重算的二点差。

## 先取原图，得普通超一次历史

取 $s$ 为大二进整数，$c=0$，$x=0,\ y=2s e_1$。只在自由穷竭上用 (1)，有限表上的 $\mathcal B$ 连续传递，因为固定有限点的极限 Gram 矩阵严格正定。事实上给定外部以后的角密度相对积 Haar 处处正。对所有 $\lambda\in\mathcal P(F)$，
$$
                G(\lambda,\lambda)
                     \gtrsim s^{-2}\sum_{l\le s}\frac{X_l}{l}.       \tag{2}
$$
这里和以下的尺度和取二进。为核对，按[位置比较](../../infrared/scale.md)有 $G(i-j)\ge g_{3d}$ 于 $|i-j|_\infty\le d$。任意 $1\le d\le s$，将六个面分成 $O((s/d)^2)$ 块直径至多 $d$ 的分割，故两独立 $\lambda$ 点距至多 $d$ 的概率至少为 $c(d/s)^2$。用非负差 $g_{3d}-g_{6d}$ 及最末值 $g_{6s}$ 望远镜相加，得
$$
    G(\lambda,\lambda)\gtrsim s^{-2}\sum_{d\le s} d^2g_{3d}.
$$
有界的最初几档可吸入 $g_3>0$。反向按壳 $X_l\lesssim1+\sum_{d\le l}d^3g_{\lfloor d/2\rfloor}$，交换求和再平移固定档数，即得 (2)。

于是 $G(x,i),G(y,i)\lesssim a_s$ 于 $i\in F$，由 (1) 及 (2)，
$$
          g_{2s}\lesssim a_s^2 s^2
                          \bigg/\sum_{l\le s}X_l/l .                 \tag{3}
$$
若 $g_{2s}\gtrsim_\kappa a_s$，便有 $\sum_{l\le s} U_l\lesssim_\kappa U_s$，其中 $U_s=X_s/s$。对任一大二进 $r$，取 $s\ge r$ 为 $U$ 的未来最小点，因[全半径增长](../growth.md)有 $U_s\to\infty$，故存在。此时 $X_{2s}\ge2X_s$，按[右端选取](../endpoint/plate.md#在整个长区间选取内端)得固定的 $\kappa>0$。因 $U_s\le U_r$，这便给所有半径的同一求和比较。部分和每步至少增大一个固定倍数，故某个 $0<\alpha<1$ 下
$$
                 X_r/X_R\lesssim (r/R)^{1+\alpha}
                                      \qquad(1\le r\le R).           \tag{4}
$$
整数半径用固定倍率比较补齐。这一步对 (H) 的依赖只用原格、固定两端和面内外各一端。

## 完整盒中一枚任意弱端的行上界

现在再用 (H) 的有外部削弱版本。取 $Q_{Br}(o)$ 内全部耦合完整，$B$ 为充分大固定数，特别取 $B>4A+10$。$f$ 为 $Q_{2r}(o)$ 上的均匀概率，$y\notin Q_{4r}(o)$。有
$$
         \boxed{\qquad
                 \max_{z\in Q_r(o)} K(y,z)\lesssim K(y,f).
         \qquad}                                                     \tag{5}
$$
这一方向与[反向平均值 (2)](../../non-gaussianity/interior/trial.md#一条相反方向的平均值不等式)不同。没有要求 $K(y,f)$ 与全格二点可比。

先固定 $z\in Q_{2r}(o)$ 及 $s\le r$，取 $F=\partial Q_s(z)$，$g$ 为 $Q_s(z)$ 的均匀概率。由 (4)、[内盒比较](after.md#远离前缀时在一个标记上换端)和位置比较，
$$
 K(i,j)\gtrsim a_s\quad(i,j\in Q_s(z)),\qquad
 K(z,i)\lesssim a_s\quad(i\in F).
$$
前式只需在放大盒里保留走步，由六面截断及滑动红外，取固定大 $B$ 即可。因此 $\mathcal B_z\lesssim a_s$。对 $\mathcal B_y$ 取极大权 $\lambda$，使用第一种写法，不将它归一化。最优条件使 $K(\lambda,i)=K(y,i)$ 在正支撑上成立。由[势的极大值估计 (2)](../../embedding/transfer.md#二点势的极大值估计)有
$$
         a_s \|\lambda\|_1\lesssim K(g,\lambda)\le4K(g,y),
          \qquad \mathcal B_y=K(y,\lambda)
                \lesssim \frac{K(g,y)}{a_s}\sup_{i\in F}K(y,i).
$$
若 $y$ 与这块不连通，直接读零值。对两端 $z,y$ 用 (1) 得
$$
               K(y,z)^2\lesssim K(y,g)\sup_{i\in F}K(y,i).           \tag{6}
$$
这保留了一个平均响应和一个逐点上界。

令 $t_j=\lfloor(2-2^{-j})r\rfloor$，$M_j=\max_{Q_{t_j}(o)}K(y,z)$。取 $s=t_{j+1}-t_j$，用至 $s$ 低于固定门槛前。此时对 $z\in Q_{t_j}(o)$，$Q_s(z)\subset Q_{t_{j+1}}(o)$，故 $K(y,g)\lesssim 2^{3j}K(y,f)$。于是
$$
                   M_j^2\lesssim 2^{3j}K(y,f)M_{j+1}.
$$
终层 $J=\log_2 r+O(1)$ 处 $M_J\lesssim r^3 K(y,f)$，迭代中该倍数只付 $1/2^J$ 次幂，$\sum_{j\ge0}(1+j)2^{-j}<\infty$，得到 (5)。

## 同侧命中

在同样的完整盒内，$x,y\notin Q_{4r}(o)$，对中心面的 (1) 用 (5) 与 $K(i,j)\gtrsim a_r$ 于 $i,j\in Q_r(o)$，有
$$
    \boxed{\qquad
      \mu_{xy}\{\mathrm{hit}\ Q_r(o)\}
           \lesssim K(x,f)K(y,f)/a_r .
    \qquad}                                                         \tag{7}
$$
两端可另乘实际半径。即使条件桥已在某份剩余表中，两项都是这张表上的读数。首入外盒只用来确保内盒尚未削弱，不要求在外盒首入位置已有 (5)。
