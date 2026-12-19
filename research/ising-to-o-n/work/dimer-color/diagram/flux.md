# 单向标记给出的体积净流指数矩

取三维零场最近邻铁磁 XY 自由态，$0<\beta\le\beta_m$。记 $I_i(x)$ 为从 $x$ 到 $x+e_i$ 的 Fourier 整数净流，$G$ 为零场自旋点积矩阵，$g(r)=G(0,re_1)$，$X_R=\sum_{|x|_\infty\le R}G(0,x)$。给定 $0\le\eta<1$，取
$$
 Y=1+\max_{1\le r\le R}\left(\frac rR\right)^\eta\frac{X_r}r .
$$
最大值取整数半径。以下推导尚待复核。

**结论。** 固定光滑紧支向量场 $u$，有
$$
 \boxed{\quad
 \log\mathbb E\exp\left(\frac tR\sum_{x,i}u_i((x+e_i/2)/R)I_i(x)\right)
 \le C t^2 Y,\qquad |t|\sqrt Y\le c .
 \quad}                                                               \tag{1}
$$
常数只需控制 $\beta,\eta$、支撑和二阶以内的导数。在 $\beta=\beta_\chi$，取 $X_r/r^{1-\eta}$ 的纪录半径，可在 (1) 用 $X_R/R$ 代 $Y$，因为有[临界下界](../../infrared/sharpness/extension.md) $X_R\ge c R$。若只在二进半径取纪录，任意中间点可上取整至二次幂。一般地，$B_R=\sum_{|x|_\infty\le R}G(0,x)^2$ 满足 $Y\le C\sqrt{R B_R}$，由 Cauchy–Schwarz 即得。因此 (1) 对体积读数给出 $\|\cdot\|_p\le C p\sqrt Y$，加强了[伸展指数矩](../../infrared/tail.md)中带 $p^3$ 的体积界。下文不需先验的平方泡图增长或幂律假设。

方法是只对和施加偏移的层有间距的缝作反射。在每一条触面迹上，方向平均给出的双曲正切至多为一。故估计相对熵时只需每条迹一个标记，所有标记同向。把测试移到有间距的缝产生的误差，可沿另一根坐标轴递推。

## 触面迹上的一个标记

