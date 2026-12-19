# 中间相会放大易轴各向异性响应

## 结论

考虑三维最近邻铁磁 XY 自由态，点积归一化 $G_{xy}=\langle z_x\bar z_y\rangle$，$z_x=e^{i\theta_x}$。记

$$
Q_R=[-R,R]^3\cap\mathbb Z^3,\quad
X_R=\sum_{x\in Q_R}G_{0x},\quad B_R=\sum_{x\in Q_R}G_{0x}^2,\quad
D_R=X_R^2/R^3 .
$$

取大整数 $L$，两个盒 $A=Q_R$、$D=LR e_1+Q_R$，$f=\mathbf1_A+\mathbf1_D$，$z_f=\sum_x f_x z_x$。连接两盒的走廊取

$$
P_R=\{(t,w)\in\mathbb Z\times\mathbb Z^2:0\le t<LR,\ |w|_\infty\le R/2\}.
$$

定义零场方差、温度响应、易轴各向异性响应

$$
V_R=\langle|z_f|^2\rangle,\quad
E_R=\sum_{e=\{u,v\}}\operatorname{Cov}(|z_f|^2,\cos(\theta_u-\theta_v)),\quad
H_R=\sum_{u\in P_R}\langle z_f^2\bar z_u^2\rangle.
$$

$E_R$ 是所有单边微分的非负和，可以无穷大。$H_R/4$ 恰为把指数增加 $s\sum_{u\in P_R}\cos(2\theta_u)$ 后，$\langle(\Re z_f)^2\rangle$ 在 $s=0$ 的导数。后式直接把 $\Re z_f$ 和 $\cos(2\theta)$ 展开，保留中性荷即可。走廊有限，不存在此偏导数的极限交换问题。

**定理。** 若存在中间相 $\beta_\chi<\beta_m$，则对该开区间中几乎每个 $\beta$、每个 $\epsilon>0$，有一列二进半径 $R\to\infty$，同时满足

$$
\begin{aligned}
D_R&\ge c,\qquad B_R\le C\log R\,D_R,\\
\frac{H_R}{V_R}&\ge c_{\beta,\epsilon}\,
                 \frac{R B_R}{(\log R)^{3+\epsilon}},\\
\frac{H_R}{E_R}&\ge c_{\beta,\epsilon}\,
                 \frac{R B_R}{(\log R)^{5+2\epsilon}}.                      \tag{1}
\end{aligned}
$$

尤其在该区间的正测度温度集上，如能证明某个 $\delta>0$ 下的

$$
H_R\le C_\beta R^{1-\delta} B_R(E_R+V_R)                                     \tag{2}
$$

对全部大尺度或下文所取纪录尺度成立，便会产生矛盾。这个条件只需控制**相对**响应，而且允许在平方泡图外再损失严格小于一次的幂。本文未证明 (2)。

较早的[电荷二关联估计](sharpness/charge.md)把宏观荷进一步用 Cauchy–Schwarz 合并为两个重荷。这里保留两条原有外腿，因而读数为易轴响应，并利用[镜面折叠](../sector/fold.md)选择尺度。

## 纪录半径

由[镜面折叠下界的推论](../os/reflection.md)，在 $\beta_\chi\le\beta\le\beta_m$ 时，可选无界的二进尺度列使

$$
D_R\ge c,\qquad X_s/X_R\le C(s/R)^{3/2}\quad(1\le s\le R).                    \tag{3}
$$

具体地，若二进 $D_r$ 无界，取 $D_R$ 的历史纪录。若有界，则折叠下界 $D_R\max_{r\le R}D_r\gtrsim1$ 给出一致正下界；非二进半径由夹逼允许常数。后一情形的比较常数允许依赖 $\beta$。按二进壳求和得 $B_R\le C D_R\log R$。

$L$ 可以预先取定而不依赖 $\beta$。由[滑动红外与同侧反射比较](scale.md)，对每个固定 $M\ge1$，沿 (3) 的尺度有

$$
G_{xy}\ge c_M X_R/R^3\quad (|x-y|_\infty\le MR),\qquad V_R\asymp R^3 X_R.
$$

