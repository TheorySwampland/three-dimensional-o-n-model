# 两条独立开迹的代价必须分布到不同尺度

采用[加权轴点估计](weightaxis.md)的三维零场最近邻铁磁 XY 记号，取 $\beta=\beta_\chi$ 的全空间自由态。写 $Q_l=[-l,l]^3\cap\mathbb Z^3$，
$$
 X_l=\sum_{Q_l}G,\quad Y_l=\sum_{Q_l}K,\quad
 a_l=X_l/|Q_l|,\quad M_l=\frac{\sum_{x\in Q_l}z_x}
 {\langle|\sum_{x\in Q_l}z_x|^2\rangle^{1/2}},
 \quad P_l=\sum_{x\in Q_l}\langle M_l^2\bar z_x^2\rangle^2 .
$$
$G(x)=\langle z_x\bar z_0\rangle,\ K(x)=\langle z_x^2\bar z_0^2\rangle$，轴向值记作 $g(l),k(l)$。[相遇的一点恒等式 (4)](encounter.md)说明 $P_l/2$ 等于两份流差方向的同号连接事件上、两条开迹在窗内共同访问的不同点数的未条件化期望。这里先固定所有位置和窗口取自由极限，最后才考察尺度增长。

## 结论

假设仅对**普通二点和**有如下统一的单向比较，常数 $C_0<\infty,\ 1\le p<3/2$，
$$
 \frac{X_r}{X_R}\le C_0(r/R)^{3-p}\qquad(1\le r\le R).              \tag{1}
$$
这条额外条件在本页没有证明。它涵盖 $g(r)\asymp r^{-p}$，不要求任何荷二输入。存在 $c>0$ 和 $n_0$ 仅依赖模型与 (1) 中常数，使 $n\ge n_0$ 时
$$
 \boxed{\displaystyle
 \sum_{j=0}^{n}\min\{\,2^{3j} k(\lfloor 2^j/4\rfloor),\, P_{32\cdot2^j}\,\}
 \ \ge c n .}                                                       \tag{2}
