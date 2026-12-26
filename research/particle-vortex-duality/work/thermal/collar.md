# 有界柱曲率下只需自由盒单标的一阶预测

**条件推导，待复核。** 取三维临界自由 XY，假设[标准柱曲率](../../../ising-to-o-n/work/os/vector/twist.md#把三维环带压到一个标准柱体)一致有界。本页在这一假设下把标准的热形变估计降到**每种插入一个单标的一阶范数**。关键是把小区域的角记录换到较大的一道壳时，将不受控的密度比吸入删边图本身。

## 结论

用[体形变的尺度 (1)](volume.md#尺度与输入)，$\beta_c=\beta_\chi,\ \varepsilon_e=E_e-\mathbb E_c E_e,\ p_l=\lambda_l^{-1}$。给 $Q_l=Q_l(e^-)$ 最外格层的全部自旋，记
$$
       h_U(l)=\mathbb E_{Q_{4l}}^{\rm free}
                 \big|\mathbb E[U\mid s_{\partial Q_l}]\big|,
                      \qquad U=\varepsilon_e,\ j_e.                \tag{1}
$$
内外均用临界规格，$l\ge 2$。假定 $h_{\varepsilon}(l)\lesssim p_l$。若 $d_0\le7/4$，则有[体形变](volume.md#体扰动)和[真实整空间升温](hot.md#同一原列的结论)的全部结论。允许从任意给定磁列再共同选一次。

由同一柱曲率条件，[单键整壳二阶预测](../shell/edge.md)给 $h_j(l)\lesssim l^{-2}$，故还有[实际单流的紧支热级数及所有参数导数](subtraction.md#积分约定)，在真空相位方差界下再有[实际单流的整空间升温](global.md)。完整相位微分含接触项的结论见[多流紧支形变](partition.md)及[整空间背景](background.md)。没有假定最坏的外角记录、所有内部偶读数的预测速率或混合双标的预测。热单标界可通过[选择温度单位](unit.md)满足，仍未从曲率界推出物理能量指数及热差非零。

更一般地，若[小接线严格幂 (1)](../../../ising-to-o-n/work/xy-cft/smoothing/pin.md)的幂次为 $\gamma>1/2$，则只须 $2d_0<3+\gamma$。可取 $\gamma<1$。下文仅用该不等式
$$
             T(Q_u,\partial Q_v)\lesssim (u/v)^\gamma
                              \qquad(1\le u\le v/8)                 \tag{2}
$$
及固定比例的柱曲率比较。按[曲率 Rayleigh 比较](../../../ising-to-o-n/work/lee/phase/rayleigh.md)，(2) 在任意删边子图中有效。取 $\gamma=1/2$ 只需[小接线平方根界](../../../ising-to-o-n/work/xy-cft/stress/hole.md)，给 $d_0<7/4$。

## 整块与整壳的总变差

在任一临界自由删边图 $G$ 中，令 $X$ 读取 $Q_u$ 的任意原角，$Y$ 读取距中心至少 $v$ 的任意原角。上式条件下有
$$
       \left\|\mathcal L_G(X,Y)
                  -\mathcal L_G(X)\otimes\mathcal L_G(Y)\right\|_{\rm TV}
                           \lesssim (u/v)^\gamma .                  \tag{3}
$$
可先在有限图上证明。只需处理 $v/u$ 充分大。取 $m=\lfloor\sqrt{uv}\rfloor$，删去 $Q_m$ 出边，记删后图为 $H$。$A$ 取两端全部观测点，$B$ 为切口全部端点。由[自由角锁定删边式](../../../ising-to-o-n/work/xy-cft/stress/hole.md#回到删边)，
$$
                  p_A^G\le \exp\{T_H(B,A)^2\}\,p_A^H .
$$
切口在 $H$ 中分两侧，故相对角曲率相加。由 (2)，内侧至多 $C(u/m)^\gamma$，外侧至多 $C(m/v)^\gamma$，外端可扩大至整个远壳及以外。平方后得到 $C(u/v)^\gamma$。总变差至多此阶，按边缘收缩和 $H$ 中两端独立即得 (3)。同一证明还给出只在半径 $v$ 处删断外部时，$Q_u$ 记录的总变差至多 $C(u/v)^{2\gamma}$，因为只付一次内侧小接线。这里用到了**自由角**比较中的平方。

## 小端的一阶范数转给一次内切口

设 $B$ 是 $Q_u$ 中任一局部读数，$\mathbb E_c B=0$。记 $M=\mathbb E_{Q_{4u}}^{\rm free}|B|$。对 $l\ge 64u$ 有
$$
     \boxed{\quad
        \mathbb E_{Q_{4l}}^{\rm free}
                |\mathbb E[B\mid s_{\partial Q_l}]|
                     \lesssim M(u/l)^\gamma .
     \quad}                                                        \tag{4}
$$
先取包含 $Q_{4l}$ 的大临界自由图 $G$，令 $G'$ 为只删去 $Q_{4l}$ 出边的图。置 $Y=s_{\partial Q_{8u}}, Z=s_{\partial Q_l}$，另删一次内切口 $I$ 即 $Q_{4u}$ 的出边，结果加下标 $I$。写 $F=\exp(-\beta_c\sum_{e\in I} E_e)$，$v_G(Y)=\mathbb E_G[F\mid Y]/\mathbb E_G F$。给出 $Y$ 后，切口在内侧。因而 $v_G$ 正是 $G_I$ 对 $G$ 在 $Y$ 及全部外部记录上的密度。令
$$
           b(Y)=\mathbb E_G[B\mid Y],\qquad h(Y)=b(Y)/v_G(Y).
$$
有 $\|h\|_\infty\le CM$。事实上在 $Q_u$ 和 $Y$ 的联合记录上作 $I$ 这一切，删边比较的费用为常数，且在 $G_I$ 中 $Q_u$ 有 $Q_{4u}$ 自由盒边缘并独立于 $Y$。对 $|B|$ 积分即给 $|b|\le CM v_G$。

显然 $\mathbb E_{G_I}h=\mathbb E_G B$。外切口对 $G_I$ 的 $Y$ 边缘影响至多 $C(u/l)^{2\gamma}$，由 (3) 后的单端式得
$$
           |\mathbb E_{G'_I}h|\le|\mathbb E_G B|
                                     +CM(u/l)^{2\gamma}.
$$
给出 $Y$ 后 $b$ 及 $\mathbb E_G[F\mid Y]$ 在 $G'$ 中不变，故对任意 $|a(Z)|\le1$，
$$
     \mathbb E_{G'}[B a(Z)]
          =\frac{\mathbb E_{G'} F}{\mathbb E_G F}
                                  \mathbb E_{G'_I}[h(Y)a(Z)] .       \tag{5}
$$
此常数比等于 $\mathbb E_{G_I} F^{-1}/\mathbb E_{G'_I} F^{-1}$，因在内切口端点对外切口使用**单向**删边密度上界，至多 $\exp(C(u/l)^{2\gamma})$。现在在 $G'_I$ 上用 (3) 控制协方差项，得右侧绝对值至多 $C|\mathbb E_G B|+CM(u/l)^\gamma$。固定 $u,l$ 后送大图至全格，首项消失，对 $a$ 取上确界即得 (4)。整个论证未对稀有 $Y$ 记录除以无下界的真边缘来估算原条件核。

## 应用于一对热标

对间距加一为 $s$ 的两枚热键，在各自半径 $cs$ 的小盒作单标预测，$c$ 足够小。把两份预测的乘积减去常数 $\mathbb E_c\varepsilon_e\varepsilon_f$，所得 $B$ 支在以 $e^-$ 为心的 $Q_{2s}$，均值为零。若 $s$ 太小，直接使用原乘积减同一常数。由[多盒一阶预测 (3)](pair.md#用自由盒一阶范数预测多个标签)及 (1) 的能量假设，$M\lesssim p_s^2$。给更远一层时，$B$ 与原中心化乘积有相同预测。用 (4) 得到
$$
    \mathcal N_l(\varepsilon_e\varepsilon_f-
                          \mathbb E_c\varepsilon_e\varepsilon_f)
                \lesssim p_s^2(s/l)^\gamma
                        \qquad(l\ge 128s).
$$
这给出[小幂配对条件 (2)](pair.md#可用的局部界)，取 $\kappa=\min(\gamma,2d_0)$。单磁预测已经由[全对齐外角](../../../ising-to-o-n/work/xy-cft/separated/outer.md)及[一臂上界](../../../ising-to-o-n/work/continuity/arm.md#结论)得到。套用该页估计即得本页结论。
