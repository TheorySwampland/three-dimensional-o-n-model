# 对未翻转的内盒电流读数换端

**研究稿，待复核。** 三维最近邻铁磁 XY，零场，自由磁化率阈值 $\beta_\chi$。用最大范数，令 $a=0$，$Q_s=\{|x|\le s\}$，点名也表示单位整数荷，
$$
 z_i=e^{\mathrm i\theta_i},\quad G(x)=\langle z_x\bar z_a\rangle,\quad
 g(t)=G(te_1),\quad X_s=\sum_{Q_s}G,\qquad A_s=X_s/s^3.
$$
一份普通有向流在物理源 $P$ 下的未归一质量为 $C(P)=\langle z^P\rangle$，只除以真空配分。在 $Q_H$ 内给定一组边，记全部有向重数为 $X$，其未归一质量为 $M_P(X)$。记 $\pi_v(X)=M_{a-v}(X)/G(v)$。先固定几何，取自由盒穷竭。[有限读数的公式](../../large-charge/jointbox.md)及局部紧性给出这些离散测度的极限。

## 结论

固定 $\kappa>0$、$C_0<\infty$ 与 $4/3<\rho\le2$。取整数 $l,N$，$1\le H\le l/4$，$T=N/l\ge 2$，假定
$$
 g(2l)\ge\kappa A_l,\qquad
 g(6N)\ge\kappa A_N,\qquad
 \frac{X_s}{X_N}\le C_0(s/N)^\rho\quad(l\le s\le N).                 \tag{1}
$$
存在一份与终点无关的概率 $\bar\pi_{l,N}$，使
$$
 \boxed{\quad
 \sup_{N\le |v|\le 2N}\|\pi_v-\bar\pi_{l,N}\|_1
                 \le C(\log T)^{-1}.
 \quad}                                                             \tag{2}
$$
这里 $\|\cdot\|_1$ 计质量的绝对值之和。常数只依赖 (1) 中的常数和模型。无须磁四点 Wick 反设，也不要求 $s^{3/2}g(s)$ 有界。特别是 $H$ 与 $N$ 只需要有大的**倍率**。若 (1) 的增长比较对所有 $1\le s\le N$ 及所有 $N$ 成立，则
$$
 \boxed{\quad
 \sup_{|v|,|w|\ge N}
       \|\pi_v-\pi_w\|_{1,Q_H}\le C(\log(N/H))^{-1}
             \qquad(N\ge 2H\ge2).
 \quad}                                                             \tag{3}
$$
可把其中一个端点送至无穷。这给[单端极限](../../large-charge/endbox.md)的一种不同估计。(2) 只用终端以前的一个区间。(3) 的全区间假设尚未无条件证明。

本证明先把 $X$ 固定，再在删边图中作背景开迹。原有[两端增长盒](../../large-charge/endbox.md)从同一条全图开迹作中间访问，通过翻转末段改变物理终点，须排除翻转波及读数的例外。本页只处理单端，但不需用格点并集界估计晚返。关键是对坏读数先作中性反射，再作一次带荷反射。

## 电流事件的反射

记 $\mathcal U=\{\pm 2l e_i:1\le i\le3\}$，$T_u=a-u$，令
$$
 d_X=\tfrac16\sum_{u\in\mathcal U}M_{T_u}(X),
 \qquad d=\sum_X d_X=g(2l),\qquad \nu(X)=d_X/d .
$$
对任意重数事件 $E$ 置 $p=\nu(E)$。以局部角函数 $F_E$ 表示它，具体把被读边的角权按有向次数展开，只保留 $E$ 的项，再除以这些边原角权的乘积。点名作荷时 $z^u=z_u$。于是
$$
 \langle F_E z^P\rangle=\sum_{X\in E}M_P(X).
$$
固定 $l$ 时 $F_E$ 有界，支于 $Q_H$，但不要求逐角值被一控制。插入其它不交边集的记录时仍相乘。反射内积中共轭的对应记录将箭头反向。因此两侧都带读数指示时，可在电流展开中去掉任一侧限制取上界。所有计算可先限制有限多个重数表再取极限，或逐边用绝对收敛展开。

设 $D\ge 32l$，$x,y$ 同处某个法向外半空间，例如 $x_1,y_1\ge D$，允许 $x=y$。写
$$
 B_X(x,y)=
   \frac{\tfrac16\sum_{u\in\mathcal U} M_{T_u+x-y}(X)}{d_X},
       \qquad d_X>0.
$$
若 $d_X=0$，这些外部插入和 $M_{a-v}(X)$（$v$ 在外部）也为零。确实，在[删边公式](../../large-charge/outershift.md)中任两个外点可在未删部分沿有限正边路相连，荷由一点移到另一点不改变正性。过热力学极限后也如此，由固定有限剩余荷在各分量内可配平时已有正的有限子图下界。以下公式忽略零权读数。

