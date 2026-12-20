# 远标之后的三次访问与两尺度荷比

三维最近邻零场铁磁 XY 模型，取 $\beta_\chi$ 的全空间自由态。所有路径操作先在有限自由盒内完成，固定位置和尺度后穷竭。记
$$
 z_x=e^{\mathrm i\theta_x},\qquad C(P)=\langle z^P\rangle,\qquad
 G_{uv}=C(u-v),\quad K_{uv}=C(2u-2v),\quad H_{uv}(x)=C(2x-u-v),
$$
点名在荷表中表示单位正荷，距离取最大范数。设 $g(l)=G_{0,le_1}$，$k(l)=K_{0,le_1}$，记
$$
 X_l=\sum_{u\in[-l,l]^3\cap\mathbb Z^3}G_{0u},\qquad
 a_l=X_l/l^3,\qquad b_l=\sqrt{k(l)},\qquad
 V_i=\max_{0\le h\le i}2^{-\eta(i-h)}2^{3h/2} b_{2^h}.
$$

## 结论

固定 $0<\eta<1/2$、$1<\rho\le2$、$C_0\ge1$。若两个二进半径 $r=2^i\le R=2^j$ 满足
$$
 \frac{X_l}{X_n}\le C_0(l/n)^\rho
 \quad(1\le l\le n,\ n=r,R),\qquad
 V_j\le C_0 R^{3/2} b_R,                                             \tag{1}
$$
则
$$
 \boxed{\qquad \frac{b_R}{a_R}\le C\,\frac{r^{-3/2}V_i}{a_r}.\qquad} \tag{2}
$$
常数只依赖所列参数及模型。无须在 $r,R$ 之间假设 (1)，没有 $R/r$ 的幂次或对数损失。若小半径也满足相同的荷二条件，则 $k(R)/g(R)^2\le C k(r)/g(r)^2$。末节给出不要求任一荷二纪录的版本。

这里从外尺度给出内尺度的下界，和[连续碰撞](collisionlimit.md)在高斯假设下得到的内尺度上界方向互补。证明只用格点不等式。关键是对单链指定一次远访问，**只计指定位置以后**的近访问。这样多取三个标记时，远端符号和第一个近端符号相反，可以用两次交换保留两种尺度。

## 尺度准备

简写 $A=a_R,\ B=b_R,\ a=a_r,\ b=r^{-3/2}V_i$。若 $b/a\ge B/A$ 已得 (2)，故以下设
$$
                         q=\frac{A b}{a B}\le1 .
$$
记 $\lambda=\max(3-\rho,3/2+\eta)<2$。由[临界位置与滑动红外](../infrared/scale.md)及 (1)，在 $n=r,R$ 上，固定 $0<c<D$ 有
$$
 G_{uv}\asymp_{c,D} a_n\quad(cn\le |u-v|\le Dn),\qquad
 K_{uv}\asymp_{c,D} B^2\quad(cR\le |u-v|\le DR).
$$
具体地，$g(l)\le C a_l$，在 $n$ 的固定小倍率上由 (1) 删掉内盒后得到轴值下界，再由轴向对数凸向外推，$K$ 用 $k(R/2)\le C k(R)$ 同样处理，见[单尺度估计 (3)](localcost.md)。临界性还用于 $X_l\ge c(l/n)^2 X_n$（$1\le l\le n$）及下述近腿估计。

在 $1\le l\le r$ 上置 $a[l]=a(r/l)^\lambda$，$b[l]=b(r/l)^\lambda$。则距离至少 $l$ 的两点满足 $G\le C a[l]$。由[近腿估计 (1)](nearleg.md)，当两腿距中心均在 $[l,4r]$，有 $H_{st}(y)\le C a[l] b[l]$。若其中一腿距中心在 $[r,4r]$ 或 $[2R,8R]$，另一腿距中心在 $[l,4r]$，则上界分别可用 $C a b[l]$ 或 $C A b[l]$。两腿距中心均在 $[2R,8R]$ 时上界为 $C AB$。这些估计用
$V_h\le 2^{\eta(i-h)}V_i$（$h\le i$），有限次向外则用 $V_{h+1}\le\sqrt8 V_h$。

固定
$$
 x=4Re_1,\qquad u=2re_1,\qquad v=0,\qquad
 D_r=\{y:\epsilon r\le |y|\le2\epsilon r\}.
$$
取 $0<\epsilon<1/16$ 充分小，使对充分大 $r$ 一致有
$$
 F_y:=C(x-y+v-u)\ge 2G_{xy}G_{uv}+c A a\qquad(y\in D_r).              \tag{3}
