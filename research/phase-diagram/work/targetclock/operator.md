# 截去极小的一访质量与三分量的真实调温

**研究推导，待复核。** 用[有序三访](ramsey.md)的两根等强最强空轴，$v\ge0$。置
$$
          M_{xy}=\int T(v)\,d\mu_{xy},\qquad
          V=\operatorname{diag}v,\quad H=\sum_i q_i v_i,\quad
          B_f=f^{\mathsf T}M f,\qquad E_f=\|\sqrt V M f\|_2^2 .
$$
所有窗非负。用 $K_p(x,y)=\int T(v)^p\,d\mu_{xy}$，在两个非负窗上按双线性读取。没有断言 $M$ 为半正定矩阵。

## 两个不同的外窗

对任意 $0<\epsilon\le1/2$ 有
$$
 \boxed{\quad
     K_3(f,f)\le L_\epsilon(E_f+\epsilon H^2 B_f),\qquad
             L_\epsilon=C e^{C\sqrt{\log(1/\epsilon)}} .
       \quad}                                                       \tag{1}
$$
这里 $C$ 绝对。特别可用 $\epsilon=\min(1/2,E_f/(H^2 B_f))$，把[同窗估计 (1)](ramsey.md#结论)里的分档比换成 $2+H^2 B_f/E_f$，允许极小的单点一访。零项可直接略去。

先用同窗。保留 $r_a^2\ge\epsilon q_a B_f/H$ 的点，$r_a^2=A_a(f,f)$。删掉部分的计时三次矩至多 $H^2$ 乘一次矩，即 $\epsilon H^2 B_f$，因为 $T_i\le q_i$。两部分立方后加总只付四倍。对保留部分沿[分档证明](ramsey.md#只数相邻两段同档的标记)，首档取原 $E_f,B_f$ 定的上端与 $\sqrt\epsilon H/B_f$ 之较大者，故首档的费用至多 $C(E_f+\epsilon H^2B_f)$。同时
$$
       d_{ab}\le \sqrt{q_a q_b},\qquad
       d_{ab}/(r_a r_b)\le H/(\epsilon B_f).
$$
故其上只需处理倍率 $\epsilon^{-3/2}$，同一计数得 (1)。

异窗时对 (1) 中的 $B$ 另取上界，因非负矩阵的交项可能较大。具体而言，(1) 中若改用任意非负的次可加齐次泛函 $U_f$ 满足 $B_f\le U_f^2$，则对 $tf+t^{-1}g$ 取 (1)，$E^{1/2}$ 也是次可加齐次的，故优化 $t>0$ 得
$$
       K_3(f,g)\le L_\epsilon
           (\sqrt{E_f}+\sqrt\epsilon H U_f)
           (\sqrt{E_g}+\sqrt\epsilon H U_g).                         \tag{2}
$$

## 一访算子的变化

以下只取 $N=3$ 的零场各向同性，原键非负，无度数、格点数条件。取非空集 $D$，$v=\mathbf1_D$，$n=|D|$。在一条分段光滑的真实半径表 $q(s)$ 上取
$$
       1/2\le q_i\le2,\qquad |\dot q_i|\le v_i q_i^2,\qquad
               \lambda=\|\sqrt V M\sqrt V\|_{\rm op}.
$$
令 $R\ge2$，$n\le R^3$，固定 $m\ge1$。有常数 $C_m$ 及 $L=C_m e^{C_m\sqrt{\log R}}$，使对 $s\ge0$，
$$
  \boxed{\begin{gathered}
       sL\sqrt{\lambda(0)}\le1
           \quad\Longrightarrow\quad
         \lambda(s)\le4\lambda(0),\qquad
             J_f(s)\le2J_f(0),\\
       |\sqrt{M_s(f,g)}-\sqrt{M_0(f,g)}|
                \le s L\sqrt{J_f(0)J_g(0)},\qquad
           J_f=\sqrt{E_f}+R^{-m}\|f\|_1 .
         \end{gathered}}                                           \tag{3}
$$
这里 $M_s$ 在当前真实图读取。单点振幅四次矩给 $\lambda\ge c>0$，因为对 $i\in D$ 有 $M_{ii}\ge A_i(i,i)$ 且单点方向均匀。

事实上 $B_f\le H\langle |z_f|^2\rangle\le 2H\|f\|_1^2$，在 (2) 取 $\epsilon=R^{-2m-18}$，$U_f=\sqrt{2H}\|f\|_1$。由[真实半径导数 (1)–(2)](../../../ising-to-o-n/work/non-gaussianity/traceaxis/slope.md#普通两点和一枚标记)及时间 Cauchy，有
$$
   |\dot G(f,g)|\le C M(f,g),\qquad
   |\dot M(f,g)|\le C K_2(f,g)
      \le L'\sqrt{M(f,g) J_f J_g},
      \qquad L'=C'_m e^{C'_m\sqrt{\log R}} .                       \tag{4}
$$
$G$ 保留两端实际长度。按所选的 $\epsilon$，(4) 中两个 $J$ 的余量均可减至 $R^{-m-2}$。取 $g=V M f$，只把它放到求导后的矩阵上。此时 $M(f,g)=E_f$，第二个因子 $J_g$ 用较小余量后至多为 $(\lambda+R^{-m-2}\sqrt n)\sqrt{E_f}\le C\lambda\sqrt{E_f}$。由 $\dot E_f=2\dot M(f,g)$，得
$$
              |\dot E_f|\le C L'\sqrt\lambda\, E_f^{3/4}J_f^{1/2}
                        \le C L'\sqrt\lambda\, E_f^{1/2}J_f .
$$
同时对支在 $D$ 的任意非负单位向量 $f$，用同样更小的余量，$J_f$ 可用 $C\lambda$，故 (4) 给 $|\dot M(f,f)|\le C L'\lambda^{3/2}$。$\lambda$ 是这些二次型的最大值，因为对称非负矩阵取向量逐项绝对值后可以控制二次型的绝对值。故几乎处处 $|\dot\lambda|\le C L'\lambda^{3/2}$。先积分这条不等式，再积分 $\sqrt{E_f}$ 与 $\sqrt{M(f,g)}$ 的导数，扩大 $L$ 得 (3)。平方根在零处可先加正数再取极限。

## 三分量的两个温差窗口

在[四分量真实改键](window.md)的 $\beta_*,R,s,t,D$ 和 $x,y$ 的条件下，改成三分量，仍用该页 $m_t,X_t,b_R,g_R,d_s$。则同页 (1) 在
$$
            \delta\le c e^{-C\sqrt{\log(2+R)}}\min\left\{
                 (m_t X_t)^{-1/2},\frac{d_R}{m_t\sqrt{d_s}}\right\}
$$
保持。事实上在未改图上该页所用的[真桥一访](../../../ising-to-o-n/work/non-gaussianity/onset/visit.md#远处小盒)及[弱端时间矩](../../../ising-to-o-n/work/non-gaussianity/twoplane/weak.md#任意有限分量原图上一根弱腿的时间矩)也适用于三分量。故
$$
       \lambda(0)\lesssim m_t X_t,\qquad
       J_x(0)+J_y(0)\lesssim t^{3/2}g_R m_t .
$$
首项用最大行和，次项用各行上界 $C g_R m_t$ 乘点数平方根，(3) 的余量取 $m=10$ 即可，因为 $g_R\gtrsim R^{-\rho}$ 且 $m_t\gtrsim1$。$n$ 与 $R^3$ 的固定倍数可归入 $R$。以 $(1-\delta_i)^{-1}$ 作终表，按逆半径平方走直线，(3) 控制 $\sqrt{M_{xy}}$ 的偏差不超过初值一半，再积分 (4)。先在足够大的周期上用到初始局部量，有限改动后取热极限同所引四分量证明。

另在三维齐次最近邻周期上，记 $\lambda=S\ell$，$S,\ell$ 用[全周期路长矩](volume.md)的复腿单位。三分量零场各向同性，在正紧温区有
$$
      |S+\beta\partial_\beta S|\lesssim\lambda,\qquad
      |2\lambda+\beta\partial_\beta\lambda|
              \le C e^{C\sqrt{\log(2+S)}}\lambda^{3/2}.
$$
取 $q_i=(1-s)^{-1}$，对两端全一窗的 $G,M$ 除体积，按 (4) 的前两个时间矩界求导。$G$ 有两根实际腿，$M$ 有四根，所得即左边两式。用[二次矩](volume.md#结论)乘 $S$ 给后一式右边。故在
$\Delta\le c e^{-C\sqrt{\log(2+S)}}/\sqrt\lambda$
内，$S,\ell,\lambda$ 与起点一致可比，且 $S$ 的相对改变量至多 $C\Delta\ell$。在首次离开两倍范围之前积分即得，因为 $1\lesssim\ell\lesssim S$。常数不随体积变，可在可和开集内取极限。四分量原有结论不付这一指数因子。
