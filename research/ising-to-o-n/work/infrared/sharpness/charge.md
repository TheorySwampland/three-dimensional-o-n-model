# 从二点温度响应到电荷二关联

## 结论

令 $z_x=e^{i\theta_x}$，$G_{xy}=\langle z_x\bar z_y\rangle$，$C_{xy}=\cos(\theta_x-\theta_y)$。所有有限图均用零场、自由边界、非负铁磁耦合。由 [双副本流表示](flow.md) 可得

$$
2\operatorname{Cov}(C_{xy},C_{uv})\,
   \langle z_x z_y\bar z_u\bar z_v\rangle
   \ \ge\ (G_{xu}G_{yv}-G_{xv}G_{yu})^2 .                                    \tag{1}
$$

这个行列式控制有一个涉及两种关联指数的推论。三维无限格点取自由态，令

$$
X_R=\sum_{x\in Q_R}G_{0x},\qquad
Y_R=\sum_{x\in Q_R}\langle z_0^2\bar z_x^2\rangle .
$$

假如磁化率阈值与固定角磁化阈值之间存在开区间 $(\beta_\chi,\beta_m)$，则对其中几乎所有 $\beta$，存在无界的尺度列 $R=8^j$，其上

$$
X_R\ge 2X_{R/8},\qquad
Y_R\ge c(\beta)\,\frac{X_R^4}{R^7(\log R)^2}.                                 \tag{2}
$$

特别地，如果在某候选区间内一组正测度的温度上存在 $X_R=R^{3-p+o(1)}$，$Y_R=R^{3-q_*+o(1)}$，则在该集合中几乎处处

$$
q_*\le 4p-2.                                                                    \tag{3}
$$

若两种点态关联分别具有均匀幂指数 $p,q$，则 $q_*=\min(q,3)$。反过来，在这组温度上证明 $q_*>4p-2$ 即可排除相应的中间相。此处没有证出所需的严格反向不等式，也未假定这些指数存在。单个端点的指数读数本身不够排除开区间。

## 有限图的行列式界

在 [流表示](flow.md) 的记号中，取 $h=\delta_x-\delta_y$，$d=\delta_u-\delta_v$，$a=\delta_x+\delta_y-\delta_u-\delta_v$。令 $\langle F,H\rangle_W=Z^{-2}\sum_k W(k)F(k)H(k)$，$D=(A_{h-d}-A_{h+d})/2$。双副本展开给出

$$
2\|D\|_W^2=\operatorname{Cov}(C_{xy},C_{uv}),\quad
\|A_a\|_W^2=\langle z_x z_y\bar z_u\bar z_v\rangle,\quad
2\langle D,A_a\rangle_W=G_{xu}G_{yv}-G_{xv}G_{yu}.
$$

