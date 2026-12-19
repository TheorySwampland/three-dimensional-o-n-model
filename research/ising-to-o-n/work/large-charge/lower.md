# 从一个频率到全部小场

取三维最近邻 XY，$\beta=\beta_\chi$，用[单点估计](frequency.md)的自由柱与全格正场记号。写
$$
 V_h(t)=h^2\sum_x\langle\sin\theta_0\sin\theta_x\rangle_h(1-\cos(t x_1)),
 \qquad \rho(h)=\tfrac12 V_h''(0).
$$
以下不对二阶矩体积、指数质量与临界指数附加假设。先固定 $h>0$ 取全格自由极限。常数只依赖模型。

## 全尺度下界

对一切充分小的 $h>0$，
$$
 \boxed{\qquad
 \rho(h)\ \ge\ \frac{V_h(\sqrt h)}h
 \ \ge\ c \sqrt h\,\exp\!\left[-C\frac{\log(1/h)}{\log\log(1/h)}\right].
 \qquad}                                                               \tag{1}
$$
特别地可取任意固定 $\epsilon>0$ 得 $\rho(h)\ge c_\epsilon h^{1/2+\epsilon}$。在任意接近一的对数密度上可去掉损失。具体地，任意 $0<\delta<1$ 存在 $c_\delta>0$，使满足 $V_h(\sqrt h)\ge c_\delta h^{3/2}$ 的场集合 $E_\delta$ 有
$$
 \liminf_{a\downarrow0}\frac1{\log(1/a)}
 \int_a^1\mathbf 1_{E_\delta}(h)\,\frac{dh}h\ge1-\delta .                \tag{2}
$$
单独使用 $M(h)\gtrsim h^{1/3}$ 和 $M(h)^2\lesssim \rho(h)$ 只给 $h^{2/3}$ 的下界。这里还能保留一个非零频率。由[临界零剩余刚度](../continuity/onset.md)仍有 $\rho(h)\to0$。

## 跟踪相邻尺度比值

令 $R=2^j$，$T_j=\mathcal T_{2^j}$，取 $j\ge j_0$，其中 $j_0$ 是足够大的固定数。置
$$
 B_j=\max(1,T_{j-5}/T_j,T_{j-8}/T_j).
$$
对所有 $h>0$ 有
$$
 R^3 V_h(1/R)\ge c\exp(-C\sqrt{B_j})\min(T_j,h^2R^4).                     \tag{3}
$$
说明[单点证明](frequency.md)中常数的依赖。用半径 $R/256$ 与 $R/32$ 的嵌套盒。混合估计中出现的两种曲率均至多 $B_jT_j$。由 $z/(1+\log_+^2 z)$ 不减，固定端与两层软场的两个曲率之和至多
$$
 \frac{C B_j T_j}
 {1+\log_+^2(B_j T_j/(C R^3 V_h(1/R)))} .
$$
若 $R^3 V_h(1/R)<c\exp(-C_1\sqrt{B_j})T_j$，可固定 $C_1$ 足够大、$c$ 足够小，使此和至多 $T_j/4$。沿时间切断中间一层的全部出边并用[双端导数界](derivative.md)，正如该证明，得到 $h^2 R^4\le C_2 T_j$，其中 $C_2$ 与 $B_j$ 无关。取 $h_1=\sqrt{(1+C_2)T_j}/R^2$，在 $h\ge h_1$ 排除这个分支，$h<h_1$ 用 $V_h/h^2$ 随场不增，即得 (3)。

临界性此时通过[接线串联 (4)](../lee/series.md)的全尺度 $T_j\ge c_*>0$ 进入。另一方面，由[分段与贴片 (4)](partition.md)，对 $d=5,8$ 均有 $T_j\le C_d T_{j-d}$，故 $\log(T_{j-d}/T_j)$ 的负部一致有界。于是
$$
 \sum_{j=j_0}^m\log B_j
 \le C m+\sum_{d=5,8}\sum_{j=j_0}^m(\log T_{j-d}-\log T_j)\le C'm .        \tag{4}
$$
末步只留下开头有限项和末尾有限项，用了 $T_j$ 的统一正下界。没有要求相邻尺度刚度单调。

## 控制每一个场值

令 $h_j=2^{-2j}$，$v_j=V_{h_j}(2^{-j})/h_j^{3/2}$，$a_j=\log_+(1/v_j)$。由 (3)–(4)，
$$
 \sum_{j=j_0}^m \log(1+a_j)\le C m.                                    \tag{5}
$$
并且 $|a_{j+1}-a_j|\le C$。事实上对固定 $t$，$V_h(t)$ 随 $h$ 不减，由相位单调性对逐点源取复速度 $e^{\mathrm i t x_1}$ 并取单位体积极限得到，同时 $V_h(t)/h^2$ 不增。对固定 $h$，由轴向谱 $V_h$ 在 $[0,\pi]$ 不减，且 $V_h(2t)\le4 V_h(t)$ 由余弦差直接给出。因此相邻的 $v_j$ 比值双向有界，任一 $h\in[h_{j+1},h_j]$ 上的 $V_h(\sqrt h)/h^{3/2}$ 也与 $v_j$ 双边可比。

若 $a_m$ 很大，因相邻差有界，在 $m$ 之前至少 $c a_m$ 个连续指标仍有 $a_j\ge a_m/2$。这里可先用 $a_m\le a_{j_0}+C(m-j_0)$ 保证有足够的指标。代入 (5) 得 $a_m\log(1+a_m)\le C'm$，故 $a_m\le C''m/\log(2+m)$。利用区间比较及 $V_h(t)\le t^2\rho(h)$ 得 (1)。在 (5) 中对超过固定阈值的 $a_j$ 计数，再用上述区间的对数长度均为 $\log4$，即得 (2)。

## 对化学势纪录的直接限制

取 $0<\mu\le1$，$G=g(\mu)$，设
$$
 D=G/\mu^3\ge1,\qquad g(t)\le D t^3\quad (\mu\le t\le1).
$$
若原题三次增压失效，则有这样的 $\mu\downarrow0$ 且 $D\to\infty$。在全部充分小的此类 $\mu$ 上，
$$
 \boxed{\qquad
 V_h(\mu)\ge c\min\{G,h^2/\mu\}\quad(h>0),\qquad
 G\le C V_{\sqrt{\mu G}}(\mu) .
 \qquad}                                                               \tag{6}
$$
取 $R=\lfloor1/\mu\rfloor$。按[主文 (7)](proof.md)，$\mathcal T_R\ge c R^3 g(1/R)\ge c' D$。同时每个 $R/512\le r\le R$ 都有 $\mathcal T_r\le C D$。确实，该式右侧的增压自变量至少为 $\mu$，至多为 $8$。在 $[1,8]$ 由均摊估计 $g(t)\le\beta_\chi(\cosh t-1)$ 及 $D\ge1$ 仍有 $g(t)\le C D t^3$。代回几何加权和，余项一致有界。故可直接用[单点估计 (1)](frequency.md)的局部尺度版本。因 $\mu\le1/R\le2\mu$，有 $V_h(1/R)\le4 V_h(\mu)$，得 (6)。特别地 $g(\mu)\le C\mu^2\rho(\sqrt{\mu g(\mu)})$ 在这些纪录上成立。

这里取的是增压纪录，所测频率恰为原化学势。要闭合仍缺在这个指定场与频率同时趋零时排除 $G/\mu^3\to\infty$ 的上界。上述下界在有序相也可能成立，不能单独作为非高斯性的判据。