有两个估计，隐常数只用模型与近端合格常数。
$$
 \begin{aligned}
 \sum_{X\in E}\nu(X)|B_X(x,y)-G(x-y)|
 &\le C A_D\left[(l/D)^{1/2} p^{1/4}+l/D\right],                  \tag{4}\\
 \sum_{X\in E} M_{a-x}(X)
 &\le C\sqrt{A_D A_l\,(l/D)p}.                                     \tag{5}
 \end{aligned}
$$
(5) 只要求 $|x|\ge D$。

具体地，给 $u\in\mathcal U$，令 $U=F_E z^{T_u}$，$U_0=U-\langle U\rangle$。相距原点 $t\ge 4l$ 的任一坐标格点面记为 $\vartheta$，复反射内积中记 $m=\langle U_0\,\overline{\vartheta U_0}\rangle$。去掉反射侧的读数限制后，
$$
 m\le \langle U\,\overline{\vartheta U}\rangle
   \le\langle U\,\overline{\vartheta z^{T_u}}\rangle
   \le 6 d^2 p+C A_t\sqrt m .                                       \tag{6}
$$
末项用反射 Cauchy–Schwarz。单独的中性偶极 $z^{T_u}-d$ 的反射范数平方由[复 Wick 上界](../../sector/matching.md)至多为 $C A_t^2$，因为组内配对的 $d^2$ 正好扣去。两端至任一对面端点的距离至少常数乘 $t$，用[位置比较](../../infrared/scale.md)。因此 $\sqrt m\le C(d\sqrt p+A_t)$。

实部、虚部的反射平方分别非负，其和为上述复反射平方。由[穿过正间隙的反射范数 (1)](../../continuity/prediction.md)，在 $4l\le t\le D/4$ 时，关于距原点 $\lfloor D/2\rfloor$ 的中间面的 $U_0$ 反射范数至多为
$$
 C\sqrt{t/D}\,(d\sqrt p+A_t).
$$
另一侧 $z^{x-y}-G(x-y)$ 的反射范数至多为 $C A_D$，仍用同一中心化 Wick 计算，这里无须 $|x-y|$ 有下界。对两侧用反射 Cauchy–Schwarz，平均 $u$ 并除以 $d$，以 $A_t/d\le C l/t$ 得
$$
 \left|\sum_{X\in E}\nu(X)(B_X(x,y)-G(x-y))\right|
 \le C A_D\sqrt{t/D}\,(\sqrt p+l/t).
$$
取 $t$ 为 $l/\sqrt p$ 截到 $[4l,D/4]$ 后的整数，$p=0$ 时直接略去。再对 $E$ 内正、负偏差分别应用，即得 (4)。

对 $F_E z_a$ 作带荷反射。关于距原点 $l$ 的任一近镜面，其反射平方至多为读数事件在对应 $a-u$ 源下的未归一质量，故至多 $6dp$。这里也是去掉反射侧的读数限制，但没有扣去均值，因为角函数的净荷是一。传到中间面再与一枚远自旋配对，得到 (5)。这些反射估计中未用 $F_E$ 的逐角界作常数。

## 异常读数同时按两种律估计

令 $\lambda=3-\rho<5/3$，取足够小的固定 $\beta>0$，下文可取 $\beta=(5/3-\lambda)/100$。置 $D=\lfloor N T^{-\beta}/4\rfloor$，$\tau=T^{-\beta}$。只需 $T$ 足够大。考虑一批点 $x,y$ 位于同一法向外半空间 $x_1,y_1\ge D$ 且 $|x|,|y|\le 3N$。固定 $x$，给 $y$ 任意概率权 $\sigma_y$。定义事件
$$
 E_x=\left\{X:\ \sum_y\sigma_y |B_X(x,y)-G(x-y)|>\tau A_N\right\}.
$$
同样可令 $\sigma$ 集中于一个确定点。由 (4) 逐 $y$ 使用同一事件，记 $p=\nu(E_x)$，有
$$
 p\le C T^{4\beta}
       [(l/D)^{1/2}p^{1/4}+l/D],
$$
因为 $A_D/A_N\le (N/D)^3$。右边至少有一项达到左边的一半，解得 $p\le C T^{-2/3+6\beta}$。由 (5) 和 (1)，
$$
 \sum_{X\in E_x} M_{a-x}(X)
 \le C A_N T^{(\lambda-5/3+10\beta)/2}\le C A_N T^{-\beta}.        \tag{7}
$$
这一步需要 $5/3-\lambda>0$。最后一个上界还可在同一个 $x$ 上对 $O(\log T)$ 组概率权取并。这里 (7) 中倒数第二项实际至多 $C A_N T^{-45\beta}$，足以吸收该因子。

