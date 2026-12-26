# 反号平顶上的一列真基态近似

**研究推导，待复核。** 固定原齐次 GG 的[物理参数和单位](../match/plane.md)。每个观察长度 $R>0$ 先固定有限真实质量增量 $t_R$，逐层取无偏热力学极限，去格距后取可微点或任一指定单侧真空。以下使用[实质量点场及真流](../lattice/fullmass.md)、[全部扇区的强局域性](../lattice/wedgeall.md)及[局部荷生成元](../lattice/ward.md)。特别依赖一般质量上的直管比较。没有对原真空加常源再要求其有同样的单极核。

以 $R$ 为时空单位，写
$$
  D_R=R H,\qquad Q_R(f)=Q(f(\cdot/R)),\qquad
  g_R(u)=R^3 G(t_R,u e_0/R).
$$
$Q$ 是法向真磁通 $*F/(2\pi)$ 的时间零生成元，计入所有整数荷点词扇区。内部旋转 $\gamma_\theta$ 由总磁荷 $\boldsymbol Q$ 实现，升荷 $b$ 的元乘 $e^{ib\theta}$。$\alpha_{\tau,y}$ 是由 $D_R$ 和同尺度空间动量实施的平移。定义
$$
         \alpha^\mu_\tau=\alpha_{\tau,0}\gamma_{-\mu\tau}.
$$
不预设 $D_R-\mu\boldsymbol Q$ 在该直和上有下界。

## 大面积的上下界

空间取 $\mathbb R^2$，$f_W(x)=f(x/W)$，$f\in C^\infty_c(\mathbb R^2;\mathbb R)$。置
$$
          K_{R,W}=D_R-Q_R(f_W),\qquad
          p_{R,W}(f)=-W^{-2}\inf\operatorname{spec}K_{R,W}.
