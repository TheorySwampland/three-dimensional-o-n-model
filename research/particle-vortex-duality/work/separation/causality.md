# 两只单层乘子之间的真空局部荷，时间范围可取至几何间距

**原格定理，研究推导待复核。** 三维最近邻零场自由 XY，$0<b_R\le\beta_\chi$，不使用柱上界、流高阶矩或低能带流界。用[原格电荷交换子](../thermal/discrete.md)的整层表示 $T=e^{-H}$，记
$$
                \alpha_t(V)=e^{\mathrm i Rt H} V e^{-\mathrm i RtH}.
$$
本页的 $t$ 是物理时间。照该文 (1)、(3) 取零附近为一、充分小固定格点频带内的实偶滤波 $\psi$ 和自伴算子 $Q_\psi(\chi)$。$\chi$ 是空间平面上的实光滑紧支函数，其格点值为 $\chi(x/R)$。

## 真空交换子

取两枚任意有界时间零角乘子 $A,B$，$\|A\|_\infty,\|B\|_\infty\le K$。支撑各在固定物理方块内，允许随格距变化。$A,B$ 分别带荷 $1,-1$。$\chi$ 在两方块邻域分别为一、为零。先要求两方块的物理直径与各自到 $\operatorname{supp}\nabla\chi$ 的距离之比足够小，能用[小时间局部荷 (3)](../thermal/discrete.md#结论与谱约定)。再假设 $d>0$，对 $\operatorname{supp}\nabla\chi$ 中每一点，都有一根空间坐标轴将它与 $A$ 方块隔开超过 $d$，另一根可相同或不同的空间坐标轴将它与 $B$ 方块隔开超过 $d$。允许这点夹在两方块之间。

记 $\rho_a$ 为标准差 $a$ 的中心高斯密度，$\ell=\log R$，置
$$
   a_b=\ell^{-2},\qquad
   V^\circ=\int\rho_{a_b}(v)\alpha_v(V)\,dv \quad(V=A,B).
$$
存在一个固定充分大的 $h$，令 $a_t=\ell^{-h}$。对 $|t|\le d$，
$$
 \boxed{\quad
  \int \rho_{a_t}(t-u)
       \langle\Omega,[\alpha_u(Q_\psi(\chi)), A^\circ B^\circ]\Omega\rangle\,du
       =\langle\Omega,A^\circ B^\circ\Omega\rangle+O(R^{-\infty}) .
            \quad}                                                  \tag{1}
$$
这里的误差指对每个固定 $N$ 有 $O_N(R^{-N})$，常数允许依赖固定几何、余隙与 $K$。对固定小邻域内所有平移后的 $\chi$ 一致成立。$h$ 可随固定几何选，不随格距改变。左右两侧最终只需真空矩阵元，这将用于[单窗方差下的流阈值](front.md)。

## 一枚远处的空间键

以 $C$ 表一枚空间方向的实际角流键乘子，或相同位置的任一有界单层乘子。先给定 $A$ 的方块与该键沿轴 $j$ 的距离至少 $(d+4\epsilon)R$，$\epsilon>0$ 固定。暂不对 $B$ 要求位置，除它的物理支撑有界。我们将证明
$$
      \int\rho_{a_t}(t-u)
        \langle\Omega,[\alpha_u(C),A^\circ] B^\circ\Omega\rangle\,du
                                                 =O(R^{-\infty})     \tag{2}
$$
于 $|t|\le d+\epsilon$ 一致成立。此处也可把 $A$ 和 $C$ 改为任意有界单层乘子，只要支撑满足同一分离条件。证明中算子范数可按一计算。

先取 $A$ 未作平滑。沿 $j$ 平移 $B$ 得 $B_y$，$Ry$ 为格点整数，令 $z>0$。定义
$$
      W_R(t,z,y)=\int\rho_{a_t}(t-u)
           \langle\Omega,[\alpha_u(C),A]e^{-z R H} B_y\Omega\rangle\,du .
$$
它在 $\Re z>0$ 有界全纯。先在固定区间 $S\le z\le S+1$ 内取 $Rz$ 整数，$S>2$。再在固定实小区间内取 $y$，使 $B_y$ 与 $A$ 在该键的同一侧且也距键至少 $(d+4\epsilon)R$。对所有几何可用有限个这样的区间，或取到同一侧的固定足够远位置。

在这些格点参数上对任意大固定 $P$ 可以选取 $h$，使
$$
                |W_R(t,z,y)|\le e^{-\ell^P},\qquad |t|\le d+2\epsilon .
                                                                       \tag{3}
$$
给出细节。记 $\Psi=e^{-z R H}B_y\Omega$。相对欧氏时间 $w$ 的两个排序分别是
$$
  F_-(w)=\langle\Omega,C e^{w R H} A\Psi\rangle,\qquad
  F_+(w)=\langle\Omega,A e^{-w R H} C e^{w R H}\Psi\rangle
$$
于 $\Re w<0$ 和 $0<\Re w<z$。各自模至多一。在 $Rw$ 为整数的两个实时间区间，沿 $j$ 改读转移。$C$ 一侧与 $A,B_y$ 一侧有上述间隙，两个反射范数由各自普通上确界给出。把新转移的格点能量截到某个小常数以内。由[格点低能谱锥](../../../ising-to-o-n/work/xy-cft/modular/sharp.md#结论)，切向格动量满足 $|p_{\rm time}|\le(1+\delta)E$，取 $\delta$ 充分小。于是沿旧时间移动 $C$ 的低能部分给一份在 $|\Im w|<d+3\epsilon$ 内一致有界的全纯函数。在实格样本上两份 $F_\pm$ 都与它相差至多 $C e^{-cR}$，因为被截去的是有固定物理间隙的高能传播。

按[实格样本的全纯延拓误差](../bound/causal.md#实格样本的全纯延拓误差)，在 $w=\pm a_t-\mathrm i u,\ |u|\le d+5\epsilon/2$，这份误差至多 $C\exp(-c R\,a_t^{C_1})$。确实在实轴两侧各取固定短段，格网指数小误差用次数 $c'R$ 的等距插值传到小复盘，$c'$ 取小。再用固定比例三圆，向虚轴走 $O(1+\log(1/a_t))$ 步即可。这里没有要求沿格距列预先得到复时间极限。

将高斯卷积中两个边值分移到相应的两条直线。绝对积分至多 $e^{1/2}$，可把 $|u-t|>\epsilon/4$ 的部分以 $O(\exp(-c_\epsilon/a_t^2))$ 去掉。其余换成同一个全纯函数后，移动积分线使两份抵消，竖边仍只有同样的高斯尾。取 $2h>P+1$，即可得 (3)。这也是[高斯卷回](../bound/causal.md#高斯卷积回到同一条直线)在有界端点和固定物理余隙下的形式。

## 先移动外片，再把它移到实时间

对实格的 $y$，只作用于 $B\Omega$ 的空间平移可按主支动量写成 $e^{\mathrm i Ry P_j}$，符号由轴向选择。对 $\Re z>0,\ |\Im y|< c\Re z$，用此式定义 $W_R$ 的全纯延拓，模至多二。这里用整层谱中 $|P_j|\le C H$，低能用前段的锥，高能直接用 $|P_j|\le\pi$。时间 $t$ 仍为实，所有界一致。

由 (3)，在 $z$ 位于 $S+1/2$ 的固定小复盘并且 $y=0$ 时，仍有 $|W_R|\le C\exp(-c\ell^P)$。具体先在 $y$ 的实短段作次数 $\lfloor c'\ell^P\rfloor$ 的格网插值，格点可近似等距选取，因 $\ell^P/R\to0$。基函数至多 $C_2^{c'\ell^P}$，余项在足够短的段和一个更小复盘上至多 $C 2^{-c'\ell^P}$。取 $c'$ 足够小，再沿有限条复盘用三圆传到 $y=0$。在各个实格 $z$ 上均可这样做。然后对 $z$ 作一次相同的格网插值即可。

在 $y=0$ 的右半平面，把小量传到 $z=a_b-\mathrm i v,\ |v|\le1$。固定比例圆盘至多 $C+C_3\log(1/a_b)$ 步，故
$$
         |W_R(t,a_b-\mathrm i v,0)|
                  \le C\exp(-c\ell^P a_b^{C_4})=O(R^{-\infty})
$$
只须先取 $P>2C_4+2$。这里 $C_4$ 只由固定几何决定，不依赖先前的 $h$。这正是要把流的平滑宽度和外片的平滑宽度分开选的原因。

在 (2) 中展开两片平滑，记 $u_A,u_B$ 为两片时间。先把 $u_A$ 限在距零 $\min(\epsilon/4,1/4)$ 内，余下高斯尾快于任意幂。整体平移 $-u_A$，留下
$$
               \int\rho_{a_b}(u_B)\,
                   W_R(t-u_A,-\mathrm i(u_B-u_A),0)\,du_B .
$$
将 $u_B$ 积分线移到虚部 $a_b$，高斯模的积分只多 $e^{1/2}$。当 $|\Re u_B-u_A|>1$ 直接取高斯尾，其余用刚得的界。由右半平面有界全纯性及正能量边值，移线合法。于是 (2) 成立。

## 局部荷在整段时间不动

对 $\operatorname{supp}\nabla\chi$ 上的每一枚空间键使用 (2)。在真空矩阵元中展开与 $A^\circ B^\circ$ 的交换子，第一项用 (2)，第二项取伴随再以 $B^*$ 作内片使用同一估计。因而对[当层恒等式 (4)](../thermal/discrete.md#当层的精确恒等式)的空间乘子
$$
             C_\chi=\sum_{x,i}(\chi_{x+e_i}-\chi_x)j_i(x)
$$
也有相同交换子上盖，系数绝对和只付 $O_\chi(R)$。由紧性和严格余量，可把不同轴、方位的选择分成有限种。

对 (1) 左边关于 $t$ 微分。按该文 (5)–(7)，在一端真空的矩阵元中，
$$
            \frac{d}{dt}\alpha_t(Q_\psi)
             = R\, \alpha_t\big(g(\operatorname{ad}_H) C_\chi\big),
       \qquad
        g(\omega)= -(\omega/2)\coth(\omega/2)\psi(\omega),
$$
符号按该文的 $T B-B T=T C_\chi T$，零点取光滑延拓。事实上 $C_\chi$ 是 $B$ 乘 $e^{E_{\rm right}}-e^{E_{\rm left}}$，$Q_\psi$ 是 $B$ 乘 $-\mathrm i(e^{E_{\rm left}}+e^{E_{\rm right}})\psi/2$。一端真空且 $\psi$ 支撑足够小时，两端截断自动满足。$g$ 的 Fourier 核快降，这只是格点时间上的固定卷积。用上段的 $C_\chi$ 估计于 $|t|\le d+\epsilon$，卷积移位超过 $\epsilon R$ 部分按算子多项式上界和快降处理，得 (1) 左侧导数在 $|t|\le d$ 上为 $O(R^{-\infty})$。

最后在 $t=0$ 用[小时间局部荷 (3)](../thermal/discrete.md#结论与谱约定)。可在两片中同时插入该页允许的能差滤波 $\zeta$。原格能差乘子由 $e^{-(Ra_b)^2\omega^2/2}$ 换为它乘 $\zeta(\omega)$，其差的逆 Fourier 核一阶绝对范数快于任意 $R$ 的负幂，因为 $\zeta=1$ 于零附近。$Q_\psi$ 的原格算子范数至多 $C_\chi R^2$。对两个交换子项，只须把高斯时间限制到该页所给小时间的一半以内，其余仍快降。第一项中远片作用于真空只到 $\lambda/16$ 内，处在该页许可输入带，第二项直接以真空为输入。平移相对时间不改变能带。因此滤波后的同层交换子读出 $1\cdot A^\circ B^\circ$，误差 $O(R^{-\infty})$。结合先前的导数界便得 (1)。