最后一式用 $(h-d+a)/2=\delta_x-\delta_u$，$(h-d-a)/2=\delta_v-\delta_y$ 及交换 $u,v$ 后的等式。Cauchy–Schwarz 即给 (1)，点重合也无妨。比较 [Graham，附录 A](https://hexagonmath.org/pdf/2612.03136v1) 给出的上配对界，(1) 从下控制温度导数，并保留了合并到电荷二的分母。

## 移动有限个单位荷

这里证明一个用于合并近邻插入的小引理。对总和为零的整数荷 $\ell$，记 $P(\ell)=\langle e^{i\ell\cdot\theta}\rangle$。若 $e=(u,v)$ 的强度为 $J>0$，则

$$
P(\ell+d_e)\le
 \frac{e^J}{\min_{|m|\le\|\ell\|_1+1} I_m(J)}\,P(\ell),                       \tag{4}
$$

其中 $I_m$ 是 $e^{J\cos t}$ 的第 $m$ 个 Fourier 系数。常数与图大小和其它边强度无关。对反向移动同样适用。

删去 $e$，令 $F(n)$ 为剩余图净出量 $\ell-n d_e$ 的非归一化 Fourier 权重。固定剩余边的无向重数并给副本编号。对允许的定向，在 $z\notin\{u,v\}$ 把进入与离开半边尽可能配对，留下 $|\ell_z|$ 个未配半边，方向由 $\ell_z$ 确定。每个这种定向可配对的方式数是

$$
\prod_{z\ne u,v}\frac{\max(d_z^+,d_z^-)!}{|\ell_z|!},
$$

$d_z^\pm$ 分别为出入度。这个数由重数和固定的外部净出量决定，与 $n$ 无关。若外部度数不相容，则所有 $n$ 的贡献都为零。

固定无向配对后，半边被串成回路和链。接到外部未配半边的链方向已定，若不相容就无贡献。闭回路与同端返回链的定向数不依赖 $n$。若有 $L$ 条连接 $u,v$ 的链，其方向可独立选择。为给 $u$ 提供指定净出量，计数正比于

$$
\binom{L}{(L+b-n)/2},\qquad
|b|\le|\ell_u|+\sum_{z\ne u,v}|\ell_z|\le\|\ell\|_1,
$$

非整数或越界下标取零。这里 $b$ 是 $\ell_u$ 减去已定向链在 $u$ 的净出量。总荷守恒自动给出 $v$ 的条件。除以前述配对数再求和，$F(n)$ 是这些离散二项式的非负混合。因此在每个奇偶类中，$|n|$ 超过 $\|\ell\|_1$ 后沿各尾端递减，故 $\sup_n F(n)=\max_{|n|\le\|\ell\|_1+1}F(n)$。由

$$
ZP(\ell)=\sum_n I_n(J)F(n),\qquad
ZP(\ell+d_e)=\sum_n I_{n+1}(J)F(n)
$$

和 $\sum_n I_n(J)=e^J$ 即得 (4)。

例如，对任意两条最近邻有向边 $e=(u,v)$、$e'=(u',v')$，耦合落在同一正紧区间时，两次移动端点给

$$
\langle z_u z_v\bar z_{u'}\bar z_{v'}\rangle
   \le C \langle z_u^2\bar z_{u'}^2\rangle .                                  \tag{5}
$$

即使插入有重合，所移动的中间荷的 $\ell^1$ 范数也至多为 $4$。

## 宏观断面求和

取闭区间 $[a,b]\subset(\beta_\chi,\beta_m)$，常数允许依赖它。使用 [磁化阈值处的滑动红外界](extension.md) 及 [轴向对数凸性](../scale.md)。对整数 $R=8^j$，$j\ge1$，称 $X_R\ge2X_{R/8}$ 时该尺度合适。此时末段壳层质量至少 $X_R/2$，故 $G((R/8)e_1)\ge cX_R/R^3$。另一方面 $G((R/16)e_1)\le C X_R/R^3$，对数凸性及坐标比较给任意固定 $L$ 下

$$
G(t)\ge c_L X_R/R^3 \quad (|t|_\infty\le LR)
                                                                            \tag{6}
$$

（取 $j\ge2$，有限小尺度略去）。

取大整数 $M$，$s=MR$，$A=Q_R$，$B=Q_R+se_1$。取平行于 $e_1$ 的边集 $E_0$，每条边从 $(t,w)$ 到 $(t+1,w)$，其中 $0\le t<s$，$w\in\mathbb Z^2$，$|w|_\infty\le R/2$。记

$$
U_u=\sum_{x\in A}G_{xu},\qquad V_u=\sum_{y\in B}G_{yu}.
$$

在左端 $t=0$，$U_u\ge X_{R/2}\ge cX_R$，而 $V_u\le C X_R/(M-1)$，后者用跨尺度红外上界。右端 $t=s$ 对调。先固定 $M$ 充分大，则 $U/(U+V)$ 在每条线的两端相差至少 $1/2$。合适尺度由 (6) 保证沿整条线 $U+V\ge c_M X_R$。沿线用恒等式

$$
|U_uV_v-U_vV_u|=(U_u+V_u)(U_v+V_v)
  \left|\frac{U_u}{U_u+V_u}-\frac{U_v}{U_v+V_v}\right|
$$

并求和，得到

$$
\sum_{(u,v)\in E_0}|U_uV_v-U_vV_u|\ge c_M R^2 X_R^2.                          \tag{7}
$$

另一方面，记 $S_A=\sum_{x\in A}z_x$，$S_B$ 类似，$P=\sum_{(u,v)\in E_0}z_u z_v$。由带电配对上界及滑动红外比较，

$$
\langle |S_A S_B|^2\rangle\le C_M R^6 X_R^2,\qquad
\langle |P|^2\rangle\le C_M R^3 Y_{(M+2)R}.
$$

后一个估计用 (5)。对于固定整数 $K$，$Y_{KR}\le C_K Y_R$ 不需要预先得到电荷二点态正则性。用非负性和立方体交叠计数，

$$
Y_{KR}\lesssim |Q_{KR}|^{-1}\left\langle\left|\sum_{u\in Q_{KR}} z_u^2\right|^2\right\rangle .
$$

把大立方体分成 $O_K(1)$ 个直径至多 $R$ 的小块，分别估计二阶矩并用 Cauchy–Schwarz 即可。于是

$$
\sum_{(u,v)\in E_0}\sum_{x\in A,y\in B}
    \langle z_xz_y\bar z_u\bar z_v\rangle
 =\langle S_A S_B\bar P\rangle\le C_M R^{9/2} X_R\sqrt{Y_R}.                   \tag{8}
$$

把 (1) 应用于每个 $(x,y,u,v)$，用三角不等式、Cauchy–Schwarz、(7) 和 (8)，得

$$
\sum_{(u,v)\in E_0}\sum_{x\in A,y\in B}\operatorname{Cov}(C_{xy},C_{uv})
 \ge c_M\,R^{-1/2} X_R^3/\sqrt{Y_R}.                                        \tag{9}
$$

这是无限自由态中的有限和不等式。Ginibre 保证左端每项非负。

## 温度积分与合适尺度的密度

记 $T_R=\sum_{x\in A,y\in B}G_{xy}$。有限盒 $\Lambda$ 包住上述各点时，$\partial_\beta T_{R,\Lambda}$ 至少为 (9) 左端在该盒的值。对 $\partial_\beta\log T_{R,\Lambda}$ 积分，先仅保留 $E_0$ 的边，再令盒增长。有限和逐点收敛且非负，用 Fatou 得

$$
\log\frac{T_R(b)}{T_R(a)}
\ge \int_a^b \frac{1}{T_R}
 \sum_{(u,v)\in E_0}\sum_{x\in A,y\in B}\operatorname{Cov}(C_{xy},C_{uv})\,d\beta.
$$

所有温度上 $T_R\le C_M R^3 X_R$，而 $T_R(a)\ge c_M R^4$，$T_R(b)\le C_M R^5$，故

$$
\int_a^b\mathbf1_{\{X_R\ge2X_{R/8}\}}
       \frac{X_R^2}{R^{7/2}\sqrt{Y_R}}\,d\beta\le C_{a,b}\log R .              \tag{10}
$$

没有假定无限体积导数可与极限互换。

每个固定温度都有正下密度的合适尺度，且常数对 $[a,b]$ 一致。事实上 $X_{8^n}\ge c8^n$，$X_{8^j}/X_{8^{j-1}}\le C\,8^2$。若前 $n$ 个尺度中合适的有 $N_n$ 个，则 $c8^n\le X_1\,2^{n-N_n}(C\,8^2)^{N_n}$。故 $N_n\ge c'n$ 对充分大 $n$ 成立。

将 (10) 除以 $\log R$，在 $R=8^j$ 上作 Cesàro 平均。由 Fatou，几乎每一温度上的这些非负平均有有限下极限。结合合适尺度的正下密度，在无穷多个合适尺度必有 $X_R^2/(R^{7/2}\sqrt{Y_R}\log R)$ 有同一有限上界。整理得 (2)，最后用可数个紧区间穷竭。代入幂指数即得 (3)。

## 适用边界

若只用标准的 $Y_R\le 2\sum_{Q_R}G_{0x}^2$，在无异常维数的尺度 $X_R\asymp R^2$ 上至多能强迫 (10) 左侧被积项达到常数量级。判据所需的额外信息是电荷二相对于两条独立电荷一外腿的定量抑制，且其强度须超过自旋异常指数带来的损失。下一步可比较同一源图上 $r_z$ 的一阶矩与二阶矩，见 [通行点及其矩](flow.md)。用 $r_z\le1$ 只会回到配对上界。
