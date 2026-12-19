# 自由盒的中心二点差与两个自由端配分

三维零场最近邻铁磁 XY 模型，$\beta=\beta_\chi$，全格取自由极限。这里证明一个仅以**未钉扎的自由端**为输入的两尺度比较。主要工具是对任意有限铁磁 XY 图成立的中心二次型双侧指数矩界 (3)。它允许比较两个长度不等的自由柱而不付出配分函数比的指数代价。

令 $Q_r=[-r,r]^3\cap\mathbb Z^3$，点积二点函数记作 $G_D$，全格自由极限记作 $G_\infty(x)$。对任一矩形自由横截面 $B$，用原一步传递核 $K$，两端的层内相互作用各计半权。记 $P=K/\|K\|$、$b=\exp(U/2)$，$U$ 为一层的横向 Gibbs 指数，$\psi$ 为正单位首向量。写
$$
 Z_l=\langle b,P^l b\rangle,\qquad
 q_l(B)=\log\frac{Z_l}{\langle b,\psi\rangle^2}.
$$
两端普通积分，侧壁自由。这里 $q_l(B)$ 是中性配分的对数余量，与电荷无关。令
$$
 D_r=1+\max_{B\subset[-4r,4r]^2}q_{\lfloor r/4\rfloor}(B),\qquad
 A_r=\sum_{j\ge0}2^{-j}\sqrt{(1+j)D_{2^jr}}\quad (r\ge 8),
$$
最大值只遍历非空格点矩形。由[自由柱端部对数配分与无对数估计](../ising-ii/center.md)有 $D_r\le C r$，所以 $A_r\le C\sqrt r$。

对 $1\le d\le r/16$ 和 $|x|_\infty\le d$，有
$$
 \boxed{\quad
 0\le G_\infty(x)-G_{Q_r}(0,x)
 \le C\left[\frac{A_r\sqrt{\log(2r)}}r
               +\frac{d A_r^2}{r^2}\right].
 \quad}                                                           \tag{1}
$$
特别是固定距离的误差为 $O(\sqrt{\log(2r)/r})$。写 $Y_r=\sum_{y\in Q_r,\ y_1=0}G_{Q_{C_0r}}(0,y)$，其中 $C_0$ 为充分大的绝对整数。对任意整数 $k\ge r$，$H=kG_\infty(ke_1)$，有
$$
 \boxed{\qquad
 Y_r\ge \frac{c H^2 r}{A_r\sqrt{\log(2r)}} .
 \qquad}                                                         \tag{2}
$$
若额外有 $D_j\le C j^\alpha$，$0\le\alpha<2/3$，则 (2) 给出 $Y_r\ge c H^2 r^{1-\alpha/2}/\sqrt{\log(2r)}$。这项自由端假设尚未证明。在 $H$ 有正常数下界时，所需的只是 $A_r=o(r^{1/3}/\sqrt{\log(2r)})$ 就能改善[软截断下界](scale.md)的 $r^{2/3}$。与[多窗比较](window.md)不同，(2) 没有用固定角端面的扭转曲率作为代价。一般只能由固定端量上界自由端配分，不能在两者间直接等量代换。

## 中心二次型的双侧控制

本节只需有限零场铁磁 XY 图。记 $G_{ij}=\langle\cos(\theta_i-\theta_j)\rangle$。对任意实对称矩阵 $C$ 令
$$
 F=\sum_{ij} C_{ij}\cos(\theta_i-\theta_j),\qquad
 B=(|C_{ij}|)_{ij},\qquad L=G^{1/2} B G^{1/2}.
$$
绝对值逐元取。则对 $|t|\,\|L\|<1$，
$$
 \boxed{\quad
 \log\langle e^{t(F-\langle F\rangle)}\rangle
 \le -\log\det(I-t^2 L^2)
 \le \frac{t^2\operatorname{Tr}L^2}{1-t^2\|L\|^2}.
 \quad}                                                           \tag{3}
$$

关键是可以把角差正弦的乘积换成角和余弦。取任意有限的普通边列表和标记点对列表 $\mathcal E$、$\mathcal M$，可有重复，按位置区分副本。设 $\nabla_{ij}\varphi=\varphi_i-\varphi_j$。积 Haar 概率下
$$
 \left|\int\prod_{ij\in\mathcal E}\cos(\nabla_{ij}\varphi)
            \prod_{ij\in\mathcal M}\sin(\nabla_{ij}\varphi)\,d\varphi\right|
 \le\int\prod_{ij\in\mathcal E}\cos(\nabla_{ij}\varphi)
            \prod_{ij\in\mathcal M}\cos(\varphi_i+\varphi_j)\,d\varphi .       \tag{4}
$$
标记自环使左边为零，右边的 Fourier 系数全非负。其余情形将每根半边标上指数展开中的正负号。左式每边两端异号，右式的标记边两端同号。积分仅保留每点正负数相等的项。再在每点均匀配对正负口，若度为 $2m$，指定配对付 $1/m!$，其余公因子为每边 $1/2$。奇度点使两侧都为零。