$$
特别地，
$$
 \boxed{\qquad Y_N\ge c'\log(2N)\qquad(N\ge1).\qquad}                \tag{3}
$$
而且有无穷多个 $l=2^j$ 同时满足 $l^3 k(\lfloor l/4\rfloor)\ge c/2$ 及 $P_{32l}\ge c/2$。当 $t=\liminf -\log k(R)/(2\log R)=3/2$ 时，[加权轴点估计](weightaxis.md)本身还允许 $Y_N$ 有界，(3) 排除了这一可能。

下文区分两种路径。证明出发点是[合并两条独立单流开迹](twotrail.md)，所得对数代价由单流访问 $H_{ab}(x)=\langle z_a z_b\bar z_x^2\rangle$ 计算。平移和反射把代价转移到 $P_l$，后者才是差方向两条开迹的相遇量。

## 把固定端的访问换成同窗访问

先证明一个**不需要 (1)** 的局部比较。对 $l\ge1$ 和 $l\le |a-x|_\infty,|b-x|_\infty\le 4l$，
$$
 H_{ab}(x)\le C a_l l^{-3/2}
 \min\{l^3 k(\lfloor l/4\rfloor),P_{32l}\}^{1/2}.                    \tag{4}
$$
第一项由[径向三点反射 (2)](radialcharge.md)和 $g(\lfloor l/4\rfloor)\le C a_l$ 给出。后一比较由[位置估计](../infrared/scale.md)及 $X_l$ 单调性得到。以下证第二项，平移使 $x=0$，写 $G_i=G(i)$。

先给出移动一个普通端的反射比较。对非负有限权 $f$，记 $H_{af}(0)=\sum_i f_i H_{ai}(0)$。若 $\vartheta$ 是坐标或整数对角反射，$f=\vartheta f$，原点和 $a'$ 同侧，则
$$
 H_{\vartheta a',f}(0)\le H_{a'f}(0).
$$
这是[混合反射比较](../switch/visit/macro.md)的单普通端版本。确实，在对称自由盒的镜像对写角度为 $\alpha_i\pm b_i$，面上 $b_i=0$。镜像对的换元把乘积 Haar 推到乘积 Haar。相减并同时反射对称化后，差的被积因子为
$$
 2\sin b_{a'}\sin(2b_0)
 \sum_i f_i\cos(\alpha_{a'}+\alpha_i-2\alpha_0)\cos b_i ,
$$
其中镜像点用同一 $\alpha$ 及相反的 $b$。展开镜像边的权
$\exp(2\beta\cos(\alpha_i-\alpha_j)\cos(b_i-b_j))$，面内边只含 $\alpha$，跨半整数面的自镜像边为 $\exp(\beta\cos 2b_i)$。各项 $\alpha$ 积分由非负 Fourier 展开非负。分解 $\sin(2b_0)=2\sin b_0\cos b_0$ 和 $\cos(b_i-b_j)$ 后，$b_i$ 的基准权关于正弦和余弦各自对称，奇幂消失，偶幂非负。有限图展开绝对收敛，过自由极限得比较。面上端点给等号。

从 $f=1_{Q_l}$ 起，可将 $a$ 移至任意 $u\in Q_{\lfloor l/4\rfloor}$。先用格点对称使 $a$ 的第一坐标为 $|a|_\infty$，用两次坐标反射把其余坐标缩至零，再把第一坐标缩到 $|u|_1$，用两次对角反射把这一坐标分给三个坐标，最后还原所需的符号和次序。每次移动到原点同侧，事先把当前权换成 $f+\vartheta f$，由 Fourier 矩非负只会增大。前三次反射的平移部分最大范数各至多 $5l$，后两次各至多 $l$，故最终权由 $32\,1_{Q_{20l}}$ 控制。取 $u$ 平均，得到
$$
 \sum_{i\in Q_l} H_{ai}(0)\le C l^{-3} \sum_{u,i\in Q_{20l}} H_{ui}(0).
$$
将右侧三点同时平移任意 $y\in Q_l$，放大至 $Q_{32l}$，再对 $y$ 平均。由 Cauchy–Schwarz 及磁窗分母平方 $\asymp l^6 a_l$（[位置比较](../infrared/scale.md)给 $X_{64l}\le C X_l$），有
$$
 \sum_{i\in Q_l} H_{ai}(0)
 \le C l^3 a_l (P_{32l}/l^3)^{1/2}.                                 \tag{5}
$$
同样适用于 $b$。由[背景矩阵的两步链](radialcharge.md)，
$$
 G_i H_{ab}(0)\le 2G_b H_{ai}(0)+2G_a H_{bi}(0).
$$
在 $i\in Q_l$ 上求和，左侧系数为 $X_l$，又 $G_a,G_b\le C a_l$，故 (5) 给出 (4)。

## 跨尺度求和

从这里起使用 (1)。对任意固定 $D\ge1$，有
$$
 g(\lfloor D l\rfloor)\asymp_D a_l,\qquad
 \frac{a_r}{a_l}\le C(l/r)^p\quad(r\le l),\qquad
 c l^{-p}\le a_l\le C l^{-1}.                                       \tag{6}
$$
第一式下界可取充分小的固定 $\delta>0$ 使 $X_{\lfloor\delta l\rfloor}\le X_l/2$，由外壳得到 $g(\lfloor\delta l\rfloor)\ge a_l/2$。因 $g(\lfloor\delta l/2\rfloor)\le C_\delta a_l$，由[轴向对数凸性](../infrared/scale.md)把两点间的对数斜率向外延伸即得。其余各式由 (1)、位置比较和滑动红外估计得出。最后的红外衰减在这里使用了临界温度，有序相不满足。

取 $R=2^m$，$a=0,\ b=Re_1$。记
$$
 B_j=\min\{2^{3j} k(\lfloor 2^j/4\rfloor),P_{32\cdot2^j}\}.
$$
对 $r=\min(|x-a|_\infty,|x-b|_\infty)$ 满足 $2^i\le r<2^{i+1}\le R$ 的点，从近端开始插入 $x+2^j e_1$，$j=i,\dots,m$，再连远端。每步两端距 $x$ 均在 $[2^j,4\cdot2^j]$ 内，首末步可分别用 $j=i$ 和 $j=m-1$（远端距 $x$ 至少 $R/2$，至多 $2R$）。用 (4)、(6) 估计
$$
 \delta_x(u,v)^2=\frac{H_{uv}(x)}{G(u-x)G(v-x)}
 \le C\frac{\sqrt{B_j}}{2^{3j/2} a_{2^j}}.
$$
由[背景矩阵三角不等式](weightaxis.md)及 $G(a-x)G(b-x)/g(R)\le C a_{2^i}$，
$$
 \left(2^{3i/2}\frac{H_{ab}(x)}{g(R)}\right)^{1/2}
 \le C\sum_{j=i}^m 2^{-(3/2-p)(j-i)/2} B_j^{1/4}.
$$
取四次方，计入壳内至多 $C2^{3i}$ 个点，再对 $i$ 求和。核因 $p<3/2$ 绝对可和，故由卷积的 $\ell^4$ 界得
$$
 \sum_{r<R} \left(H_{ab}(x)/g(R)\right)^2
 \le C\left(1+\sum_{j=0}^m B_j\right).
$$
这里按 $x$ 求和，常数项计 $r=0$。

当 $2^j\le r<2^{j+1}$，$j\ge m$，两端距 $x$ 均不超过 $4\cdot2^j$，直接用 (4)。到 $j=n$ 为止，每壳贡献至多 $C B_j$，因为 $a_{2^j}\le C a_R$。再以外由 $H_{ab}(x)\le G(a-x)G(b-x)$ 和红外界得总贡献至多 $C R^{2p}2^{-n}$。综上由[两条开迹 (1)](twotrail.md)有
$$
 \log\frac{2g(R)^2}{k(R)}
 \le C\left(1+\sum_{j=0}^n B_j+R^{2p}2^{-n}\right).                 \tag{7}
$$

最后取 $m=\lfloor n/4\rfloor$，尾项一致有界。对 (4) 取 $a=b=Re_1,\ x=0,\ l=R$，左侧恰为 $k(R)$。因此
$$
 \frac{2g(R)^2}{k(R)}\ge c R^{3/2-p}/\sqrt{B_m}.
$$
若 $B_m\ge n$，(2) 已成立。否则对数至少为 $(3/2-p)m\log 2-\frac12\log n-O(1)$，对充分大的 $n$ 是 $n$ 的正倍，由 (7) 得 (2)。

由荷二位置比较 $K(v)\ge k(|v|_1)$，在互不交的环带 $2^{j-3}<|v|_1\le2^{j-2}$ 求和，有 $\sum_{j=0}^n B_j\le C Y_{2^n}$，最初几项用原点吸收。由单调性得 (3)。同样 (2) 排除所有充分大 $j$ 的 $B_j<c/2$。

这里的关键差距是 $P_{32l}$ 与 $Y_{32l}$ 的比值。若每个二进壳都只付常数量级的代价，(2) 仍可成立，而 $Y_N$ 只按对数增长。[相遇二阶矩](encounter.md)和[非高斯判据](chargecriterion.md)尚不能在这种情况下推出四阶亏损的正常数下界。