先取关于顶点面 $t=k$ 对称的有限自由盒，时间轴任取。关于此面反射记为 $\vartheta$。按[折叠定向](../../infrared/wall.md#顶点面折叠与两处标记)将正侧和镜像负侧的箭头合并，逐边给副本编号。记 $\omega$ 为两侧的折叠方向，$\alpha$ 为反转负侧箭头后的方向。给定编号重数，二者分别均匀且独立。$\omega$ 在全折叠图平衡，$\alpha$ 在正侧内点平衡、镜面上任意。在正侧内点均匀配对 $\alpha$ 的进出半边。给定无向配对、重数、$\omega$，所有内圈和触面迹的 $\alpha$ 方向各自独立公平。这里的触面迹两端在镜面，内部不遇镜面。

给每条正侧内边 $e=xy$ 赋权 $r_e\ge0$，记触面迹 $\gamma$ 上各边副本按访问计重的和为 $L_\gamma=\sum_{c\in\gamma}r_{e(c)}$。有
$$
 \mathbb E\prod_\gamma(1+b L_\gamma)
 =\left\langle\exp\left(
 b\beta\sum_{e=xy}r_e[z_x\bar z_{\vartheta y}+z_y\bar z_{\vartheta x}]
                     \right)\right\rangle,\qquad b\ge0 .               \tag{2}
$$
这里 $z_x=e^{\mathrm i\theta_x}$，右端为原自旋积分。与[点标记](../../sector/residue/fold-moment.md#任意阶镜面读数)的同号条件相同，可直接从边副本计数。右端展开新增边，按图中对应的无向边与旧副本共同编号。新增边的 $\omega$ 两端反号，$\alpha$ 两端同为指定正号。沿配对追踪时，两个标记之间不可能相接，因而每个标记都在一条单独的触面迹上。反向看，给定原无向配对及每条被选触面迹上的一个标记，其 $\alpha$ 方向从原来的两种变成唯一一种，沿两半迹分别通至镜面。未标记的迹、圈和全部 $\omega$ 不动。配对分母仍是各内点半度阶乘，边编号仍用共同的重数阶乘，标记边的系数由 $\beta/2$ 变成 $b\beta r_e$，恰与方向数减半合并为 $b r_e$。这也解释了式 (2) 为何只加一个方向的项。

令 $H_{xy}=G_{\rm box}(x,\vartheta y)$，$A_{xy}=A_{yx}=\beta r_{xy}$，只取有权内边的正侧端点，非边取零。$H$ 由反射正性半正定。令
$$
 T=\sum_x H_{xx}\sum_y A_{xy}.
$$
由[复 Wick 比较](../../loop/overlap.md)，式 (2) 每一项至多为将正负自旋跨镜面作所有配对的和，故
$$
 \log\mathbb E\prod_\gamma(1+b L_\gamma)
 \le -\log\det(I-b H^{1/2} A H^{1/2})\le 2bT,
 \qquad 0\le b T\le1/2 .                                              \tag{3}
$$
第一步可直接用协方差 $H$ 的圆复高斯积分。若 $D$ 为 $A$ 行和的对角阵，则 $-D\preceq A\preceq D$，因而 $H^{1/2} A H^{1/2}$ 的特征值绝对值之和至多为 $T$。用对应的正负谱投影分别取迹即可。这同时保证积分收敛。单向条件使配对矩阵完全为镜像核。

## 有间距的导数

用 $I_j(z)$ 表示从 $(j,z)$ 到 $(j+1,z)$ 的时间净流。取单方向测试
$$
 U=\sum_{j,z}a_j(z)I_j(z),\qquad |a_j(z)|\le A/R,
$$
支在半径 $C_0R$ 的方盒。此处 $A>0$ 为标量。给定 $1\le h\le R$ 和整数 $k$，假设有系数的层全在 $j\ge k+h$ 或 $j\le k-h-1$ 两段中。取
$$
 S_k=\sum_z w_k(z)(I_k(z)+I_{k-1}(z)),\qquad
 \|w_k\|_\infty\le1
$$
且 $w_k$ 有限支撑。记 $P_U(\lambda)=\log\mathbb E e^{\lambda U}$，以该测试倾斜的期望记为 $\mathbb E_\lambda$，相对熵 $D_\lambda=\lambda P'_U(\lambda)-P_U(\lambda)$。我们只需 $k$ 到时间支撑的距离至多 $C_0R$。

折叠到 $k$ 后，$S_k$ 正是 $\alpha$ 从镜面往正侧的净量的加权和，每条触面迹的方向系数 $d_\gamma$ 为两端窗值之差，绝对值至多二。$U$ 是 $\omega,\alpha$ 的线性式，令 $r_e$ 等于它在 $\alpha$ 边副本上的系数绝对值，即
$$
 r_{(k+l,z),(k+l+1,z)}
   =\tfrac12|a_{k+l}(z)+a_{k-l-1}(z)|\quad(l\ge h),
$$
其余为零。触面迹的方向系数 $v_\gamma$ 满足 $|v_\gamma|\le L_\gamma$。倾斜后给定无向记录及 $\omega$，各方向仍独立，均值为各自的双曲正切。因此
$$
 |\mathbb E_\lambda S_k|
 \le 2\mathbb E_\lambda\sum_\gamma\min(|\lambda| L_\gamma,1).
$$
对 $0<s\le1$，由 $e^{s\min(x,1)}\le1+(e^s-1)x$ 对 $x\ge0$ 成立，熵不等式与 (3) 给出
$$
 |\mathbb E_\lambda S_k|
 \le 2D_\lambda/s+8 |\lambda|T,
 \qquad 2s |\lambda| T\le1/2.                                        \tag{4}
$$
熵仍为 $D_\lambda$，因为附加的方向配对等变量在给定原箭头时条件律不变。

这里有与外盒一致的
$$
 T\le C A R\sum_{h\le l\le C R}g(2l)
   \le C A Y (R/h)^{1+\eta}.                                         \tag{5}
$$
第一步由自由边界增边单调与每层至多 $C R^2$ 条边。第二步用坐标压缩给 $g(l)\le C X_l/l^3$，在 $l\le R$ 时以 $Y R^\eta/l^{2+\eta}$ 控制，超过 $R$ 的部分用 $g(R)$ 即可。

固定测试后取对称自由盒穷竭。(4)–(5) 只留下有限组净流的指数矩、导数及全格上界，所以对每个 $k$ 可分别取极限，得到同一个全格倾斜的估计。具体的有限边收敛与一致可积性见[带源记号](../../infrared/source.md#结论及带源记号)。以下始终用此全格形式。

## 分层和平移

让 $U$ 的支撑层只位于某一组条带
$$
 [8nh,8nh+h-1],\qquad n\in\mathbb Z ,
$$
或此组的共同整数平移。定义
$$
 V=\tfrac12\sum_{j,z}a_j(z)(I_{j+3h}(z)+I_{j+3h-1}(z)).
$$
对支撑内每个 $j$，$k=j+3h$ 满足上节间距。用 $w_k=R a_j/A$，在 (4) 取 $s=C_1 |\lambda| A$，$C_1$ 只需依 $C_0$ 取足够大。将 (4) 乘 $|\lambda|A/(2R)$ 并对至多 $C R$ 个层求和，有
$$
 \lambda\mathbb E_\lambda V
 \le D_\lambda/4+C\lambda^2 A^2 Y(R/h)^{1+\eta}
 \qquad \big(\lambda^2 A^2 Y(R/h)^{1+\eta}\le c_1\big).              \tag{6}
$$
在 $\lambda=0$ 直接成立。$c_1$ 取得足够小保证 $s\le1$ 及 (4) 的条件。另一次熵不等式给
$$
 \lambda\mathbb E_\lambda(U-V)
 \le D_\lambda/4+P_{U-V}(4\lambda)/4 .
$$
由流反号对称 $P_U(\lambda)\ge0$，故 $D_\lambda\le\lambda P'_U(\lambda)$。合并两式得到
$$
 P_U(\lambda)\le\lambda P'_U(\lambda)
 \le C\lambda^2 A^2 Y(R/h)^{1+\eta}+\tfrac12 P_{U-V}(4\lambda).       \tag{7}
$$

## 切向递推

对单方向一般测试 $X=\sum a_j(z)I_j(z)$，取 $L\ge1$，假设对两根切向轴 $i\ne i'$ 有
$$
 \|a\|_\infty\le A/R,\qquad
 \|\Delta_i a\|_\infty\le AL/R^2,\qquad
 \|\Delta_i\Delta_{i'} a\|_\infty\le AL^2/R^3,                         \tag{8}
$$
其中 $\Delta$ 为单位前差分。不需沿流向的差分界。证明
$$
 P_X(\lambda)\le C_*\lambda^2 A^2 L^{1+\eta}Y,
 \qquad \lambda^2 A^2 L^{1+\eta}Y\le c_* .                             \tag{9}
$$

先定小常数 $\delta>0$，令 $h=\lfloor\delta R/L\rfloor$。若 $h=0$，直接对带纯虚相位的角积分取模，
$$
 P_X(\lambda)\le\beta\sum_{j,z}\big(\cosh(\lambda a_j(z))-1\big)
 \le C\lambda^2 A^2 R\le(C/\delta)\lambda^2 A^2 L^{1+\eta}Y .
$$
若 $h\ge1$，按上节的八种余类将 $X$ 写成八个 $U$ 的和，各组仍满足 (8)。每个 $U$ 作上节的平移。由逐点守恒，
$$
 I_k(z)-I_{k-1}(z)
 =\sum_{i\ {\rm 切向}}(I_k^{(i)}(z-e_i)-I_k^{(i)}(z)),
$$
其中 $I_k^{(i)}(z)$ 是时间层 $k$ 上的切向流。故 $U-V=X_1+X_2$，$X_i$ 沿原切向轴 $i$，其系数是
$$
 b_k^{(i)}(z)=-\frac12
 \sum_{m\in\{3h,3h-1\}}\sum_{l=1}^m\Delta_i a_{k-l}(z).
$$
这里 $a$ 已限于当前条带。于是
$$
 \|b^{(i)}\|_\infty\le3h AL/R^2,\quad
 \|\Delta_{i'}b^{(i)}\|_\infty\le3h AL^2/R^3,\quad
 \|\Delta_k b^{(i)}\|_\infty\le2AL/R^2,\quad
 \|\Delta_{i'}\Delta_k b^{(i)}\|_\infty\le2AL^2/R^3.
$$
后两式来自时间差分望远镜求和。故每个 $X_i$ 在自己的流向下满足 (8)，可用
$$
 A'=4\delta A,\qquad L'=2L/\delta,
 \qquad (A')^2(L')^{1+\eta}\le C_2\delta^{1-\eta} A^2 L^{1+\eta}.     \tag{10}
$$
各次递推的支撑半径至多增大 $3h+1\le4h$。由于 $L$ 按至少二倍增长，各次增量之和至多 $8\delta R$。以下常数统一取原支撑半径再加 $R$ 时的值，限制 $\delta\le1/8$。

由 Hölder，有 $P_X(\lambda)\le\max_U P_U(8\lambda)$，同理 $P_{U-V}(32\lambda)\le\max_i P_{X_i}(64\lambda)$。先选 $\delta$ 使 $64^2 C_2\delta^{1-\eta}\le1/2$，再选 $c_*$ 使 $8^2(2/\delta)^{1+\eta} c_*\le c_1$ 且 $c_*\le1$。因为 $R/h\le2L/\delta$，每次 (7) 均适用，且子项仍满足 (9) 的小参数条件。按剩余步数归纳，(7) 右侧第一项至多为 $C_3(\delta)\lambda^2 A^2 L^{1+\eta}Y$，第二项至多为 $C_*\lambda^2 A^2 L^{1+\eta}Y/4$。取足够大 $C_*$ 即得 (9)。三个方向再用一次 Hölder，便得到 (1)。

此处递推的收缩使用 $\eta<1$。若只知道 $X_s\le X_R$，直接用 $X_R/R$ 代 $Y$ 时 (10) 的增益会消失。式 (1) 也没有控制未除 $\sqrt Y$ 的净流在所有固定参数上的指数矩，未能由此排除高斯子列。