$$
事实上 Ginibre 余弦不等式与复 Wick 上界给
$$
 F_y\ge 2G_{xu}G_{vy}-C(x-u-v+y)
     \ge G_{xu}G_{vy}-G_{xv}G_{yu}.
$$
$G_{xu}\ge c A$，其余需扣除的乘积均至多 $C A a$，常数在取 $\epsilon$ 前已定。先取小 $h$ 使 $X_{\lfloor hr\rfloor}\ge c h^2 X_r$ 所给的 $c/h$ 足够大，再取 $6\epsilon<h$ 使 $X_{\lceil 6\epsilon r\rceil}\le c h^2 X_r/2$，于是 $G_{vy}\ge g(\lceil 6\epsilon r\rceil)\gtrsim a/h$。小的有限多个 $r$ 可由 $B\le g(R)\le C A$ 及 $V_i>0$ 直接处理。

## 从远标到三个近标

在有限盒内，按[有序访问 (3)](orderhit.md)取从 $u$ 到 $v$ 的第一色开链测度 $\mu$，总质量为有限盒的 $G_{uv}/2$。每点总接合数为 $d_w$，令 $c_w=(2+2d_w)^{-1}$。在开链的每次 $x$ 接合处各指定一次，权乘 $c_x$，对指定位置求和，得带标记的测度 $\nu$。在指定位置**之后**，令 $P_y$ 是链上 $y$ 接合的次数乘 $c_y$。于是 $0\le P_y\le1/2$，且
$$
 \lim_{\rm vol}\int d\nu=H_{uv}(x)/8\le C AB.
$$
令 $J_y=C(2x-2y+v-u)$。有限盒内用相应有限盒的读数，有
$$
 J_y\le K_{xy}G_{uv}+32\int P_y\,d\nu .                              \tag{4}
$$
确实，若 $u,v$ 不互配，外端配对只能为 $u$ 到 $x$、$x$ 到 $y$、$y$ 到 $v$。把双荷接回，每点两种指派，三段各付二，正是右边第二项。若 $u,v$ 互配，抽出这条开链后，剩余双荷读数至多为 $K_{xy}$。具体地，按[指定步列 (3)](twotrail.md)先固定抽出的步列，若它在点 $w$ 用 $h_w$ 次接合，余下 $m_w$ 次，则除了仅依赖步列的因子外，各点权含 $m_w!/(m_w+h_w)!$。按该文积分式引入 $t_w$ 后，余图耦合为 $J_{ab}\sqrt{t_at_b}$，余下标记给 $t_xt_y K_{xy}(J(t))\le K_{xy}(J)$，不加标记时步列总质量为 $G_{uv}$。这里 $J_{ab}$ 表示原边强度。

对 $y,z,w\in D_r$ 两两相距至少 $1\le l\le\epsilon r$，证明
$$
 \limsup_{\rm vol}\int P_yP_zP_w\,d\nu
 \le C b[l]^2 \big(B^2 a[l]+ AB b[l]\big)
 \le C AB\,q^2\,(a B/A)^3 (r/l)^{3\lambda}.                          \tag{5}
$$
先按实际次序枚举三点，假设次序为 $y,z,w$。在四个接合处切开，按 $x,y,z,w$ 依次放置双正、双负、双正、双负标签，两普通端为 $-u,+v$。每一段两端均异号，接回可恢复开链和指定接合。因此只需估计
$$
 C(2x+2z-2y-2w-u+v).
$$
这一步是[三标记切开](threemark.md)的有序版本。若把所有近访问都保留，远标会出现在两近标中间，下面的交换就不能原样使用。


### 近处辅助偶极

设 $l$ 充分大。在 $y,z,w$ 各取一个朝 $e_1$ 方向距离 $h=\lfloor l/M\rfloor$ 的辅助点，$M$ 为大固定整数，$y$ 的辅助点记为 $p$。记 $d=g(h)$。由[临界单点预测 (6)](../continuity/prediction.md)有 $g(l/2)\le C d/M$，并有 $d\le C_M a[l]$、$A\le C d$，末式用 $G_{xy}\asymp A$。这里允许各轴值的实数距离向下取整。

以下需要的[单远端交换](onefar.md)局部版本如下。若总荷为零，只有一枚远普通腿 $x$，近处有 $m$ 枚双荷、$n$ 枚普通腿，则
$$
 C(P)\le C A\,d^{(n-1)/2} b[l]^m .                                  \tag{6}