第一个结论用 (3) 令一层厚壳含正比例质量，再以轴向对数凸性外推。其常数不用于选择 $L$。第二式的下界在单个盒的重叠计数中即有，上界用 $X_{(L+2)R}\lesssim_L X_R$。

## 有限尺度的乘积不等式

在上述尺度，

$$
\boxed{\quad H_R E_R\ \ge\ cR^4 X_R^4
                 \ \ge\ c'R D_R V_R^2 .\quad}                               \tag{4}
$$

写 $U_u=\sum_{x\in A}G_{xu}$，$W_u=\sum_{y\in D}G_{yu}$。对 $u\in P_R$，$v=u+e_1$，记 $e=\{u,v\}$。由[有限图行列式界与移荷引理](sharpness/charge.md)并取自由极限，

$$
2\operatorname{Cov}(\cos(\theta_x-\theta_y),\cos(\theta_u-\theta_v))
  \langle z_x z_y\bar z_u\bar z_v\rangle
\ \ge\ (G_{xu}G_{yv}-G_{xv}G_{yu})^2 .
$$

对 $x\in A,y\in D$ 求和，用 Cauchy–Schwarz 及 $u,v$ 为相邻点时统一的移荷因子，得

$$
|U_u W_v-U_v W_u|
\le C\left(\operatorname{Cov}(|z_f|^2,\cos(\theta_u-\theta_v))
                    \langle z_f^2\bar z_u^2\rangle\right)^{1/2}.              \tag{5}
$$

放大到 $f,f$ 使用了各项非负。令 $b_u=U_u/(U_u+W_u)$。在每条走廊直线左端 $t=0$ 有 $U_u\ge X_{R/2}\ge cX_R$，$W_u\le C X_R/(L-1)$，右端 $t=LR$ 对调。后两个比较只用滑动红外界与固定倍数上比较，故可统一取 $L$ 使两端 $b$ 相差至少 $1/2$。整条线上 $U_u+W_u\ge c_L X_R$，由 (3) 后的二点下界。用

$$
|U_u W_v-U_v W_u|=(U_u+W_u)(U_v+W_v)|b_u-b_v|
$$

沿线求和，再数至少 $R^2$ 条直线，得 (5) 左侧的总和至少 $c_L R^2 X_R^2$。右侧再次 Cauchy–Schwarz 即得 (4)。

## 温度预算

在任一闭区间 $[a,b]\subset(\beta_\chi,\beta_m)$，所有二进 $R\ge2$ 都有

$$
\int_a^b E_R(\beta)/V_R(\beta)\,d\beta
\le\log V_R(b)-\log V_R(a)
\le C\log R.                                                                 \tag{6}
$$

第一次不等式先在有限自由盒对 $\log V_R$ 积分。有限盒的每一项均非负，固定 $R$ 和边时极限存在，故 Fatou 足够。最后一式只用 $V_R\le\|f\|_1^2$ 与对角贡献 $V_R\ge\|f\|_2^2$。

对 $R=2^k$ 将 (6) 除以 $k^{2+\epsilon}$ 后求和。几乎每个温度上全部充分大的二进 $R$ 都有 $E_R/V_R\le C_{\beta,\epsilon}(\log R)^{2+\epsilon}$。可先对有理 $\epsilon>0$ 作可数交，再对闭子区间作可数穷竭。此界保持在依赖 $\beta$ 的纪录子列上。与 (4) 及 $B_R\le C D_R\log R$ 合用得 (1)。

最后，若在这样的温度 $X_R=R^{s+o(1)}$ 及 $H_R/V_R=R^{y_2+o(1)}$，则 (4)、(6) 给 $y_2\ge 2s-2$。若只给上极限，取使 $D_R$ 创纪录且 $\log X_R/\log R$ 趋上极限的子列即可，只要上极限大于 $3/2$。等于 $3/2$ 的情形由 (3) 处理。这个 $y_2$ 只按上述线性响应定义，尚未假定或证明它等于某个连续极限算符的本征指数。