## 固定读数后的辅助开迹

先在有限自由盒中作此构造，所有位置在盒内，读数边删除后盒外层仍连通。写 $F_X(z)=M_{a-z}(X)$。条件于 $X$，用下式三个量作为一条辅助随机访问集 $I$ 的矩上界及等式，
$$
 \begin{aligned}
 F_X(v)\Pr_X(z\in I)&=F_X(z)B_X(z,v),\\
 F_X(v)\Pr_X(z,w\in I)&\le(\sqrt{L_{zw}}+\sqrt{L_{wz}})^2,\qquad
 L_{zw}=F_X(z) B_X(z,w) B_X(w,v).
 \end{aligned}                                                       \tag{8}
$$
$z,w,v$ 为互异外点。不是要求原物理流在保持读数后自身有这些访问概率。

说明构造。给定 $X$ 后，删去读数边，每份质量为同一正因子乘删边图的荷矩，余荷在 $a$ 处的部分写成 $P=a-\partial X$，其中 $\partial X$ 是已读有向重数的出减入。增添一个辅助点 $o$，以相同边强 $\epsilon$ 接至每个 $u\in\mathcal U$，在该图中用[整数背景开迹](../../switch/background.md)的背景 $P-o$，有向核记为 $K$。随 $\epsilon\downarrow0$，背景配分首项从 $o$ 的一条边取得，故
$$
 K(z,w)\longrightarrow B_X(z,w),\qquad
 K(o,z)/K(o,v)\longrightarrow F_X(z)/F_X(v).
$$
确实前者为两种背景插入的一次项之比，后者分子、分母的荷分别为 $P-z,P-v$，取零次项即可。

在改变的图中取 $o$ 到 $v$ 的背景开迹并按总质量归一。一访给 (8) 首式。二访保留两个顺序的首项系数一，简述如下。用[背景的删环表示](../../switch/background.md)披露碰 $w$ 的圈，背景真空向量为单位向量 $e$。$o$ 到 $z$ 和 $z$ 到 $v$ 的两端向量除以对应 $K$ 后记为 $u_1,u_2$，保留 $o,v$ 的端点因子，$z$ 的端点因子暂放大到一。于是 $\|u_i\|\le1$，而
$$
 0\le 1-\langle u_1,e\rangle\le K(o,w)K(w,z)/K(o,z),\qquad
 0\le 1-\langle u_2,e\rangle\le K(z,w)K(w,v)/K(z,v).
$$
内积 $\langle u_1,u_2\rangle$ 是条件于访问 $z$ 时回避 $w$ 的概率。用
$$
 1-\langle u_1,u_2\rangle\le
 (\sqrt{1-\langle u_1,e\rangle}+\sqrt{1-\langle u_2,e\rangle})^2
$$
即得 (8)。这里只用了[跨壳二访](../../large-charge/tailorder.md)中上界的部分。外点在同一连通分量内，正分母均存在。只需保留有限多个探测点的访问指示，故可对 $\epsilon$ 取子列极限。随后固定全部位置作自由穷竭，按可数个正权读数再作对角抽取，即可在极限测度上使用 (8)。

## 中间壳的加权平均

取 $N\le |v|\le2N$，先设 $v_1\ge N/4$。选择二进尺度
$$
 N T^{-\beta}\le s\le N T^{-\beta/2},\qquad g(6s)\ge c_* A_s ,