$$
这里只用于 $m,n\le 3$，双荷在 $y,z,w$ 的不同位置，普通腿在 $u,v$ 或剩余位置，也允许在某双荷旁带有一根反号辅助腿。

说明该版本无需全尺度的荷二倍增。按所引交换证明，将近处普通腿一律赋权 $\sqrt d$，远腿赋权 $A/\sqrt d$，双荷赋权 $b[l]$。近处不同中心的普通异号配对距离至少 $l/2$，同中心只能是辅助腿与固定腿相配，故普通配对均受权的积控制。只有一枚双荷时，从它抽两名伙伴，若一名是远端则用 $H\le C A b[l]$，若皆在近处则[逐腿反射 (1)](pointmirror.md)给 $H\le C d b[l]$。这些界将最短距离取为 $h$，因 $M$ 固定，$b[h]\le C_M b[l]$ 且 $k(\lfloor h/8\rfloor)\le C_M b[l]^2$。两枚异号双荷各有反号辅助腿时，辅助三腿间的关联
$$
 C(2s-s'-2t+t')\le C d b[l]^2
$$
由[逐腿反射 (2)](pointmirror.md)给出，其中 $s,t$ 是两个中心，撇号是各自辅助点。各辅助偶极取正向或反向、每个中心取至多一枚，合并后关联至少为各 $d$ 的积的一半，由 $g(l/2)\le C d/M$ 及[辅助偶极 (5)](hardycharge.md)的证明得到。

具体递推时指定正双荷 $2s$（必要时共轭），用背景 $s-s'+\sum_t(t'-t)$，求和取全部负双荷中心。从差荷 $s$ 交换一腿，第一份双荷数严格减少，第二份有一枚或两枚双荷，后一情形各有反号辅助腿。对这一特殊情形先用两中心背景 $s-s'+t'-t$ 交换，若终端为 $t$，直接用上面的辅助三腿关联，余下全为普通腿。否则两份各一枚双荷。每个背景偶极只增两枚近处普通腿的费用 $d$，恰由背景分母消去。重复的辅助腿同号，不造成同点异号配对，远腿在输出中仅出现一次。递推步数及展开项数有绝对上界。这给 (6)。对 $l$ 有界时 $b[l]\gtrsim1$，直接配对保留一次 $A$ 即可。

### 同时保留两个近负双荷

对 $Q=x-w+p-y$，Ginibre 与 Wick 给
$$
 C(Q)\ge G_{xw}G_{py}-G_{xp}G_{wy}\ge c A d
$$
（$M$ 取足够大）。在[差方向交换](dipole.md)中取 $P=2x+2z-2y-2w-u+v$，将 $C(P)$ 乘 $C(Q)$，从差荷 $x$ 出发，终端 $t$ 只能为 $w,y,u,p$。各项上界如下。
$$
\begin{array}{c|c|c}
 t & C(P-x+t)& C(Q+x-t)\\ \hline
 w,y & C A d b[l]^2 & C(B^2d+AB b[l])\\
 u   & C A b[l]^3 & C AB d\\
 p   & C A d b[l]^3 & C AB
\end{array}
$$
中列均由 (6) 得到。末列后两行从 $2x$ 抽出两名伙伴，均付 $C AB$，可能剩下的普通配对付 $C d$。末列首行以 $t=w$ 为例，用[六点交换 (7)](pointmirror.md)得
$$
 C(2x-2w+p-y)
 \le \frac{K_{xw}}{G_{xw}} C(x-w+p-y)
       +\frac{H_{wy}(x)H_{xp}(w)}{G_{xw}}
 \le C(B^2d+AB b[l]).
$$
此处 $C(x-w+p-y)\le C A d$ 由普通配对给出，$H_{xp}(w)$ 用近腿估计。到 $y$ 时相同。逐行相乘，除以 $C(Q)$，得
$$
 C(P)\le C(B^2 a[l] b[l]^2+AB b[l]^3)
 \le C AB\,q^2(a B/A)^3(r/l)^{3\lambda}.
$$
对有界 $l$ 可直接抽出双荷 $2x$，其两名伙伴在近处，付 $C AB$，其余因子不超过一，且 $b[l]\gtrsim1$。这样就证得了 (5)。

## 分格和结论

写 $T=\sum_{y\in D_r}P_y$，取大整数 $L$，在尺度 $s=L^h\le r$ 上作边长 $s$ 的嵌套半开立方格。置
$$
 T_E=\sum_{y\in E\cap D_r}P_y,\qquad
 S(s)=\limsup_{\rm vol}\sum_E\int T_E^3\,d\nu,\qquad
 U= AB q^2\, r^9(a B/A)^3 .
