# 化学势压强在自由横宽上的一致逼近

**条件定理，研究推导待复核。** 假设三维最近邻零场 XY 在 $\beta_c=\beta_\chi$ 的标准柱曲率全尺度一致有界。给定 $0<b\le\beta_c$、格距 $1/R$，$R\ge1$。沿一根格轴用化学势 $s/R$，设
$$
   \mathcal G_R(s)=R^3 g_b(s/R),\qquad
   \mathcal G_{R,r}(s)=\frac{R^2}{(8r+1)^2}
                       \sup_{q\in\mathbb Z}\{s q-R E_q(r)\}.
$$
右端用半宽 $4r$ 的自由横截面，$r$ 为正整数。按[无限柱与横向平铺](../../../ising-to-o-n/work/lee/potential.md#无限柱和横向平铺)，对每个固定格距和温度有 $0\le\mathcal G_{R,r}\le\mathcal G_R=\lim_{r\to\infty}\mathcal G_{R,r}$。本页证明对任意 $S<\infty$，
$$
 \boxed{\quad
    \lim_{K_0\to\infty}
     \sup_{\substack{R\ge1,\ r\ge K_0 R,\ 0<b\le\beta_c\\ |s|\le S}}
                   \big(\mathcal G_R(s)-\mathcal G_{R,r}(s)\big)=0 .
        \quad}                                                        \tag{1}
$$
特别地，逼近到给定精度只需有限的物理横宽，**不必先固定格距**。还给出一分量非均匀长波测试的局部上界。无须磁质量条件。

## 切出带侧壁的长方盒

以下记 $K=r/R$，$W=8r+1$。取固定大整数 $H$ 和 $h=\lceil HR\rceil$，令 $d=\lceil \sqrt H R\rceil$。先使 $K$ 充分大。用时间间距 $h$、两横向间距 $W+1$ 的整格壁，把所有壁上的点都钉为零角。盒的内点时间为 $1,\ldots,h-1$，横向为 $1,\ldots,W$ 的两重积。两张时间壁叫左端、右端，另四壁合称侧壁。盒内普通边用 $b$，各通往壁的边用一枚强度 $b$ 的正场标签，若同一点有多枚则保留各自的名称。

取 $0<\epsilon<1/20$。横向上选非负表 $\zeta$，在离侧壁不超过 $\epsilon W$ 的区域为零，在离侧壁至少 $2\epsilon W$ 处为常数。按整张 $(W+1)^2$ 周期表的平均值一归一化，可取
$$
       \max\zeta\le1+C\epsilon,\qquad
              |\Delta^j\zeta|\le C_\epsilon W^{-j}\quad (j=1,2).
$$
$\Delta$ 为任一方向的一步差分。取非负、有统一上界且只支在中间三分之一的 $a_t$，$0\le t<h$，$\sum a_t=h$。时间正边的测试取为
$$
               A_t(z)=a_t\,\zeta(z) F_t(z)/R ,
$$
其余键为零。这里 $z$ 表横坐标，$|F_t|\le S$，两阶横向差分满足 $|\Delta^j F_t|\le C_0(KR)^{-j}$。不要求时间正则性。以 $v=h(W+1)^2/R^3$ 为分摊给一盒的物理体积，对任意固定 $p>1$ 有
$$
 \begin{split}
 \frac1v\log\mathbb E_{\rm 盒}\exp((I,A))
 &\le \mathcal G_{R,r}\left(
       \frac{p h(1+C\epsilon)}{h-d}\sup_{t,z}|F_t(z)|\right)\\
 &\qquad +\frac C{H^2}
                +\frac{C_{H,p,\epsilon,S,C_0}}K .
 \end{split}                                                         \tag{2}
$$
$C$ 只依赖标准柱界及固定的截面约定。第一项中 $p$ 可任意趋近一，代价只在最后一项的常数中。

## 左端与侧壁放在同一组

采用[穿板开迹逐迹规约](guard.md#按每条开迹单独规约)。记
$$
             \Psi(t,z)=\frac1R\sum_{j<t}a_j\zeta(z)F_j(z),
                  \qquad U(z)=\Psi(h,z).
$$
$\Psi$ 在左端和侧壁的邻域为零，在右端邻域为 $U(z)$。令 $D$ 为终点减起点的格差分，只作用在普通边上。把左端及侧壁标签统称为第一类，右端为第二类。闭迹和两端都是第一类的开迹可用 $B_-=A-D\Psi$ 代替原表，两端都是第二类的用 $B_+=A-D(\Psi-U)$。两表均只有横向分量。

将第二类按边长 $\lfloor R\rfloor$ 的格胞分组，可在整个横平面上划分后截断。用固定数目的颜色使同色胞的五倍扩大互离。取格胞中心 $z_i$，截断处将 $U$ 延拓为零。沿用[穿板规约 (3)](guard.md#按每条开迹单独规约)的格胞切口 $\rho_i$ 和右端切口 $\eta$，设
$$
  B_c=B_-+D\left(\eta(t/h)
                    \sum_{i\text{ 颜色为 }c}\rho_i(z)
                            (U(z)-U(z_i))\right).
$$
从第一类走到颜色为 $c$ 的第二类第 $i$ 胞，沿迹读数恰为 $U(z_i)$ 加 $B_c$ 的读数，反向则常数项取负号。$B_c$ 在第一类及该色第二类标签的固定正倍 $R$ 邻域为零。当 $K$ 充分大时，距侧壁 $O(R)$ 处的格胞及其扩大上 $U$ 恒为零，所以同样的规约适用于横向截断处。每张余表有
$$
        R\|B_*\|_\infty+R^2\|\Delta B_*\|_\infty
                          \le C_{\epsilon,S,C_0} H/K .
$$
时间差分只需 $a_t F_t$ 的横向一阶差分。

将穿板常数项分成两组，左端到右端组取 Hölder 指数 $p$，侧壁到右端组与其余各组等分剩下的共轭指数倒数。各组按独立翻向以 $\cosh$ 乘积求均值，删去该组不需用的正场标签，见[选迹比较](../shell/wire.md#幽灵开迹的分组)。同一点有多枚标签时，选迹展开先指定所走的那一枚，余图正场取标签和，比较逐枚有效。对余表组，删完后正场距测试至少 $cR$。由[正场远离的小测试估计 (2)](guard.md#离正场有一段距离的小测试)，至多 $C H K^2$ 张尺度 $R$ 的格盒给总对数代价
$$
                         C_{p,\epsilon,S,C_0} H^3 .
$$
对侧壁到右端组，只保留 $U(z_i)\ne0$ 的右端胞，删去左端及其它右端标签。将常数项的绝对值统一放到 $h(1+C\epsilon)S/R$。两组间的距离至少 $\epsilon W/2$。侧壁按直径至多 $R$ 分片只需 $O(H K)$ 片。逐片用[标准柱曲率比较](../../../ising-to-o-n/work/lee/spectrum.md#较短柱体与纪录半径)，先删掉其余侧场再将全部远端扩至外壳，得相对角曲率至多 $C H K$。$R$ 有界时也可逐点用场强作界。因此按[任意虚角估计](../../../ising-to-o-n/work/lee/screen.md#任意源的不等式)，该组对数代价至多 $C_{H,p,\epsilon,S} K$。此处允许常数随 $H$ 指数增加。

## 真正跨越两端的主项

左端到右端组删去全部侧壁标签。用所有右端胞，逐迹将常数项的绝对值放到
$$
                   u=\frac hR(1+C\epsilon)\sup |F_t(z)|.
$$
从而该组对数至多
$$
                   \frac1p\log\frac{Z_h(-\mathrm i p u)}{Z_h(0)} .
$$
这里 $Z_h$ 正是**自由横截面**两端相对角配分。侧壁被删掉以后，普通边仍是横宽 $W$ 的自由矩形柱。轨迹两端的偏移之和只在跨两端时非零。

记 $b_q(n)$ 是该柱的两端角配分 Fourier 系数，$\lambda_q$ 是荷 $q$ 的转移首值。由[谱分解与对齐归一化 (3)–(4)](../../../ising-to-o-n/work/lee/spectrum.md#对齐边界的精确归一化)，
$$
 \begin{aligned}
    \log\frac{Z_h(-\mathrm i p u)}{Z_h(0)}
    &\le \sup_q\{p u q-(h-d)E_q(r)\}
           +\log\frac{\lambda_0^{h-d} Z_d(0)}{Z_h(0)}\\
    &\le \frac{(h-d)W^2}{R^3}
                \mathcal G_{R,r}\!\left(\frac{Rpu}{h-d}\right)
                                  + C(W/d)^2 .
 \end{aligned}                                                       \tag{3}
$$
第一步逐项用 $b_q(h)\le\lambda_q^{h-d} b_q(d)$。第二步的端点误差至多 $2\log(2)$ 倍的长 $d$ 固定端曲率，按直径 $d/16$ 的贴片求和即可。除以 $v$ 并加上前述各项，得 (2)。

## 一致逼近与非均匀长波上界

先取横截面任意大的自由柱和时间周期为 $h$ 的大倍数。在全体时间正边取常数 $s/R$。它是上述周期切口表在所有时间和横向原点平移下的平均，其中 $F_t\equiv s$。将每张平移表的对数矩用凸性平均，再用[纯虚偏移增边](../../../ising-to-o-n/work/lee/potential.md#纯虚偏移的单调性)把每个整格壁钉成同一个角，独立旋转后取零角。因测试在壁邻域为零，配分比逐盒分解。距自由侧边不足一盒的部分可直接逐键取模，上界为每键 $b(\cosh(C S/R)-1)$ 的对数代价。先送时间周期，再在固定 $R,H,K$ 送横向宽度无穷，这部分贡献为零。故 (2) 右侧亦上界 $\mathcal G_R(s)$。

由[标准柱给出的三次上界 (5)](../../../ising-to-o-n/work/lee/potential.md#切成接线层)及临界比较，$\mathcal G_R$ 在每个紧区间上一致有界，小 $R$ 可用逐键模界。因 $0\le\mathcal G_{R,r}\le\mathcal G_R$，两族凸函数在紧区间上一致 Lipschitz。先令 $K_0\to\infty$，再取 $H\to\infty$、$p\downarrow1$、$\epsilon\downarrow0$，由 $d/h\le C/\sqrt H$ 得 (1)。

同一分块在全格自由态给出对实光滑紧支标量 $f$ 的上界
$$
 \boxed{\qquad
  L^{-3}\log\mathbb E e^{s X_R(f(\cdot/L)e_x)}
           \le\int_{\mathbb R^3}\mathcal G_R(s f(y))\,dy +o_{L\to\infty}(1).
                    \qquad}                                          \tag{4}
$$
其中 $X_R$ 用格距 $1/R$ 的精确线积分，误差对 $R\ge1,0<b\le\beta_c,|s|\le S$ 一致。具体取 $r=\lceil K_0 R\rceil$，每个平移表中 $F_t$ 是沿时间键的 $s f$ 平均，故 $L\ge K_0+1$ 时满足 (2) 的差分条件，只须按 $f$ 放大 $S,C_0$。先在包含整个支撑及其邻盒的有限自由图上作比较，再送耗尽。仅相交支撑的盒有贡献，总物理体积至多 $C_f L^3$ 于充分大 $L$。在 (2) 中用 $\mathcal G_R$ 放大第一项，按紧区间一致 Lipschitz 可将各盒的上确界替换为各点绝对值，除以 $L^3$ 后总误差为 $O_f((K_0+H+1)/L)$，常数也可依赖 $S,p$。先令 $L\to\infty$，再按 (1) 的参数次序，即得 (4)。证明没有把一般局部偏移当作恒定化学势，均匀压强只用于自由侧壁的端到端那一组。