$$
相邻所取半径之比至少为十六。有 $m\gtrsim\log T$ 个可选。事实上区间低端与高端的 $X$ 比由 (1) 和滑动红外至多为 $C T^{-(\rho-1)\beta}$。由统一倍增，在两端各去掉固定倍率后仍有 $c\log T$ 个二进半径 $l'$ 满足 $X_{l'}-X_{l'/2}\ge c' X_{l'}$。故 $g(l'/2)\gtrsim A_{l'}$，取 $s=l'/16$ 再稀疏化即得。所有常数允许依赖 $\rho$。

置 $S_s=\{z:s\le z_1<2s,\ |z_2|,|z_3|\le s\}$，$D_s=\sum_{z\in S_s} G(z)\asymp X_s$。对每个 $z\in S_s$ 保留如下好读数。
$$
 |B_X(z,v)-G(z-v)|\le\tau A_N,\qquad
 |S_t|^{-1}\sum_{w\in S_t}|B_X(z,w)-G(z-w)|\le \tau A_N
 \quad\text{对所有所选的 }t .
$$
记其指示为 $J_z(X)$，由 (7) 有
$\sum_X(1-J_z)F_X(z)\le C A_N T^{-\beta}$。令
$$
 \mathbb P(X)=F_X(v)/G(v),\qquad
 N_s=D_s^{-1}\sum_{z\in S_s} J_z(X)\mathbf1_{\{z\in I\}},
 \qquad Z=m^{-1}\sum_s N_s.
$$
下文用 $\delta=T^{-\beta/4}$。所有探测点满足 $G(v-z)/G(v)=1+O(\delta)$。可按[远端移动 (4)](../../large-charge/endbox.md)用垂直 $v_1$ 方向的中间反射面，平移一端引起的反射平方差为 $O(A_N |z|/N)$，另一端的平方范数为 $O(A_N)$。这里 $G(v)\ge g(6N)$。由 (8) 与 (7)，对任意 $0\le f(X)\le1$ 一致有
$$
 \mathbb E[fN_s]=
   D_s^{-1}\sum_{z\in S_s}\sum_X f(X) F_X(z)+O(\delta).               \tag{9}
$$
对 $X$ 积分前仅在 $J_z=1$ 上近似 $B_X(z,v)$。记 (9) 右边的主项为 $h_s(f)$，它是一份概率测度对 $f$ 的积分。

若 $s<t$，(8) 中第一个顺序乘以 $f(X)$ 并除以 $G(v)D_s D_t$ 后，在两个壳和好读数上求和至多
$$
 \frac{1+C\delta}{D_s D_t}
 \sum_{z\in S_s}\sum_X f(X) F_X(z)\sum_{w\in S_t}(G(z-w)+\tau A_N)
 \le h_s(f)+C(\delta+s/t).
$$
在此先用 $J_w$ 控制末段，再用 $J_z$ 控制行误差。将 $S_t$ 平移 $z$ 只在 $O(s t^2)$ 个点改变，差集上 $G\lesssim A_t$。另一个顺序按同样做法至多
$$
 C |S_s|A_t/D_s\le C s/t .
$$
末步用滑动红外。几何平均项用 Cauchy–Schwarz。$s=t$ 时相同的行误差估计和 $\sum_{w\in S_s}G(z-w)\le X_{4s}$ 给 $\mathbb E N_s^2\le C$，对角线用一访。因而
$$
 \mathbb E[f N_s N_t]\le h_s(f)+C(\delta+\sqrt{s/t})\qquad(s<t).
$$
将壳从小到大标为 $s_1,\ldots,s_m$。由 $f(Z-1)^2\ge0$ 及几何可和性，
$$
 \begin{aligned}
 \sum_X f(X)\pi_v(X)
 &\ge 2\mathbb E[fZ]-\mathbb E[fZ^2]\\
 &\ge \sum_{i=1}^m
    \left(\frac2m-\frac{2(m-i)}{m^2}\right)h_{s_i}(f)
                  -C(\delta+1/m)\\
 &\ge \sum_{i=1}^m\frac{2i}{m(m+1)}h_{s_i}(f)-C/\log T .             \tag{10}
 \end{aligned}
$$
右边的加权平均是与 $v$ 无关的一份概率。再对 $1-f$ 应用即得双边估计。保留第一个顺序中的 $f$ 与内壳权使得最后无需对 $1/m$ 再开平方。

若 $v$ 改在其它有向坐标的外半空间，可以分别使用以该坐标为法向的同一构造。任意两条非相反的坐标方向可取一个公共远端 $v$，在这两个方向的坐标均为 $N$，从而相应两份壳平均的距离至多 $C/\log T$。相反方向经第三方向比较。固定其中一份平均作 $\bar\pi_{l,N}$ 即得 (2)。

## 全区间比较的推论

若有文首 (3) 所述统一增长，则固定倍率上轴值与 $A_s$ 可比，见[远端传递 (4)](../../large-charge/outerleg.md)。上述证明还允许
$$
       N\le |v|\le N T^{\beta/4}.
$$
此时 $G(v)\gtrsim A_N T^{-3\beta/4}$，按实际端距使用[远端移动](../../large-charge/endbox.md)仍有相对误差 $O(\delta)$。把所有好读数门槛中的 $\tau$ 换成 $T^{-2\beta}$，则 (7) 中 $p$ 的上界可改用 $C T^{-2/3+8\beta}$，带荷上界仍为 $C A_N T^{-\beta}$。故 (9) 及其后的二访计算仍成立，壳平均仍与远端无关。

取 $l=4H$，可设 $N/l$ 充分大。由 $N_0=N$，$N_{j+1}=\lfloor N_j(N_j/l)^{\beta/4}\rfloor$ 定义一列半径。每一对相邻区间有公共端点，且 $\log(N_j/l)$ 至少按倍率 $1+\beta/8$ 增长，故逐段用 (2) 的扩大版，误差的总和至多 $C/\log(N/l)$。有界倍率用概率测度总质量补上。这就证明 (3)。

本页没有将两端联合读数视为两个独立边缘。主估计也未处理真实触面迹离开内盒后的返回。