$$
当 $s\ge L$ 时，在每个格内按 $P_y/T_E$ 抽三点，零质量格跳过。若有一半以上概率某一对距离小于 $l=s/L$，则某个子格质量至少 $T_E/162$，因为每格及邻格至多 27 个，三对取并。否则互距至少 $l$ 的三元组的乘积和至少 $T_E^3/2$。取 $L\ge1/\epsilon$，由 (5) 及至多 $C(r/s)^3$ 个格得
$$
 S(s)\le C_1 S(s/L)+C_L U(s/r)^{6-3\lambda}.
$$
$C_1$ 与 $L$ 无关。底层 $S(1)\le C AB r^3$，而
$$
 U/(AB r^3)=r^6 b^2(a B/A)\ge r^6 b^3\ge c r^{3/2-3\eta}
$$
用 $V_i\ge 2^{-\eta i}b_1$。取 $0<\tau<\min(6-3\lambda,3/2-3\eta)$，再取 $L$ 足够大使 $C_1 L^{-\tau}<1/2$，递推得 $S(s)\le C_L U(s/r)^\tau$。最高层只需 $O_L(1)$ 格，故 Hölder 给
$$
 \limsup_{\rm vol}\int T\,d\nu
 \le C(AB)^{2/3} U^{1/3}
 = C r^3 a B^2 q^{2/3}.                                               \tag{7}
$$

最后在全空间使用[反向六点交换 (7)](pointmirror.md)，
$$
 G_{xy}J_y\ge K_{xy} F_y-H_{yu}(x)H_{xv}(y).
$$
两三点分别至多 $C AB$ 和 $C A b$。注意 $|v-y|\ge\epsilon r$，此时常数允许依赖已选定的 $\epsilon$。由 (3) 得
$$
 J_y-K_{xy}G_{uv}\ge c a B^2-C A B b
                  =a B^2(c-Cq).
$$
对 $D_r$ 求和，式 (4)、(7) 及 $|D_r|\ge c r^3$ 给 $c\le C(q+q^{2/3})$。这证明 (2)，全程均未假设磁场极限为高斯。

## 无荷二纪录假设的推论

设 $X_l/X_n\le C_0(l/n)^\rho$ 对所有 $1\le l\le n$ 成立，其中 $\rho>1$。取 $0<\eta<1/2$ 使 $\alpha=\rho-3/2+\eta>0$，并记 $D_i=b_{2^i}/a_{2^i}$。由定义
$$
 \frac{2^{-3i/2}V_i}{a_{2^i}}
 \le C_0\max_{0\le h\le i}2^{-\alpha(i-h)}D_h=:C_0 W_i .
$$
于是对任意 $j\ge i$ 均有 $D_j\le C W_i$。事实上选 $e\le j$ 达到 $W_j$ 的最大值，则 $D_e=W_e$。若 $e\le i$，直接有 $W_j\le W_i$。若 $e>i$，由上式知 $2^e$ 满足 (1) 的荷二条件，故由 (2) 得 $D_j\le W_j\le D_e\le C W_i$。

特别地，荷比或者趋零，或者在所有尺度一致离零。若 $\limsup_i D_i>0$，则每个 $W_i$ 一致离零。因为 $D_i\le C$，最大值只能由 $i-h\le C'$ 的位置取得。于是每个 $i$ 后至多 $C'$ 步就有 $h\ge i$ 使 $D_h\ge c$。由轴值递减及固定倍率 $a_{2^i}$ 的可比性得 $D_i\ge c'$。若 $D_i\to0$ 则由单调性和 $g(n)\asymp a_n$ 得 $k(n)/g(n)^2\to0$，反之亦然。因此
$$
 \boxed{\qquad
 \lim_{n\to\infty} k(n)/g(n)^2=0
 \quad\text{或}\quad \inf_{n\ge1} k(n)/g(n)^2>0 .
 \qquad}                                                            \tag{8}
$$
例如 $g(n)\asymp n^{-3/2}$ 时可取 $\rho=3/2$。此时[反射停止 (1) 后的强化](foldcharge.md)已经给出 $k(n)\asymp n^{-3}$，而 (8) 也适用于普通二点有更慢衰减的情况。这里还不能决定一般情形属于哪一支。尤其 $s=t=3/2$ 时两尺度比较相容，尚未排除高斯性，也未得到固定端刚度上界。