固定不带正负号的局部配对后，边组成一些闭圈。左边每圈有两种合法符号，互为全反号。正弦因子还带一个模一的系数，当整圈反号时它乘以 $(-1)^{\#\text{圈上标记}}$。故某圈含奇数个标记时左边贡献为零。若所有圈标记数偶，右边每圈也有两种符号，因为绕圈时在每个配对处反号，在每条普通边上反号，在标记边上不反号。右边无相消，即得 (4)。

对独立同分布的 $\theta,\theta'$ 令 $\theta=\varphi+\eta$，$\theta'=\varphi-\eta$，这个环面满射保持积 Haar 概率。设 $F'=F(\theta')$，$V(\theta)=\sum B_{ij}\cos(\theta_i+\theta_j)$。联合 Gibbs 指数为 $\sum 2J_{ij}\cos(\nabla_{ij}\varphi)\cos(\nabla_{ij}\eta)$，这里逐普通无向边求和。又有
$$
 F-F'=-2\sum C_{ij}\sin(\nabla_{ij}\varphi)\sin(\nabla_{ij}\eta),\qquad
 V(\theta)+V(\theta')=2\sum B_{ij}\cos(\varphi_i+\varphi_j)\cos(\eta_i+\eta_j).
$$
展开联合 Gibbs 权与 $e^{t(F-F')}$。每项角积分恰为 (4) 左边积分的平方。系数取绝对值，再用 (4) 的平方，得到
$$
 \langle e^{t(F-\langle F\rangle)}\rangle
 \le\langle e^{t(F-F')}\rangle
 \le\langle e^{|t|V(\theta)}\rangle^2,
$$
第一步是 Jensen。有限图上这些级数绝对收敛。

写 $z_i=e^{\mathrm i\theta_i}$。在 $V$ 的每一项，两个因子同为 $z$ 或同为 $\bar z$，系数均非负。按[复 Wick 比较](../loop/overlap.md)，可把任意阶的这种乘积矩上界为有协方差 $G$ 的圆对称复高斯矩。也可直接用[逐腿部分配对 (2)](mask.md)的零场形式逐次移除一条正腿和一条负腿，荷不平衡的矩为零。代入独立实标准高斯 $X,Y$ 组成的 $G^{1/2}(X+\mathrm iY)/\sqrt2$，$V$ 变为 $(X^{\mathsf T}LX-Y^{\mathsf T}LY)/2$。高斯积分的平方给出 (3)。比较两个独立副本后，右端行列式没有一次项。

## 一次偏心比较

以下回到三维临界温度。把长度写为 $l+d_0+m$，两次插入在时间 $0,d_0$，区间为 $[-l,d_0+m]$。$0\le d_0\le d\le r/16$，$r/2-1\le l,m\le 3r$，横截面是 $[-4r,4r]^2$ 内矩形。取 $r$ 充分大，$l,m$ 可取任何满足该条件的整数。记 $\nu_{l,m}$ 是柱上自旋律。令 $F$ 为
$$
 F=|S|^{-1}\sum_{z\in S}
       \cos(\theta_{0,z}-\theta_{d_0,z+v}),
 \qquad |S|\ge c r^2,
$$
其中 $S$ 及 $S+v$ 在截面内。记 $g(l,m)=\nu_{l,m}(F)$。

置 $a=l+d_0$，参考柱取 $m=a$。在保留截至时间 $d_0$ 的记录后，两律的密度比为
$$
 \frac{d\nu_{l,m}}{d\nu_{l,a}}
 = \frac{u_m(\omega)}{u_a(\omega)\langle u_m,u_a\rangle},
 \qquad u_j=P^j b/\sqrt{Z_{2j}},
$$
其中 $\omega$ 是时间 $d_0$ 的一层，参考边缘为 $u_a^2\,d\omega$。这是把右侧积分后直接相除。故密度比在参考律下的二阶矩是
$$
 \langle u_m,u_a\rangle^{-2}=\exp \mathcal C(a,m),\qquad
 \mathcal C(a,m)=q_{2a}+q_{2m}-2q_{a+m}.
$$
下文省去共同的 $B$。相对熵由 Jensen 至多为 $\mathcal C(a,m)$。

暂时用 $B$ 表示 (3) 的绝对值权矩阵。对 $F$ 取 (3) 的对称权矩阵，其非零条目至多 $C/r^2$，每行、列至多两项，可只限制于这两层。参考柱点积由增边与[临界自由态红外界](../infrared/scale.md)至多为 $C/(1+|x-y|_\infty)$。于是
$$
 \|G\|\le C r,\qquad
 \|G\|_{\rm HS}^2\le C r^2\log(2r),\qquad
 \|L\|\le C/r,\quad \operatorname{Tr}L^2\le C\log(2r)/r^2.
$$
末式由 $\operatorname{Tr}(GBGB)\le\|GB\|_{\rm HS}^2$。用正负两个方向的熵不等式，对 $0<t\le c r$，
$$
 |g(l,m)-g(l,a)|\le \mathcal C(a,m)/t+C t\log(2r)/r^2 .
$$
优化后得到
$$
 |g(l,m)-g(l,a)|
 \le\frac C r\big[\sqrt{\mathcal C(a,m)\log(2r)}+\mathcal C(a,m)\big].                 \tag{5}
$$
若 $\mathcal C(a,m)=0$ 则由密度比公式直接相等。交换时间方向得到同样的左端比较。这里必须能取两个符号，因为参考柱可能比待比较柱更长。

## 成组移动两端

从 $l=m=\lfloor r/2\rfloor$ 开始，把两端距离同时以 $d$ 为步长加到 $3r$，末步允许缩短。每步从 $(n,n)$ 到 $(n+h,n+h)$，$1\le h\le d$，中间经过 $(n,n+h)$。在第一段用同一个 $a=n+d_0$ 作两次 (5)，第二段反向用 $a=n+h+d_0$ 作两次。所用 $\mathcal C(a,m)$ 的两个参数均在 $[n,n+2d]$。

$q_j$ 为非负递减凸序列，这是正传递谱矩的对数凸性以及首投影下界。写 $\delta_j=q_j-2q_{j+1}+q_{j+2}\ge0$。则
$$
 \mathcal C(a,m)\le 2d\sum_{j=2n}^{2n+4d}\delta_j.
$$
事实上等距三点二阶差分可按三角形系数分解，系数峰值为 $|a-m|$。各步的区间重叠次数有绝对上界，故全部比较的 $\mathcal C(a,m)$ 之和至多
$$
 C d\sum_{j\ge2\lfloor r/2\rfloor}\delta_j
 \le C d D_r/r .
$$
末步用凸性将相邻斜率压到从 $\lfloor r/4\rfloor$ 起的平均斜率。总共 $O(r/d)$ 次比较，所以各平方根之和至多 $C\sqrt{D_r}$。代入 (5) 得
$$
 0\le g(3r,3r)-g(\lfloor r/2\rfloor,\lfloor r/2\rfloor)
 \le C\left[\frac{\sqrt{D_r\log(2r)}}r +\frac{dD_r}{r^2}\right].          \tag{6}
$$

## 从一个方向到整盒

由对称性可设 $x_i\ge0$。从 $Q_{2r}$ 起，依次将三个方向的区间改为 $[-\lfloor r/2\rfloor,x_i+\lfloor r/2\rfloor]$。每次改动均把另两方向区间各向两端扩大 $2\lfloor r/32\rfloor$。三步后的盒包含于 $Q_r$，全程各向区间都在 $[-4r,4r]$。

在第 $i$ 步用 (6)，$d_0=x_i$，$v$ 为 $x$ 的其余两个坐标。取 $S=[-\lfloor r/32\rfloor,\lfloor r/32\rfloor]^2$，横截面取该步开始时的横向矩形各向两端扩大 $\lfloor r/32\rfloor$。把该步原盒作任意 $z\in S$ 的横向平移，平移后的盒都在 (6) 的大柱内。原盒在第 $i$ 方向的半径至多 $2r+4\lfloor r/32\rfloor$，没有超过 $3r$。由增边，原盒二点至多为这个大柱的平移平均。小柱中每个平移读数在移回 $-z$ 后，所在的盒都在该步改动后的盒内。因此其平均至多为改动后的二点。三次 (6) 相加得
$$
 0\le G_{Q_{2r}}(0,x)-G_{Q_r}(0,x)
 \le C\left[\frac{\sqrt{D_r\log(2r)}}r +\frac{dD_r}{r^2}\right].
$$
固定 $x$，以 $2^jr$ 逐次代替 $r$ 后求和。按开头定义
$$
 A_r=\sum_{j\ge0} 2^{-j}\sqrt{(1+j)D_{2^jr}}.
$$
依此定义仍有 $A_r\le C\sqrt r$，且 $\sum 4^{-j}D_{2^jr}\le A_r^2$。由自由穷竭得 (1)。

最后由[全格滑动红外比较](../infrared/scale.md)，$H\le C$，且 $X_d^\infty=\sum_{y\in Q_d}G_\infty(y)\ge c H d^2$。按[有限图反射比较](slide.md)，把第一坐标压回零可得 $\sum_{y\in Q_d}G_{Q_r}(0,y)\le C d Y_r$。故
$$
 c H\le C Y_r/d+C d A_r\sqrt{\log(2r)}/r+C d^2 A_r^2/r^2 .
$$
取 $d=\lfloor c_1 H r/(A_r\sqrt{\log(2r)})\rfloor$，$c_1$ 足够小，吸收后两项即得 (2)。若取整前小于二，直接用 $Y_r\ge1$ 和 $H\le C$。有限个小尺度统一扩大常数即可。本证明先在固定有限图做角积分，再比较实际整数柱长，最后作自由穷竭。临界性用于红外界和滑动比较，一般有序相没有这些输入。
