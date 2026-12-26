# 有任意外角时的小盒混合场与四荷

**原格推导，待复核。** 三维最近邻临界自由 XY。用[全尺度输入](full.md#全尺度输入)和[接线两阶](../aperture/kernel.md#两阶接线)，不要求 W。写 $Q_l(c)=c+[-l,l]^3$ 的格点，$z_i=e^{\mathrm i\theta_i}$。取 $A<\infty$ 固定，允许不齐次同向场
$$
      h_i X_i+\lambda_i W_i,\qquad X_i=\Re z_i,\quad W_i=\Re z_i^2,
       \qquad 0\le h_i\le A H_s,\quad 0\le\lambda_i\le A/\Gamma_s .
$$
只要求所说盒内边、振幅完整并满足该场界。给定任意外角，记内核为 $E_\xi$。边缘各层也允许这两种场。以下常数依赖 $A$ 和固定的测试大小上界。

## 局部指数矩

对 $1\le l\le s$，在 $Q_l$ 内按上述内核取样。若 $f,g$ 支在 $Q_{l/8}$，分别为模至多 $B H_l,B/\Gamma_l$ 的任意复权，给定 $B<\infty$，则
$$
     \boxed{\quad
       E_\xi \exp\left(\left|\sum_i f_i z_i\right|
                             +\left|\sum_i g_i z_i^2\right|\right)
                       \le C_B .
     \quad}                                                         \tag{1}
$$
由实虚分量各拆成两个符号，再逐项用[全对齐比较 (3)](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)，只须在全正外壁、测试为 $B(H_l X+\Gamma_l^{-1}W)$ 的情形控制对数增压，允许把 $B$ 放大固定倍。记其在所有允许的背景及位置上的上确界为 $M_l$，固定 $s$。

先在 $Q_{l/2}$ 撤去两种背景场，保留外层的原场。此时按全正钉扎 $Q_{l/2}$ 外表进一步上盖测试增压，使用两倍测试也至多为常数。具体先在自由图中加测试，按[混合场压强 (4)](full.md#全尺度输入)及 Ginibre 为 $O_B(1)$。加硬外壁多出的混合项不超过将测试支撑也钉成正角后的混合项，因为再给测试支撑加一次场只会增大外壁增压，硬化后原测试为常数。用[全正壳增压 (2)](../screening/wall.md#全正混合压强)在无中间场时得 $O(1)$。

记撤去的背景作用为 $V$、测试为 $T$、撤去后的核为 $E_*$，仍取全正外壁。由 $E_*e^V\ge1$ 及 Cauchy，
$$
            \log\frac{E_* e^{T+V}}{E_*e^V}
                     \le C_B+\tfrac12 \log E_*e^{2V}.
$$
固定大 $K$，$r=\lfloor l/K\rfloor$。对 $l$ 足够大将 $Q_{l/2}$ 划成 $n\le C K^3$ 片，每片含于一座 $Q_{r/8}(c)$，对应完整 $Q_r(c)$ 都含在 $Q_l$。写 $V_j$ 为相应作用。Hölder 给
$$
                   \log E_* e^{2V}
                   \le \frac1n\sum_{j=1}^n\log E_* e^{2n V_j}.
$$
取 $B\ge1$ 无妨。若 $l\le c_0 s$，取 $c_0=c_0(A,K)>0$ 充分小，则
$$
                2n A\max\{H_s/H_r,\Gamma_r/\Gamma_s\}
                    \lesssim_{A,K} (l/s)^{3-2\beta_0}\le1 ,
                         \qquad 2\beta_0<3/2 .
$$
故每项相对 $r$ 都在 $M_r$ 的上盖内。具体先给出 $Q_r(c)$ 外角，按全对齐比较取该小盒的正壁，再用 Ginibre 放大非负测试。由此 $M_l\le C_B+M_r/2$，有限个小 $l$ 由自旋有界处理。较大 $l\le s$ 把测试再划成有界多个半径 $c_0 s$ 以下的小盒应用 Hölder 即可，每座允许的 $B$ 放大固定倍，不改变 $c_0$。证得 (1)。该证明未把触及硬壁的整层增压估为常数。

## 小窗四荷

当 $1\le t\le r\le s$，在 $Q_r$ 的上述内核中，$I\subset Q_{r/8}$ 是一座边长 $t$ 的格盒。写
$$
                   Y_I=\left(\operatorname{Av}_{i\in I} z_i^2\right)^2.
$$
则
$$
      \boxed{\qquad
                 |E_\xi Y_I|\lesssim b_r^2 .
       \qquad}                                                      \tag{2}
$$
特别已包括 $t=1$。另有同区域、边长与 $r$ 同阶的磁窗 $Z_J=\operatorname{Av}_{j\in J} z_j$ 满足 $|E_\xi Z_J|\lesssim a_r$，由 (1) 即可。若两个内核只在一次场不同，$|h_i^+-h_i^-|\le e H_s$，则这两种读数的条件均值差分别至多为 $C e b_r^2,C e a_r$，所给外角相同。

只须证 (2) 和其差分。$t$ 与 $r$ 可比时直接用 (1) 及 Hölder，以下以 $I$ 附近格点为中心，取半径 $R\asymp r$ 且 $Q_{8R}\subset Q_r$，例如 $R=\lfloor r/32\rfloor$。可要求 $I\subset Q_{2t}$、$R\ge100t$。先撤 $Q_R$ 中的两场，余下的有场内核仍记 $E_*$，撤去的作用记 $V$。由 (1) 和 Jensen，$E_*e^{V}$ 一致有正下界。

按倍增半径 $k=4t,8t,\ldots$ 将 $Q_R$ 划成中心格盒和各层，末层并到前层以使最后半径与 $R$ 可比。记各层作用为 $V_k$。在 $E_*$ 下对任意固定 $p<\infty$ 有
$$
 \begin{aligned}
      \|Y_I\|_p&\lesssim_p b_t^2,\\
      \|V_k\|_p&\lesssim_p \omega_k,\qquad
                         \omega_k=(k/r)^3 b_k/b_r,\\
      \|e^{V_k}-1-V_k\|_p&\lesssim_p\omega_k^2,\qquad
      \|e^{V_k}-1\|_p\lesssim_p\omega_k .
 \end{aligned}                                                       \tag{3}
$$
任意外侧若干层总作用的指数同样有一致各阶矩。这些由 (1) 用于相应窗口即得，必要时把一层分成固定多个小格盒。使用 $a_k/a_r\lesssim b_k/b_r$，见[严格历史 (1)](../aperture/kernel.md#原格的接线谐波与真盒条件密度)。把 $V_k$ 按其四种带号荷分开，每一项满足同样的线性界。

在无场区间可用[任意角表下的共同转角 (2)](../wire.md#两张角表的共同转角)。具体将支在内盒、总荷 $j$ 的读数条件于外层并同时给出内盒共同转角轨道，则其均值的模至多为原模乘 $\tau_{|j|}(l,L)$。$l,L$ 是内盒和外层半径。对本节只需
$$
           \tau_4(l,L)\lesssim (b_L/b_l)^2,\qquad
           \tau_j(l,L)\lesssim b_L/b_l\quad(j\ge2).
$$
由[接线两阶](../aperture/kernel.md#两阶接线)及[二端对数凹性](../../os/terminal.md#两个方向的比较)即得，半径相差固定倍以内时只用一作界。连续两次使用时，第一次条件于中层的读数仍保留原来总荷，因为中层以内无场，条件核与共同转动对易。

计算 $E_*[Y_I e^V]$。全不取场的项直接过到 $R$ 得 $C b_r^2$。其余项按首个取 $e^{V_k}-1$ 的层分解，其内各层取一，外侧保留全部指数。

* 在 $k$ 取二阶余项，先把 $Y_I$ 预测到 $k$ 层内缘，其任一固定阶范数至多 $C b_k^2$，用四荷转角、条件 Jensen 和 (3)。再用 Hölder 得 $C b_k^2\omega_k^2$。
* 只取 $V_k$ 的某一带号荷，乘积总荷最少为二。按下一非空层 $l>k$ 分解，即中间层取一，$l$ 层取 $e^{V_l}-1$，更远层保留指数。第一次预测同上，乘入该带号项，第二次再过到 $l$ 层内缘。用二荷转角、条件 Jensen 和 (3)，得 $C b_k b_l\omega_k\omega_l$。没有下一非空层时，第二次过到 $R$，得 $C b_k b_r\omega_k$。

若两层相邻，上述第二次只用 Hölder，所写单位在固定倍率内一致。由于
$$
             \sum_k \omega_k b_k/b_r
             \lesssim \sum_{k\le C r}(k/r)^{3-4\beta_0}\lesssim1
$$
按倍增档求和，两类合计为 $O(b_r^2)$。除以分母即证 (2)。

最后说明差分，在整个 $Q_r$ 的条件核里对一次场插值。式 (1) 不直接控制触及边缘的整盒一次场。先改 $Q_R$ 内的场。此时 $E_*$ 不变，指数的导数有 (3) 中相应的 $e\omega_k$ 界和外侧各层合计的 $O(e)$ 界，二阶余项的导数仍有 $C e\omega_k^2$，逐项求导即得所写差分。其余一次场的变化读数 $L=\sum \delta h_i X_i$ 在插值核中满足 $\|L\|_2\lesssim e$。确实按到边界的距离分倍增层，距离 $d$ 的层用 $O((r/d)^2)$ 座边长与 $d$ 同阶的小格盒覆盖，每座用 (1) 在较大完整盒内估计，深度有界用自旋有界。三角不等式给
$$
        \|L\|_2\lesssim e H_s \sum_{d\le Cr} r^2 d\,a_d\lesssim e ,
$$
因 $a_d/a_s\lesssim(s/d)^{\beta_0}$，$\beta_0<1$。用 $Y_I$ 与 $L$ 的协方差，先给出 $Q_R$ 外角，再用已证 (2) 于 $Q_R$ 内得 $C e b_r^2$。窗口过大时在一开始用 (1) 和同一层和界即可。对 $Z_J$ 直接用 (1) 和 $\|L\|_2$ 处理全段。
