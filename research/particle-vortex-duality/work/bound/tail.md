# 一个固定真空窗的弱极限尾与同半径流下界

**条件推导，待复核。** 在三维最近邻零场余弦 XY 全格自由态，沿整数 $R\to\infty$，允许 $0<\beta_R\le\beta_\chi$。用[角流与整数流](../current/start.md#扭转响应与角流的区别)的符号，格距 $1/R$，写 $I_R(h)=(n,A(h))$，$A$ 是逐键积分。记
$$
 g(l)=G(l e_0),\qquad N(l)=-\langle j_0(0)j_0(l e_0)\rangle,
 \qquad U(l)=\langle j_1(0)j_1(l e_0)\rangle .
$$
先取一个非负光滑偶函数 $\varphi$，支在 $(-1/2,1/2)$，积分为一。全部用到的真空随机变量可选为**同一个窗**的平移、置换和变号。取
$$
 f(r)=\int_{0}^{1}\varphi(r-v)\,dv,\qquad
 B(x)=\varphi(x_0)f(x_1)f(x_2)\,dx_0,\qquad Z_R=I_R(B).
$$

## 下界

设沿所取列
$$
 \limsup_R g(R)/g(2R)\le D<\infty,\qquad
 Z_R\Rightarrow Z\quad\text{在真空下},\qquad
 (Z_R)_R\text{ 一阶一致可积},\qquad \mathbb E Z^2<\infty.              \tag{1}
$$
写
$$
 W=\liminf_R R^4 N(R),\qquad
 L(t)=\left(\mathbb E Z^2\min\{1,t^2Z^2\}\right)^{1/2}.
$$
存在只依赖固定窗和模型上端的 $c,C>0$ 使 $0<t\le1$ 时
$$
 \boxed{\quad
 \sqrt W + L(t)\ \ge c\exp\!\left[-C\log(2D)-C\sqrt{\log(2D)\log(1/t)}\right].
 \quad}                                                            \tag{2}
$$
特别是若 $0<\epsilon\le2$ 且 $K=(\mathbb E|Z|^{2+\epsilon})^{1/2}<\infty$，则
$$
 \boxed{\quad
 \liminf_R R^4\min\{N(R),U(R)\}\ \ge       c_\epsilon [D(1+K)]^{-C_\epsilon}.
 \quad}                                                            \tag{3}
$$
因而若分离二点消失，则这个固定标量窗的**每个**二阶以上矩都必须在弱律中发散。式 (2) 还限制截断二阶尾的速度。这里没有要求格点 $2+\epsilon$ 阶矩有界，也没有要求有源律的一阶矩一致可积。

在[同列选择](selection.md)的 $Y_R$ 有界时，所选窗在真空下的二阶矩一致有界，按[乘子上界 (6)](heating.md#二次型比较给逐温度的紧性)亦可使用调温前的临界 $Y_R$。这就给出 (1) 的紧性和一阶一致可积。若只要求正下界而不指定常数，只须每个真空聚点各自有某个 $2+\epsilon$ 阶矩。相比[一个行和的三次合图](../../../ising-to-o-n/work/non-gaussianity/contact/three.md)，这里不使用 $X_R\lesssim R^3g(R)$。反过来，该行和条件和 $Y_R$ 有界时，[原有同半径估计](../../../ising-to-o-n/work/non-gaussianity/contact/local.md)无需本页的尾条件。

## 同侧只用弱真空尾

取实现 $W<\infty$ 的子列。设 $B'$ 是 $B$ 的整格平移、坐标置换或取负，且有一个坐标镜面 $H$ 把 $B'$ 与两个源 $x,y$ 严格隔开。要求 $x,y$ 同侧，两点互距及各自到镜面的距离至少 $R$，$B'$ 的支撑到镜面的距离也至少 $R$。写 $q=\delta_x-\delta_y$，则
$$
 \limsup_R \frac{G(x-y)}{g(R)}
        |\mathbb E_q e^{\mathrm i t I_R(B')}-1|
       \le C |t|\big(\sqrt W+L(t)\big) .                             \tag{4}
$$
允许镜面和各位置随 $R$ 移动。

给出证明以说明何处可以舍去大值的格点二阶尾。设 $X_R'=I_R(B')$，$Y_R'=-I_R(HB')$。对 $F(z)=e^{\mathrm i s z}$，用自旋权比 $U_{sA(B')}$ 表示相位，记为 $T_F$。用线性组合、微分也定义 $T_1,T_{\rm lin}$，其中 $\mathrm{lin}(z)=z$。镜像支撑互离，故[反射内积](../../../ising-to-o-n/work/non-gaussianity/contact/law.md#反射检验只用真空二阶矩)为
$$
       (T_F,T_P)_H=\mathbb E_0\overline{F(Y_R')}P(X_R').
$$
负号来自相位的 Fourier 系数要共轭而自旋权比为实。两边格点变量边际都是 $Z_R$ 的律，因真空符号对称。逐键用反射范数三角不等式，有
$$
                \|T_{\rm lin}\|_H\le C R^2\sqrt{N(R)} .
$$
确实边权绝对和是 $O(R^2)$，自镜像间距至少 $2R-O(1)$。法向用 $N$ 单调，切向用[两方向比较 (5)](../../../ising-to-o-n/work/infrared/normal.md#反向比较的半径损失可任意小)。该比较在所取温度范围使用共同的联合谱锥常数，只涉及反射、旋转分部积分和同缝非负性。

取 $(X_R',Y_R')\Rightarrow(X,Y)$ 的任一聚点。极限反射型
$$
                      (F,P)=\mathbb E\overline{F(Y)}P(X)
$$
在 $L^2(\operatorname{Law}(Z))$ 上半正定，模由普通二范数乘积控制。先对有限个指数函数线性组合取极限，再用这样的组合稠密即可。由一阶一致可积，对有界指数和 $F$ 还有
$$
              |(\mathrm{lin},F)|\le C\sqrt W\,(F,F)^{1/2} .
$$
这是保留格点线性槽作一次反射 Cauchy 再取极限。把 $F$ 在弱律的二范数中逼近 $\mathrm{lin}$，得到 $(\mathrm{lin},\mathrm{lin})^{1/2}\le C\sqrt W$。特别对 $F_t(z)=e^{\mathrm i t z}-1$，
$$
 \lim_R\|T_{F_t}\|_H=(F_t,F_t)^{1/2}
       \le C |t|\sqrt W+\|F_t-\mathrm i t\,\mathrm{lin}\|_{L^2}
       \le C |t|(\sqrt W+L(t))
$$
在该聚点列成立。源端 $\bar z_x z_y$ 的反射平方范数至多 $2g(R)^2$，由[复配对上界](../../../ising-to-o-n/work/loop/overlap.md)及[坐标压缩](../../../ising-to-o-n/work/infrared/scale.md#自由态与两个方向的反射)得到。再作一次反射 Cauchy，即证 (4)。这也说明为什么在有源端无需求导。

## 让坏平移区间占固定的小宽度

取任意充分大的**固定整数** $m$。两端 $x=0,y=4mR e_0$。置
$$
 \lambda(r)=\sum_{k=-2m}^{2m-1}f(r-k)
       =\int_{-2m}^{2m}\varphi(r-v)\,dv,\qquad
 \xi(x)=\prod_{i=0}^2\lambda(x_i).
$$
因为 $\lambda'=\varphi(\cdot+2m)-\varphi(\cdot-2m)$，$d\xi$ 恰是 $b=6(4m)^2$ 块 $B'$ 的和。以 $R$ 为单位的整数平移都是合法格点平移，逐键积分保留梯度恒等式。除法向为 $0$ 且位于正侧的块外，各块均可用 (4)。而[轴向对数凸性](../../../ising-to-o-n/work/infrared/scale.md#自由态与两个方向的反射)给
$$
                    \limsup_R\frac{g(R)}{g(4mR)}\le D^{4m-1}.
$$

考虑位于 $2m$ 的法向块 $B'$，令其第 $1$ 坐标投影中心为 $a$，支在 $[a-1,a+1]$。将 $x,y$ 同步横移 $k e_1$，记新荷为 $q_k$。按[带实相位的空带插值](../../../ising-to-o-n/work/ward/lower.md#同步移动与带相位转移)，格上函数
$$
          k/R\longmapsto \mathbb E_{q_k}
                              e^{\mathrm i t I_R(B')}-1
$$
有在 $|\Im z|<c_0 m$ 上的一致全纯插值，上界为 $C(2D)^{4m}$。确实读第 $0$ 轴正转移，相位块是收缩。两端各留长度 $R$ 的普通转移使磁向量范数至多 $\sqrt{g(R)}$，再在两边各留固定倍的 $mR$ 空带给联合谱锥作复横移。分母不随同步位移变化。取一份正常族极限 $H(z)$，则在 $|s-a|\ge6$ 的所有实点，按最近格点及 (4) 有
$$
              |H(s)|\le C (2D)^{4m}|t|(\sqrt W+L(t)).
$$
这是因为沿第 $1$ 轴可以放下所需镜面。

在原点 $s=0$，若 $|a|\ge6$ 可直接使用此式。其余情形在该条带内作变量代换 $z=a+6\sin w$，$|\Re w|<\pi/2$，$|\Im w|<l=\operatorname{arsinh}(c_0m/12)$。两个竖边落在刚才受控的实射线上。原点的一个原像是实数。在这个矩形中，从实中线任一点看到两个横边的调和测度至多
$$
          \frac4\pi\sum_{j\ge0}
              \frac{1}{(2j+1)\cosh((2j+1)l)}
                \le C/m .
$$
将横边的常数一按竖边为零的 $\cos((2j+1)\Re w)$ 级数展开，乘 $\cosh((2j+1)\Im w)/\cosh((2j+1)l)$ 即可。用两常数定理，记 $\alpha_m=1-C_0/m\ge1/2$，增大固定 $C_0$ 后每个块都有
$$
 \limsup_R |\mathbb E_q e^{\mathrm i t I_R(B')}-1|
       \le C(2D)^{4m}\big[|t|(\sqrt W+L(t))\big]^{\alpha_m}.       \tag{5}
$$
括号大于一时直接用常数上界。这里 $m$ 与 $t$ 都在格距取极限前固定。

## 只在实角相位使用 Ward

在该有源律中 $w_i=\exp(\mathrm i t I_R(B'_i))$ 满足 $\prod_iw_i=e^{\mathrm i t}$。逐个展成 $1+(w_i-1)$，保留常数和全部一次项，余项可由
$$
 \left|\prod_i w_i-1-\sum_i(w_i-1)\right|
       \le\sum_{i<j}|w_i-1|\,|w_j-1|
$$
控制，直接逐步望远镜求和即得。因 $\mathbb E_q |w_i-1|^2=2(1-\Re\mathbb E_qw_i)$，
$$
             |e^{\mathrm i t}-1|\le b^2\max_i
                                       |\mathbb E_q w_i-1|.
$$
于是 (5) 给
$$
 \sqrt W+L(t)\ge c\exp\!\left[-C m\log(2D)
                            -\frac C m\log(1/t)\right].
$$
取 $m$ 为充分大固定整数与 $\lceil\sqrt{\log(1/t)/\log(2D)}\rceil$ 的较大者得 (2)。若 $L(t)\le K t^{\epsilon/2}$，取 $\log(1/t)=C_\epsilon'\log(2D(1+K))$，$C_\epsilon'$ 足够大，即可吸收 $L(t)$。最后用[法向受切向控制 (1)](../../../ising-to-o-n/work/infrared/normal.md#转移空间上的恒等式)得 (3)。

**剩余问题。** 仅有 $Y_R$ 有界时，若弱真空二阶尾衰减比式 (2) 的门槛更慢，本论证还不能排除 $W=0$。在 (1) 下即使各有限阶格点矩都存在，也不能直接把它们当作弱律的矩界。
