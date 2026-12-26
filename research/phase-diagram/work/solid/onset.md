# 只在一个子层调温使负混合导数超过任意常数倍对数

研究推导，待复核。三维最近邻零场 XY，假设 $\beta_\chi<\beta_c$。续[分层穿越](stack.md)，将层宽改为几何级数。在同一实心盒中，只有三种键强。整图的 $x,y$ 点积有固定幂次的下界。与该文相比，不再要求这个下界和全强图同阶。收益是匹配上的大负混合导数除以一阶和后，增长**严格快于** $\log R$，也快于这对点积倒数的对数。下面的构造适用于开温带内**每个** $\beta$。

## 结论

固定 $\beta_\chi<\beta<\beta_c$，取 $1<p<3/2$ 使[全格真二点严格幂](../xy/endpoint.md#结论)成立。任给 $0<\alpha<2p-2$，可选常数 $C<\infty,\ \sigma\in(1/20,\beta_\chi]$ 和一列二进 $R\to\infty$。取自由盒 $Q_{4R}$，$x=0,y=R e_1$。存在两个嵌套深度集 $I'\subset I\subset[R/4,3R/4]$，$I$ 的直径至多 $R^{1/4}$，且
$$
                \sup_a |I\cap[a,a+r]|\le C(1+r)^\alpha .
$$
第一方向穿越 $I\setminus I'$ 中各深度的键强同为 $s_+$，穿越 $I'$ 的键强同为 $s$，其它键强全为 $\beta$。可以取
$$
         1/20<s<s_+<\beta,\qquad s_+>\sigma,\qquad
                                  s,s_+\longrightarrow\sigma .
$$
以下 $D$ 是穿越 $I'$ 的全部键，$F=G_J(x,y)$，$F_+$ 用 $D$ 也取 $s_+$ 的图，$h_e=\partial_{J_e}F$，$D_A=\sum_{e\in A}\partial_{J_e}$。有某个固定 $\lambda>0$ 使得
$$
 \boxed{\begin{aligned}
     &F\ge (1-C R^{-\lambda})F_+\ge R^{-C},\qquad
               0<D_D\log F\le C R^{-\lambda},\\
     &\frac{-D_D^2 F}{D_D F\,\log R}\ \longrightarrow\ \infty .
 \end{aligned}}                                                     \tag{1}
$$
还可取两组不交且非空的 $E_1,E_2\subset D$，$E=E_1\cup E_2$ 内的最小键距趋于无穷，且
$$
 \boxed{\begin{aligned}
     &D_E F>0,\qquad
       \frac{-D_{E_1}D_{E_2} F}{D_E F\,\log R}\ \longrightarrow\ \infty,\\
     & \sup_{e\in E}\sum_{f\in E\setminus\{e\}}
          (1+\operatorname{dist}(e,f))^{-2-\zeta}\longrightarrow0
                                         \qquad(\zeta>\alpha).
 \end{aligned}}                                                      \tag{2}
$$
最后可取全格 $G_{\beta_c}^2$ 的四对端点和作核。相应的[单键角流平方改权](stack.md#单键角流平方改权)中，存在 $e$ 和一组 $B$，满足同样的间距和行和限制，且
$$
   h_e\ge R^{-C},\quad 0<h_f\le h_e,\quad
   a_f=2\mathbb E_0 n_f-\mathbb E_{\nu_e}k_f>0\quad(f\in B),\qquad
             \frac{\sum_{f\in B}a_f}{\log R}\longrightarrow\infty .   \tag{3}
$$
因每项 $a_f\le 2\beta$，特别要求 $|B|/\log R\to\infty$。这些限制针对已有实心图构造中的一个子层。只须有 $O(\log(1/h_e))$ 的总亏量上界即可与 (3) 矛盾。

## 每次把子层数加倍

取整数 $A$ 为二的幂，$A\ge 8,\ \delta=\log_A 2<\alpha$。取固定的充分大的二次幂 $W_0$，置 $W_k=W_0 A^k$。在深度有 $W_k$ 层格点、横向无限的自由图中，用[分层构造](stack.md#递归安排弱层)，每次左右对称地放入两个 $W_{k-1}$ 子层。最外侧各留一层格点，两个子层之间有长强区。第零级子层内的全部竖边用 $t\in[s_0,\beta]$，$s_0=1/20$，每一级的其余边用 $\beta$。例外深度恰有 $(W_0-1)2^k$ 个。任意长度 $r$ 的区间碰到的例外深度至多 $C(1+r)^\delta$，理由与该文相同，按 $W_j\le4r$ 的最大 $j$ 停止。

令 $Q_k(t)$ 为从最左面的原点到最右面同一横向位置的点积，$T_k(t)$ 为求遍右面终点后的行和。有常数 $C_1,C_2$ 不依赖 $k,t,W_0$，满足
$$
 \begin{aligned}
    Q_k(t)&\le T_k(t)\le C_1 W_k^6 Q_k(t),\\
    \big|\log T_k(t)-2\log T_{k-1}(t)\big|
                            &\le C_2\log W_k \qquad(k\ge1).
 \end{aligned}                                                       \tag{4}
$$

先对首末两面点积作中间深度的镜像 Cauchy，任一终点的上界即 $Q_k$。这是普通过点或半整数面的反射正性，层位置镜像对称，跨镜面的核 $e^{J\cos t}$ 有非负 Fourier 系数。横移两端前后可先在横向自由大盒使用再穷竭，故镜像自配对都给同一值。横向距离大于 $C W_k^3$ 后用[厚层质量下界](../xy/slab.md#结论)的 $\exp(-c_\beta |z|/W_k^2)$ 直接求和。因保留轴上一条路即有 $Q_k\ge e^{-C_\beta W_k}$，取前一个 $C$ 充分大，尾和至多 $Q_k$。其余点按个数计，得首行。

第二行中的上界正是[分段计费 (4)、(5)](stack.md#一段普通开迹限制在子图的代价)，其证明不依赖子层内部的强度取 $s_0$。为取下界，先看深度 $l$ 的一段全强间隔，同轴首末两点可由该段内的键给出
$$
                    G_{\rm 强段}\ge c_\beta(1+l)^{-4}.              \tag{5}
$$
确实当距离为 $2m$，取半径 $m$ 的自由立方体，由[首次越界下界](../../../ising-to-o-n/work/infrared/scale.md#首次越界与临界下界)和立方体对称性，中心到左面上某点的点积至少 $c(1+m)^{-2}$，到右面的镜像点也是。把立方体横移使两个面点正好是所需端点，在中心用[点积三角乘积](../../../ising-to-o-n/work/infrared/charged.md#条件下界)。距离为奇数再走一步。这个证明只需横向留出 $2l+2$ 的余地。

沿原轴逐段用三角乘积，强间隔用 (5)，两头的固定步代价有正下界，因此 $Q_k\ge c W_k^{-4}Q_{k-1}^2$。结合首行得 (4) 第二行的下界。

## 每个零点右侧都有幂次下界

由 (4) 有一致极限
$$
      \tau(t)=\lim_{k\to\infty} -2^{-k}\log T_k(t),\qquad
           |\log T_k(t)+2^k\tau(t)|\le C\log W_k .                 \tag{6}
$$
事实上尾部只需加总 $C\sum_{j>k}2^{k-j}\log W_j$。$\tau$ 连续、不增且非负。单调性用 Ginibre，非负性用 $T_k\le C W_k^4$。说明连续性。固定 $k$ 后，横向指数尾一致可和，剩下只需取有限多个点积。把横向大盒以外删去，点积损失由触及侧面的普通链质量控制。在第一次出侧面的边处作[一步标记](stack.md#一段普通开迹限制在子图的代价)，从起点到该处的点积按横向指数界计，另一腿用一即可。没走出侧面的路径在删去后质量不减，由同一分段证明中配分比的单调性。故横向极限关于 $t$ 一致，(6) 即给连续性。

又有 $\tau(s_0)>0$，只须用 $T_0(s_0)\le C e^{-c W_0}$，(4) 在归一化以后的总误差为 $O_\beta(\log W_0+\log A)$，取 $W_0$ 足够大即可。对于 $t\ge\beta_\chi$，将全部强度降至 $t$，按 (5) 有 $Q_k(t)\ge c W_k^{-4}$，故 $\tau(t)=0$。记
$$
             \sigma=\min\{t\in[s_0,\beta]:\tau(t)=0\}.
$$
此处 $\sigma$ 只是这一列分层图的参数。由 (6) 以及 (4) 首行，$\sigma\le t\le\beta$ 时 $Q_k(t)\ge W_k^{-C}$，$t<\sigma$ 固定时 $T_k(t)\le W_k^C e^{-2^k\tau(t)}$。

## 只调一个较小的子层

取 $k$ 为偶数，$R=W_k^4$，把上述第 $k$ 级结构沿轴放在 $R/2$ 附近，其全部例外深度记作 $I$。横向穿面键延伸到盒侧。在全部例外深度用 $t$ 时，令实际盒中 $x,y$ 点积为 $F_k(t)$。若 $t\ge\sigma$，则
$$
                             F_k(t)\ge R^{-C_3}.                    \tag{7}
$$
事实上只保留中间层和左右两段强区，在原轴上串接三段点积。两外段用 (5)。中间层用 $Q_k(t)$，横向截断到实际盒相对无限层的损失至多 $C R W_k\exp(-c R/W_k^2)$，由上节的出侧面标记即可。因此该段也有固定幂次下界。

另一方面，任取一份第 $k/2$ 级子层，只把其中的例外键调到 $t_-<\sigma$，其余键不超过 $\beta$。在这份子层左右两侧标记进入和走出步，用[受限段上界 (4)](stack.md#一段普通开迹限制在子图的代价)，得
$$
             F\le C R^2 T_{k/2}(t_-)
                   \le C R^2 W_{k/2}^C e^{-2^{k/2}\tau(t_-)}.       \tag{8}
$$
一旦 $t_-$ 固定，右侧低于任意 $R$ 负幂。

于是可取确定的 $\epsilon_k\downarrow0$，使 $\epsilon_k\ge 1/k$，$\sigma\pm\epsilon_k\in(s_0,\beta)$，并且在 $t_-=\sigma-\epsilon_k$ 时 (8) 仍至多为 $R^{-2C_3-4}$。例如先用每个固定足够大的 $j$ 要求 $\epsilon_k=1/j$，从 (8) 找出所有后续偶数均满足的起点，令这些起点严格递增且至少 $j$。在 (7) 的区间 $[\sigma,\sigma+\epsilon_k]$ 内积分 $\partial_t\log F_k$，至多 $C_3\log R$。故存在 $s_+>\sigma$ 使
$$
       \partial_t\log F_k(s_+)\le 2 C_3(\log R)/\epsilon_k.
$$
全部例外深度分成 $2^{k/2}$ 份第 $k/2$ 级子层。因此有一份的全部例外键 $D$ 在起始图上满足
$$
       D_D F_+/F_+\le C k^2 2^{-k/2}\le R^{-3\lambda}
$$
其中可取 $\lambda=\delta/40$，$F_+=F_k(s_+)$。所用深度即 $I'$。这一步利用在高一级图中有许多**互不重叠**的子层，不用它们的响应相等。

最后只降低 $D$ 上的强度，记其共同值为 $s$。降到 $t_-$ 时由 (8) 点积已经小于 $F_+/2$。所以 $D_D F/F_+$ 必先经过 $R^{-2\lambda}$ 再到 $R^{-\lambda}$。在首次到达后一门槛以前点积一直至少 $(1-C R^{-\lambda})F_+$。在此前最后一次达到前一门槛与首次达到后一门槛之间，对 $\log(D_D F)$ 用中值定理，参数长至多 $2\epsilon_k$，可取
$$
       -D_D^2 F\ \ge\ \frac{\lambda\log R}{2\epsilon_k}\,D_D F,
                \qquad D_D F\ge R^{-2\lambda}F_+ .                 \tag{9}
$$
这就给出 (1)。没有假设 $\tau$ 在 $\sigma$ 的左侧有任何幂次下界。

## 匹配及亏量

在 (9) 取 $m=\lceil\epsilon_k^{-1/6}\rceil$。用[精确两点抽样率](../fidelity/matching.md#用精确的两点抽样率处理二阶项的符号)在 $D$ 上取间距 $m$ 的独立集，单键入选率取 $c m^{-3}$，再分成两组。相邻对及对角在 (9) 中至多损失 $C m^3 D_D F$，因为负二阶项不超过 $2\min(h_e,h_f)$。于是能保留
$$
               -D_{E_1}D_{E_2}F
                     \ge c\,\epsilon_k^{-1/2}\log R\,D_E F>0.
$$
在半径 $r\ge m$ 内按层分别计数，最多有 $C(r/m)^2 (1+r)^\delta$ 条入选键。故 (2) 末行的和至多 $C_\zeta m^{-2+\delta-\zeta}$，趋于零。

若只保留正的负二阶项，交给 $h$ 较大的一端，再略去接收者 $h_e<R^{-C}$ 的项，损失至多 $C'R^{6-C}$，取 $C>C_3+12$ 即可由 (7)、(9) 吸收。其余同[单键改权推导](../fidelity/matching.md#只按一条键的角流平方改权)，得到 (3)。这里 $I'$ 的点数随 $R$ 按正幂增长，但它在任一位置的局部计数只付任意预先选定的小正幂。仍需控制改权后的总亏量。
