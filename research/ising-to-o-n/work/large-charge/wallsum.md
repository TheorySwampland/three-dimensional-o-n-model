# 一荷首投影从截面到整条侧壁的比较

三维最近邻 XY 在 $\beta=\beta_\chi$，零场。取 $B_r=[-4r,4r]^2\cap\mathbb Z^2$，柱侧壁自由，采用[原格点传递核](proof.md)，截面内的边在输入、输出各计半权。对单位首向量取 Fourier 系数正的版本，记
$$
 m=m_r=E_1(r),\quad a_x=\langle\psi_1,e^{\mathrm i\omega_x}\psi_0\rangle,
 \quad a_*=\max_x a_x,\quad P_j=\sum_{x\in B_r} a_x^j,
 \quad W=\sum_{x\in\partial B_r}a_x,\quad L=\log(2r).
$$
$\partial B_r$ 是最外一圈，$F$ 为其中任一条完整侧边。所有常数只依赖临界模型。有无条件估计
$$
 \boxed{\quad W\ge \frac{c}{r^{3/4}L^{1/4}},\qquad
 S_F:=\sum_{w\in F}a_w^2\ge \frac{c}{r^{5/2}L^{1/2}},\qquad
 m_r-m_{3r}\ge \frac{c}{r^{7/2} L^{5/2}} .\quad}                       \tag{1}
$$
末式把[一段接缝的尺度差 (1)](ribbon.md)中的 $23/4$ 改为 $7/2$。证明使用两种路径。双副本的条件访问矩把整层振幅的三次和传给边界，普通单份桥在首次到层之前每一步都保留当前位置的振幅。若先把它取成最大值，会丢掉三次和的结构。

## 临界出盒与时间压缩

在无限长自由柱上记点积为 $G$。每个 $x\in B_r$ 有
$$
 \sum_{w\in\partial B_r}\sum_{k=0}^{4r}G((0,x),(k,w))\ge c,\qquad
 \sum_{w\in\partial B_r}G((0,x),(0,w))\ge c/r.                         \tag{2}
$$
令 $d$ 为 $x$ 到最近侧壁的距离，$d=0$ 时取自身项。否则以 $(0,x)$ 为中心取半径 $d$ 的立方盒，一个面在该壁上。临界[首次越界判据](../infrared/scale.md)在这个自由盒给出
$$
 1\le (\beta_\chi/2) \sum_{u\in Q_d, v\notin Q_d, u\sim v}
                  G_{Q_d}(0,u).
$$
立方对称使每个指定面的和至少为常数，时间反射使其非负时间部分仍至少为常数。增边至柱得到首式。再用[同侧反射比较](../infrared/reflection.md)将时间位移 $k$ 压至零即可。具体地，镜面在 $k/2$，先取关于它对称的有限自由柱，再作穷竭。必须在正确的横截面上作这次时间反射，全程不添加侧壁周期键。

## 双访矩的带权形式

