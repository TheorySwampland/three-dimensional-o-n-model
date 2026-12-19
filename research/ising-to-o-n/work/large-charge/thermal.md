# 正场刚度的温度变化与亚临界柱

三维最近邻 XY 模型取 $\beta=\beta_\chi$，以下沿**减小逆温度**的方向从 $\beta$ 移至 $b=\beta-s$。在任一 $b\in[\beta/2,\beta]$、$0<h\le1$ 下先取自由盒穷竭。写 $P_b(h)$ 为正场增压，$M_b(h)$ 为纵向磁化，并记
$$
 \chi_b=M_b/h,\quad K_{b,h}(x)=\langle\sin\theta_0\sin\theta_x\rangle_{b,h},\qquad
 \rho_b=\frac{h^2}2\sum_x x_1^2 K_{b,h}(x),\quad D_b=hM_b-P_b .
$$
省去逆温度下标时一律在 $\beta$ 取值，仍写
$$
 A=hM,\quad \xi^2=\rho/A,\quad Q=A\xi^3,\quad
 \delta=D/A,\quad L=\sqrt{\rho/D}=\xi/\sqrt\delta .
$$
记 $g_b$ 为零场化学势增压，$m_{\rm ax}(b)$ 为零场轴向指数质量，$T_R(b)$ 为题设标准自由侧壁柱在 $b$ 的固定端曲率。

## 无条件的温度窗口

有常数 $c,C>0$ 只依赖临界模型。对 $0\le s\le\beta/2$ 有
$$
 \boxed{\quad
 \rho_{\beta-s}\ge\rho\exp\left(-C\int_{\beta-s}^\beta \chi_a\,da\right),
 \qquad D_{\beta-s}\le D+3\int_{\beta-s}^\beta M_a^2\,da .
 \quad}                                                                \tag{1}
$$
尤其在 $0\le s\le 1/\chi$ 且 $h$ 充分小时，
$$
 \boxed{\begin{aligned}
 g_{\beta-s}(\mu)&\ge c\rho\mu^2-D-3s M^2,\\
 m_{\rm ax}(\beta-s)^2&\le C\frac{D+sM^2}{\rho}
                   =C\frac{\delta+s\chi}{\xi^2},\\
 T_R(\beta-s)&\ge c R\rho
  \qquad\left(16\le R\le c\,\frac{\xi}{\sqrt{\delta+s\chi}}\right).
 \end{aligned}}                                                       \tag{2}
$$
这没有要求 $R$ 是纪录半径。取 $R=\lfloor c_1\xi/\sqrt{\delta+s\chi}\rfloor$、$c_1>0$ 固定且充分小，有
$$
 T_R(\beta-s)\ge c Q/\sqrt{\delta+s\chi}.
$$
故在 $s\le1/\chi$ 时可保留半径为小常数乘 $\xi$ 的 $cQ$ 曲率下界。在 $s\le\delta/\chi$ 时可保留半径为小常数乘 $L$ 的 $cQ/\sqrt\delta$ 下界。两种取法的温度宽度乘相应半径的平方，均与 $\rho/M^2$ 同阶。

## 距离平方在标记步处分开

固定有限自由立方盒 $\Lambda$，边长至少二。暂取普通边强度 $a\in[\beta/2,\beta]$、场 $h$。写 $K(x,y)$ 为该盒横向核，$d(x,y)=|x_1-y_1|$，并定义
$$
 V=\sum_{x,y\in\Lambda}d(x,y)^2 K(x,y),\qquad
 S=\sum_{x,y\in\Lambda}K(x,y),\qquad
 \rho_{a,\Lambda}=\frac{h^2 V}{2|\Lambda|}.
$$
要证
$$
 \partial_a V\le C\chi_a V.                                            \tag{3}
$$

用[双端导数界 (1)](derivative.md) 得
$$
 \partial_a K(x,y)\le\sum_{i\sim j}^{\rm 有向} K(x,i)K(j,y).
$$
由 Ward 等式与磁化的增边单调性，$\sum_y K(j,y)=m_j/h\le M_a/h=\chi_a$。在标记边处用
$$
 d(x,y)^2\le3[d(x,i)^2+1+d(j,y)^2].
$$
第一项先对 $y$ 求和，第三项先对 $x$ 求和。由于每点度数至多六，
$$
 \partial_a V\le 36\chi_a V+18\chi_a S .
$$
立方对称使 $3V\ge\sum_{x\ne y}K(x,y)$。对任意近邻 $i,j$，只保留直接跳一步后立即停止的开路，就有 $K(i,j)\ge c>0$，因为 $a\ge\beta/2$，单次变动的配分比至少为 $e^{-6\beta-1}$。所以 $V\ge c|\Lambda|$，而对角项 $\sum_x K(x,x)\le|\Lambda|$。于是 $S\le C V$，证得 (3)。在此处把距离平方分开避免了对开路长度与位移二阶矩的乘积作尾部估计。

固定 $h$ 后对 $\log\rho_{a,\Lambda}$ 积分，再由[固定正场的统一指数衰减](../lee/screen.md)及深内点收敛取自由穷竭。有限盒的体积平均在两个端点分别趋于全格 $\rho_{a}$，右侧积分只含全格磁化，得到 (1) 首式。

## 相对熵与质量

在有限盒内，相对零场的增压对 $a$ 的导数为逐边点积增量之和除以体积。每条增量非负且至多 $M_a^2$。上界是因为[横向核与纵向截断核](../lee/phase/stop.md)各自不超过零场单分量核，余下的两点磁化乘积由增边至全格控制。故
$$
 0\le P_\beta-P_{\beta-s}\le3\int_{\beta-s}^\beta M_a^2\,da .
$$
又 $M_{\beta-s}\le M$，即得 (1) 次式。

对 $s\le1/\chi$，$\int_{\beta-s}^\beta\chi_a\,da\le1$。在 $\beta-s$ 处用[相对熵下界 (1)](entropy.md)，该式的联合凸性与横向核比较对任一固定正逆温度成立，故得 (2) 的增压下界。由[零压区 (6)](../lee/potential.md)取 $\mu=m_{\rm ax}(\beta-s)$ 得质量上界。再取 $\mu=1/R$，在所给半径范围内使 $D+3sM^2\le c\rho/(2R^2)$，按[压强与自由柱 (7)](proof.md)得最后一式。该跨尺度比较左式只需压强的接线层上界，常数对上述逆温度区间一致。

临界性用于 $\chi\to\infty$ 与 $\xi\gtrsim\sqrt\chi\to\infty$，见[相对熵估计](entropy.md)。因此 $1/\chi\le\beta/2$ 及半径取整对充分小的场均有效。(1) 本身也适用于其它正逆温度的紧区间。这里得到的是大 $Q$ 在亚临界区间内所迫使的慢衰减。尚无与 (2) 矛盾的亚临界质量下界。