$$
$K_{R,W}$ 在 $\operatorname{Dom}D_R$ 自伴下有界。事实上[时间零场的界 (3)](../lattice/form.md#任意有限能量向量)给 $Q_R(f_W)$ 关于 $D_R$ 的无穷小相对界。每个 $R,W$ 的相对界中的常数可依赖于二者。[宏观能量上界 (1)](../match/plane.md#结论)给
$$
       \limsup_{W\to\infty} p_{R,W}(f)\le\int g_R(f(x))\,dx .
                                                                    \tag{1}
$$
若 $f$ 在一张直线上反射变号，则
$$
       \boxed{\qquad
          \lim_{W\to\infty}p_{R,W}(f)=\int g_R(f(x))\,dx .
              \qquad}                                               \tag{2}
$$
即使 $g_R$ 的零区有正宽度，(2) 仍成立。两式先固定 $R$，不声称误差关于 $R$ 一致。

为证 (2) 回到物理单位，以 $f/R$ 为源，空间宽度 $RW$。对任意 $\varepsilon>0$，在反射面的一侧逐点优化并光滑逼近，在另一侧取反号，得实光滑紧支 $b$ 使
$$
   \int b=0,\qquad
   \int\{(f/R)b-A(t_R,b e_0)\}\ge\int G(t_R,(f/R)e_0)-\varepsilon .
$$
可先取有限个常值候选，界面在任意薄邻域内磨光。因为密度代价有限连续且偶，误差可任意小。于是[真空静态增压的下界及时间零变分](../match/plane.md#没有平台时的反向)的证明原样给出 (2)。确切地，按 $\operatorname{div}B=b$ 取光滑紧支二维 $B$，在长 $S$ 的闭场实验中取 $(\xi b,-\xi' B)$，$\xi$ 在 $[0,S]$ 等于一，两端各宽一。由[三向长波下界](../current/large.md#结论)及真空长板变分，先送 $W$ 后送 $S$ 得 (2) 下界，物理每面积能量还要乘 $R^3$。原论证只在构造零积分 $b$ 时用到无平台，此处反号已经使积分为零。

## 将正平顶的近基态移到原点

固定光滑紧支 $\varphi$，对上述反射变号，$|\varphi|\le1$，在开集 $U$ 内等于一。固定 $0\le \rho\in C_c^\infty(U)$，$\int\rho=1$。取 $f=\mu\varphi$。选一个单位向量 $\psi_{R,W}$，落在 $K_{R,W}$ 的谱底以上 $[0,\eta_W]$ 的带内，$\eta_W\downarrow0$，且有确定的整数荷。这总可行，因为所有总荷投影都约化 $K_{R,W}$。在原局部算子上定义正规态
$$
  \omega_{R,W}(A)
     =\int W^{-2}\rho(y/W)
          (\psi_{R,W},\alpha_{0,y}(A)\psi_{R,W})\,d^2 y.
                                                                    \tag{3}
$$
它对内部旋转不变。对任意固定空间平移 $a$，态与平移态之差的范数为 $O_\rho(|a|/W)$。另有
$$
   \limsup_{W\to\infty}
       W^{-2}(\psi_{R,W},D_R\psi_{R,W})
                     \le\int (g_R(2 f)-2g_R(f)).
                                                                    \tag{4}
$$
确实 $D_R=2(D_R-Q_R(f_W))-(D_R-Q_R(2f_W))$，应用 (2) 即得。特别若 $g_R$ 在紧段上一致有界，(4) 的右方对 $\mu$ 的紧段一致有界。

对任意固定的有界时空开集 $O$ 以及 $A\in\mathfrak F_R(O)$，令 $A_y=\alpha_{0,y}(A)$。在 $y/W\in\operatorname{supp}\rho$ 及 $|\tau|<cW$，$W$ 足够大时，
$$
          \operatorname{Ad} e^{i\tau K_{R,W}}(A_y)
                       =\alpha^\mu_\tau(A_y) .                       \tag{5}
$$
$c>0$ 只需充分小于 $\operatorname{dist}(\operatorname{supp}\rho,U^c)$。确实，[局部荷实现 (2)](../lattice/ward.md#结论)先对窄时间窗给共轭，按实质量全轴的同一实时间域和类空交换使用。热场和流取荷零，场词取各荷之和，共轭相应图投影及极部分也成立，再取强闭包。将时间核缩成近似单位，$Q_R(f_W)$ 在 $\operatorname{Dom}D_R^{1/2}$ 上由时间平均强逼近，因时间移位在此域强连续且时间零流有上述相对界。该域是时间零流的核心，可由[时间零酉的能量界](../lattice/form.md#通量窗的平方分割)说明如下。

由该处时间零酉二阶共轭差商，在 $\operatorname{Dom}D_R^{1/2}$ 中，$e^{isQ_R(f_W)}$ 保持此域且对 $s$ 的紧段有共同界。用紧支光滑函数平均该群，积分算子把 Hilbert 空间有界地映入这枚荷的图域，又保持能量型域。后一项可先取有限 Riemann 和，按能量下半连续传递。先以这样的平滑在荷的图域逼近恒等，再在平滑前的 Hilbert 范数逼近，即得核心。于是窄窗的生成元强预解收敛，局部共轭传给时间零酉。将 $e^{i\tau K_{R,W}}$ 作时间演化和时间零酉的 Trotter 乘积，所有中间移位仍受平顶覆盖，逐步共轭即得 (5)。

故对 $|\tau|$ 的任意固定紧段，
$$
 \left|\omega_{R,W}(\alpha^\mu_\tau(A))-\omega_{R,W}(A)\right|
                    \le 2|\tau|\eta_W\|A\| .
$$
对 $A^*\alpha^\mu_\tau(A)$ 的期望，误差至多 $|\tau|\eta_W\|A\|^2$ 即可使它等于正频率测度的 Fourier 变换，约定相位为 $e^{i\tau E}$。取 (3) 中 $A_y\psi_{R,W}$ 关于 $K_{R,W}-\inf\operatorname{spec}K_{R,W}$ 的平均谱测度即可。这里的估计与 $A$ 的细节无关，只用共同定位和范数。

## 一次法向读数

设 $g_R$ 在 $\mu$ 可微。对任一实光滑紧支时空测试 $h$，记
$$
     X_R(h)=\int\alpha_{\tau,0}\big(Q_R(h(\tau,\cdot))\big)\,d\tau .
$$
算子先按[实时间流的能带表示](../lattice/real.md#从空板撤去到有限能带)定义，能量型域中的读数与此积分一致。则
$$
 \boxed{\qquad
       \lim_{W\to\infty}\omega_{R,W}(X_R(h))
              = g_R'(\mu)\int h(\tau,x)\,d\tau d^2x .
       \qquad}                                                      \tag{6}
$$
确实，在 (1) 中以 $f+\lambda\rho$ 试探 $\psi_{R,W}$，在 $f$ 本身使用 (2)。左右差商及 $\operatorname{supp}\rho\subset U$ 给
$$
    \lim_{W\to\infty} W^{-2}(\psi_{R,W},Q_R(\rho_W)\psi_{R,W})
                                  =g_R'(\mu).
$$
$\rho_W(x)=\rho(x/W)$。若不可微，上、下极限只夹在左右导数之间。

将 (3) 中的位置平均移到被测窗。它给
$$
    W^{-2}\int\rho((x-v)/W)h(\tau,v)\,d^2v
          =W^{-2}\rho_W(x)\int h(\tau,v)\,d^2v+O_h(W^{-3})
$$
在 $O_h(W^2)$ 面积内，空间一阶导数的误差多一份 $W^{-1}$。故[时间零界 (3)](../lattice/form.md#任意有限能量向量)与 (4) 给其期望误差 $O_{R,h}(W^{-1})$。在 $W^{-2}Q_R(\rho_W)$ 的时间移位中，(5) 仍成立，因为这枚窗到平顶外保留 $W$ 阶距离。严格地，可先对置于各内盒的有界流酉用 (5)，有限分片的流和式也可直接对其指数作 Trotter 逼近，再缩到时间零。对时间零期望比较 $e^{-i\tau K_{R,W}}\psi_{R,W}$ 与 $\psi_{R,W}$ 乘谱底相位，两者相差 $O(|\tau|\eta_W)$。两者经 $W^{-2}Q_R(\rho_W)$ 作用后范数均为 $O_R(1)$，因为 (4) 对带内所有单位向量一致。故期望误差为 $O_{R,h}(\eta_W)$。对时间积分即得 (6)。

本页能使大面积误差在每份 $R$ 上任意小。按观察长度再取极限时，须另外排除无界局部读数的一阶矩集中到尾部。
