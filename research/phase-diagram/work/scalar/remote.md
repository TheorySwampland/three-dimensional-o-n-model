# 远端的归一化作用只需当地一个有限矩

研究推导，待复核。沿[外端参考窗](orbit.md)和[主方向分离](line.md)。记 $N=N_i,\ T=2^{J_i},\ R=TN$，$D=D_{i,J_i}$。固定两个非零、光滑、非负的窗 $f,g$，支于 $3<|x|<5$ 内的两个互离小球。取
$$
      Y_i=\frac{1}{R^6g_R}\sum_{x,y} f(x/R)g(y/R)E_{xy},
      \qquad H_i=\operatorname{Cov}(U_i,Y_i).
$$
$g_R$ 是轴向普通二点，$E_{xy}=\cos(\theta_x-\theta_y)$。由[外端首标量](orbit.md#靠外端固定一次参考窗)与[严格正三点系数](../../../ising-to-o-n/work/xy-cft/oddgain/simple.md#两磁点必有严格正耦合)，有
$$
                  cD\le H_i\le CD,\qquad
                      H_i\gtrsim T^{-\rho_0}.
$$
系数在不动场族上有统一正下界，且两窗的二阶与四阶矩有界。定义
$$
             \ell_i(V)=H_i^{-1}\operatorname{Cov}(V,Y_i).
$$
以下坐标以 $N$ 格为单位。对 $V$ 支在 $Q_{SN}$、$S$ 固定，记 $\nu$ 为 $Q_{64(S+1)N}$ 当地自由律，半径取整。对某个固定足够大但有限的 $M$，
$$
 \boxed{\begin{aligned}
       |\ell_i(V)|&\le C_S\|V\|_{L^M(\nu)},\\
       |\ell_i(\tau_z V)-\ell_i(V)|
               &\le C_{S,C_0} (|z|/R)\|V\|_{L^M(\nu)}
                       \quad (|z|\le C_0 N).
 \end{aligned}}                                                      \tag{1}
$$
$z$ 按格步计。允许 $V$ 为复函数。可先作内部正交群平均，因为 $Y_i$ 不变。没有要求在未平移的 $V$ 上施加任何光滑性条件。

## 同时平移两个窗

先将远测的乘积权换成任意光滑 $h(u,v)$，支撑仍在固定有隙的两块中，且距球 $B_1$ 有固定正隙。不改变 $H_i$。由 Wick 及固定尺度比较，$Y_i(h)$ 二阶范数不超过 $C\|h\|_\infty$。所以若 $V$ 满足[位置差分 (1)](line.md)，先中心化后用该页 (2)，再将 $V$ 投到半径 $R$ 的球外，即有
$$
            |\operatorname{Cov}(V,Y_i(h))|
                              \le C_S D\|h\|_\infty .
$$
中心化常数由[单向删边](../../../ising-to-o-n/work/ising-ii/annulus/twist.md#任意记录与删边集合)控制，差分不变。

对一般 $V$，在 $|w|<N/4$ 取一张非负光滑概率格窗 $k_N(w)$，由固定窗缩放并归一化。用全格平移不变性将两个读数同时平移 $w$ 后平均。写 $\tau_w Y_i(h)=Y_i(h_w)$。在 $w/N$ 上乘一个等于一的紧支截断并在固定大周期展开，得
$$
       h_w=\sum_{m\in\mathbb Z^3} e^{2\pi\mathrm i m\cdot w/(bN)}
                  h_{i,m},\qquad
       \|h_{i,m}\|_\infty\le C_q(1+|m|)^{-q}\|h\|_{C^q}.
$$
这是对 $h(u-w/R,v-w/R)$ 取 Fourier 级数，$b$ 为周期。各 $h_{i,m}$ 都支在固定的稍大两块。每一项将相位并入 $k_N$，于是近端换成
$$
            V_{i,m}=\sum_w k_N(w)e^{2\pi\mathrm i m\cdot w/(bN)}
                                    \tau_w V.
$$
差分全移到系数。[主方向分离](line.md)只用固定起始盒，取其支撑参数为 $4(S+1)$，则所用自由参考图包含每个平移后的 $\nu$ 盒。逐项切出平移后的 $\nu$，有
$$
                \|\nabla^\gamma V_{i,m}\|_M
                    \le C_\gamma N^{-|\gamma|}
                         (1+|m|)^{|\gamma|}\|V\|_{L^M(\nu)} .
$$
故按上段取 $q>k_1+4$ 可绝对求和。得 (1) 第一式，常数随 $\|h\|_{C^q}$ 线性变化。第二式只需在远端作一次窗差，$C^q$ 范数至多 $C|z|/R$。

## 两个不同方向的信号

由定义，$\ell_i(U_i)=1$。但对[峰值插入](orbit.md#每条极限轨道的两端)有
$$
               |\ell_i(X_i)|\le C T^{-\rho}/H_i
                                      \lesssim T^{\rho_0-\rho}\to0. \tag{2}
$$
这里直接投到半径 $R$ 的球外，未涉及位置平移。对任意有界物理位移的 $\tau_z X_i$ 同样成立，只须把球缩为 $R/2$ 并平移中心。所有这些插入对远处相隔的局部读数都可先投到一张固定小物理壳，预测的 $L^p(\nu)$ 对任意固定 $p$ 一致有界，按[峰值的历史](peak.md)及[有限矩传递](transfer.md)，从而可与 (1) 配合。