在任意有限连通正耦合自由图，取源 $o$、非空点集 $T,T'$，以及 $f_z\ge0$。置 $V_z=\sum_{y\in T'}G(z,y)$。则
$$
 \sum_{z\in T} f_z G(o,z)
 \le 2\left(\max_{z\in T}\sum_{v\in T}
                  G(z,v) f_v/V_z\right)\sum_{y\in T'}G(o,y).          \tag{3}
$$
证明使用[有限图双访矩](corner.md)的同一个正测度。在各个 $o,y$ 的双副本重数律上取权 $G(o,y)$，对 $y\in T'$ 作不交并。给定重数的开迹访问概率 $p_z$ 满足
$$
 \int p_z=G(o,z)V_z,\qquad
 \int p_zp_v\le G(z,v)[G(o,z)V_v+G(o,v)V_z].
$$
这是[双定向 (4)](../switch/identity.md)和四腿上界，允许重合标号。将 $\sum_{z\in T}f_z p_z/V_z$ 作 Cauchy–Schwarz，即得 (3)。只用条件概率的乘积。有限集固定后，按自由穷竭也可在无限柱使用。

现在令
$$
 T=\{0,\ldots,4r\}\times B_r,\qquad
 T'=\{0,\ldots,8r\}\times\partial B_r .
$$
由 (2) 首式对所有 $z\in T$ 有 $V_z\ge c$。取 $f_{(t,y)}=b_y\ge0$，$o=(-N,x_0)$。先固定 $r,N$ 穷竭，再令 $N\to\infty$，乘上 $e^{mN}/a_{x_0}$，首投影给
$$
 e^{mN}G(o,(t,y))/a_{x_0}\longrightarrow e^{-mt}a_y.
$$
两边对时间的几何和之比至多为二。由[临界自由态红外界](../infrared/scale.md)，对 $0\le s\le4r$，
$$
 \sum_{t=0}^{4r}G((s,x),(t,y))\le
 C\log\left(2+\frac r{1+|x-y|_\infty}\right)=:C K(x,y).
$$
于是 (3) 给出
$$
 \boxed{\qquad \sum_{y\in B_r} b_y a_y
   \le C W\max_{x\in B_r}\sum_{y\in B_r} K(x,y)b_y .\qquad}            \tag{4}
$$
取 $b$ 为单点指示得 $a_*\le C L W$。又 $\max_x\sum_y K(x,y)^3\le C r^2$，因为在半径 $2^{-j}r$ 的二倍壳上只需对 $C r^2 2^{-2j}(1+j)^3$ 求和，中心贡献为 $O(L^3)$。取 $b_y=a_y^2$ 并用 Hölder 得
$$
 P_3\le C W r^{2/3} P_3^{2/3},\qquad
 \boxed{\quad P_3\le C r^2 W^3.\quad}                                \tag{5}
$$
同理对每个固定 $1\le p<\infty$ 有 $P_p\le C_p r^2 W^p$。

## 普通桥上的位置权

对任意非负截面函数 $f$，有[任意终点估计](profile.md)的如下变体，
$$
 \boxed{\quad
 \min_{i\in B_r}\sum_y G((0,i),(0,y)) f_y
 \le C\left(\sum_y f_y a_y\right)(a_*+L P_3) .
 \quad}                                                              \tag{6}
$$
这里 $P_3$ 代替了 $a_* P_2$。取有限自由长柱，在 $u=(-N,x_0)$、$v=(N,x_0)$ 间运行[共同前段 (3)](passage.md)的零场桥。令 $z_n=(-k_n,x_n)$ 为第 $n$ 次到达位置，$p^n$ 为尚未取新标记的参数，$\tau$ 为首达零层，$i=x_\tau$。对 $n\le\tau$，记
$$
 U_v(p,z)=p_v G_p(z,v),\qquad U_f(p,z)=\sum_y f_y p_{(0,y)}G_p(z,(0,y)).
$$
在 $n<\tau$ 时两个递推都无立即停止项，故比值 $U_f/U_v$ 到 $\tau$ 为止是非负鞅，见[桥上改换终点](visit.md)。先定 $r$，取 $N$ 充分大、再取柱长充分大，初值至多
$C e^{mN}(\sum_y f_y a_y)/a_{x_0}$，由两个首投影直接得到。对每个 $k\ge0$、每个 $x$ 和全部削弱记录，由增边至无限柱有
$$
 U_v(p,(-k,x))\le G((-k,x),(N,x_0))
 \le 2 e^{-m(N+k)}a_{x_0} a_x .
$$
末步一致性只需固定 $r$ 时截面有限、$a_x$ 全正，以及所有时间差 $N+k\ge N$。因此由鞅最大不等式，概率至少 $7/8$ 的记录同时满足
$$
 U_f(p^n,z_n)\le C a_{x_n}\sum_y f_y a_y\qquad(0\le n\le\tau).
$$

按[长柱访问估计 (4)–(5)](passage.md)，对
$b_k=e^{-mk/2}/(1+k)$，有
$$
 \limsup_{N\to\infty}\limsup_{\Lambda\uparrow\mathbb Z\times B_r}
 \mathbb E_{uv}\sum_{n<\tau} b_{k_n}a_{x_n}
 \le C \sum_{k\ge1} b_k\sum_x a_x^3\le C L P_3.
$$
事实上每点访问数的期望由 $C G(u,z)G(z,v)/G(u,v)$ 控制，固定 $k,x$ 时此比值趋于 $a_x^2$，另一个 $a_x$ 来自本次位置权。固定 $r$ 时比值一致有界，故可用可和权取极限。最后用[虚角平摊](landing.md)给出的 $m\ge c/r^2$。由同一长柱估计，距零层 $k$ 的点到任一零层点的点积至多 $C b_k$。

取同时满足鞅界与上述位置权和常数倍上界的记录，后者用 Markov 不等式。因零层直到首达时尚未削弱，以 $i$ 为起点的原始加权行和沿记录使用[单点删减 (3)](deletion.md)望远镜，至多为
$$
 U_f(p^\tau,z_\tau)+C\sum_{n<\tau} b_{k_n} U_f(p^n,z_n).
$$
代入上述两式，再用固定截面时初始各行的同时收敛，得到 (6)。

## 合并

在 (6) 取 $f=\mathbf1_{\partial B_r}$，由 (2)、(4)、(5) 得
$$
 1\le C r W(a_*+L P_3)\le C r L W^2+C r^3 L W^4 .
$$
这给出 (1) 的 $W$ 下界。四条边由对称性有同样的和，故每条边的和至少 $W/4$。Cauchy–Schwarz 得 $S_F\ge W^2/[16(8r+1)]$。由[一段接缝 (1)](ribbon.md)及 $m\ge c/r^2$，
$$
 m_r-m_{3r}\ge \frac{c S_F}{r L(1+\log_+(1/(r m)))}
 \ge \frac{c'}{r^{7/2}L^{5/2}}.
$$
临界性用于 (2) 的出盒判据和自由态红外界。这里只比较两个截面下的一荷能量，不能把尺度差当作同一截面的相邻荷曲率。
