# 全尺度二荷排斥与显式的一荷尺度差

取三维最近邻铁磁 XY 在 $\beta=\beta_\chi$，零场，$B_R=[-4R,4R]^2\cap\mathbb Z^2$，侧壁自由。能量均用[主文](proof.md)的原格点传递核。存在与半径无关的 $c,C>0$，对每个整数 $R\ge1$，
$$
 \boxed{\displaystyle
 E_2(R)-2E_1(R)\ge c(2R)^{-C}.}                                         \tag{1}
$$
因能量在整数荷上凸，这也给出
$$
 E_q(R)\ge |q| E_1(R)+c(|q|-1)(2R)^{-C}\qquad(|q|\ge2).                  \tag{2}
$$
这里直接给自由侧壁的**相邻两次增量之差**。仅对能量本身使用周期柱下界，不能作此相减。[两末段估计](landing.md)对同一差只给 $\exp[-C\log^2(2R)]$ 型下界。

写 $m(r)=E_1(r)$。先将[镜像柱](split.md)的一荷降幅显式化，
$$
 \boxed{\displaystyle
 m(r)-m(3r)\ge \frac{c}{r^{21/2}\log^2(2r)} .}                            \tag{3}
$$
(1) 也可直接从该文的非显式版本推出。

## 最近一面的总振幅

在半径 $r$ 的无限自由柱内记一荷振幅为 $a_x=\langle\psi_1,z_x\psi_0\rangle$，$x$ 为最大点，$a_*=a_x$。由[距离权 (3) 之后的估计](profile.md)，
$$
 a_*^4\ge c r^{-7/2}/\log(2r).                                         \tag{4}
$$
令 $d$ 为 $x$ 到最近一面侧壁的距离，记这面在单层的边界线为 $F$。若 $d>0$，可在 $(0,x)$ 放下 $Q_d$，其一个面落在 $\mathbb Z\times F$。由[临界首次越界判据](../infrared/scale.md)及六面对称，在该面的点积之和至少为常数。实际上
$$
 1\le(\beta_\chi/2)
   \sum_{u\in Q_d,v\notin Q_d,\,u\sim v}G_{Q_d}(0,u),
$$
各面上的点按每个出界方向分别计数。由时间反射，只取该面时间 $-d\le t\le0$ 仍有固定下界。增边到无限自由柱后，对每个这样的点 $(t,w)$，由[零荷三角乘积](../infrared/charged.md)，
$$
 G((t,w),(n,x))\ge
 G((t,w),(0,x))\,G((0,x),(n,x)).
$$
固定 $r$ 送 $n\to\infty$ 取一荷首投影，得 $e^{t m(r)}a_w\ge G((t,w),(0,x))a_*$。所取时间的符号使左侧至多为 $a_w$。故
$$
 \sum_{w\in F} a_w\ge c a_* /(d+1),\qquad
 S_F:=\sum_{w\in F} a_w^2\ge c a_*^2/r^3 .                              \tag{5}
$$
$d=0$ 直接取 $x$。第二式用 $|F|=8r+1$ 和 Cauchy–Schwarz。这里无需指定某一个壁点，也无需角点的二点下界。

## 整面弱连接的中性代价

如[镜像柱 (3)](split.md)排列两个镜像方柱，在每层对每个 $w\in F$ 同时接通镜像对应边 $ww'$，强度 $\epsilon\in[0,\beta_\chi]$。记连接后的首值为 $\Lambda_j(\epsilon)$，单柱首值为 $\lambda_j$。取
$\Phi=(\psi_1\otimes\psi_0+\psi_0\otimes\psi_1)/\sqrt2$。连接的层乘子是
$\exp[(\epsilon/2)\sum_{w\in F}\cos(\omega_w-\omega_{w'})]$。在 Rayleigh 商两侧的 Fourier 展开中只保留总阶数零、一，其余项均非负，得
$$
 \Lambda_1(\epsilon)\ge\lambda_0\lambda_1(1+\epsilon S_F/2).
$$
中性项满足
$$
 \log[\Lambda_0(\epsilon)/\lambda_0^2]\le C\epsilon^2 r\log(2r).           \tag{6}
$$
为证此式，先在有限长自由柱对连接强度 $\eta$ 求导。考察一条连接边 $(t,w)(t,w')$ 的点积，对第一份柱用[软 Simon 估计 (6)](../sector/fold.md)的硬截断，得上界
$$
 \frac{\eta}{2}\sum_{l,\,y\in F}
 G_{\rm 单}((t,w),(l,y))
 G_{\rm 双,\eta}((l,y'),(t,w')) .
$$
首因子在去掉全部连接边的单柱，次因子在当前双柱。两图均可嵌入原临界全格，每个因子至多为 $C/(1+|l-t|+|y-w|)$，由[自由态红外界](../infrared/scale.md)。先对时间差求平方倒数和，再沿 $F$ 求和，得到 $C\eta\log(2r)$。各层至多 $8r+1$ 条边，端层半权只会减小上界。积分、除以长度，送长度到无穷即得 (6)。

取 $\epsilon=c_0 S_F/[r\log(2r)]$。因 $S_F\le 8r+1$，可使 $\epsilon\le\beta_\chi$。还需保证 $\epsilon S_F\le1$。事实上在单层有
$$
 S_F\le \max_{w\in F}\sum_{y\in F}G((0,w),(0,y))\le C\log(2r).
$$
第一式因为同层 Gram 矩阵在半正定序下支配 $a|_F (a|_F)^{\mathsf T}$，第二式用红外界。故固定充分小的 $c_0$ 即可。由 (6) 和一荷的线性增益，
$$
 m(r)-\log[\Lambda_0(\epsilon)/\Lambda_1(\epsilon)]
 \ge c S_F^2/[r\log(2r)] .
$$
双柱横向尺寸为 $2(8r+1)$ 乘 $8r+1$，可放入 $B_{3r}$。增边至后者后，一荷能隙只会下降。代入 (4)、(5) 得 (3)。

## 对第一处曲率消去尺度假设

取 $s=\lfloor R/3\rfloor$，令 $R$ 足够大。由 (3) 及区域单调性，
$$
 m(s)-m(R)\ge 2R^{-12}.
$$
若 $\gamma_1=E_2-2E_1\ge R^{-12}$ 已足够。否则 $d_1,d_2$ 都小于 $m(s)-R^{-12}$。此时直接使用[子区域越出估计 (3) 及三角链](escape.md)，取该文的 $s$ 为此处的 $\lfloor R/3\rfloor$。具体地，$B_s$ 足以容纳每个最大模半径 $R$ 的角区与 $B_R$ 的交，因 $8s+1\ge R+1$。因此任一完全局限于该角区的子域都有 $m_D-d_j\ge R^{-12}$，$j=1,2$。该文从 $O_{xy}\ge1/|B_R|$ 的两点走出角区，按三角式只累加路径长度，再用同层接回和分隔取样得到 $\gamma_1\ge R^{-C} \min(1,2m(R))$。由 $m(R)\ge c/R^2$ 得 (1)。有限个剩余半径用[有限图严格荷凸性](../embedding/charge.md)统一。

临界性用于最近面的总振幅、红外界、[有限自由盒的响应](slide.md)及角区外的多项式接回。没有在有序相断言 (3)。对于 $q>1$，$\gamma_q$ 很小不能保证 $d_{q+1}$ 接近 $m(R)$，故本证明只在第一处消去了尺度假设。式 (2) 的附加项仍是线性量，尚未控制固定大荷的 $R E_q(R)/q$。
