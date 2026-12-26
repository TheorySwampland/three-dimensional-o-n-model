# 共同长波下的单荷和磁通矩阵

**研究推导，待复核。** 采用[定标后的分离二点](lock.md#从分离值控制更远处)，取固定有限组整数荷 $b$，每层取单侧真空。$X=*F/(2\pi)$ 为真磁通，$Y=c(D\theta-2\pi k)$ 为 Poisson 边量，$c=c_e^2\epsilon$，$c_e=e/(2\pi)$。允许任意充分细格距和任意趋于无穷的物理长度 $L$ 共同变化，不先要求连续模型存在单荷场。

## 分离点的共同缩放

令 $r=L/\epsilon$，取标号
$$
  \sqrt L\,\mathcal T_{\epsilon,b},\qquad
  \sqrt L\,\mathcal L_{\epsilon,b},\qquad
  \frac{r^{3/2}}{\sqrt c}Y,\qquad
  \frac{r^{3/2}}{\sqrt c}X ,
$$
点取在离 $r x$ 有界格步内，键用中点。真磁通和角侧只要求各自的二点，角和 $Y$ 保留混合项。按[角的全距离控制 (3)–(4)](lock.md#从分离值控制更远处)和[边标号的谱锥界 (4)–(5)](decay.md#反射核的远距导数)，任意共同子列均可再抽，使所有上述分离二点连同格差分在离开碰撞处的紧集一致收敛。取 $M_{\epsilon,b}\to M_b^*>0$。在得到的极限中，若 $F$ 是任一实纵横标号的实线性组合，则
$$
 \begin{gathered}
             B_F(x)=\lim L\, E F_\epsilon(0)F_\epsilon(\lfloor rx\rfloor),
              \qquad |B_F(x)|\le C/|x|,\\
       B_{b,i}(x)=\lim\sqrt L\,r^{3/2}c^{-1/2}
                    E\,\mathcal T_{\epsilon,b}(0) Y_{\lfloor r x\rfloor,i},
               \qquad |B_{b,i}(x)|\le C/|x|^2.
 \end{gathered}                                                     \tag{1}
$$
两个边标号的分离核则至多 $C/|x|^3$。各个常数不随共同速度改变。证明中时间推进使用的都是 $c' r|x|$ 格步以上的间隙。故只需 $L|x|$ 充分大，毋须在共点使用已定标的角范数。

每个共同极限均保留轴及面对角的反射正性。由[标量和单向量的复旋转](decay.md#分离点极限的旋转)，$B_F$ 径向，$B_{b,i}$ 是径向的极向量。特别
$$
 \boxed{\qquad
       B_{b,i}(x)=-\frac{b\sqrt{M_b^*}}{c_e}\frac{x_i}{4\pi |x|^3},
   \qquad
       r^2 E_{b,\infty}X_{\lfloor r x\rfloor,i}
                  \longrightarrow \frac{b x_i}{4\pi |x|^3}.
 \qquad}                                                           \tag{2}
$$
后一式沿原序列成立。事实上按[单荷平均场](decay.md#识别真面均值)，两个式子相差系数 $-\sqrt{M_{\epsilon,b}}/c_e$，因为 $L/r=\epsilon$。在 $x\ne0$ 用紧支测试传递离散散度，故第二式的任一极限是无散的径向场。取一枚在原点附近恒一的紧支函数 $\xi$，只在其**梯度的支撑**上作 Riemann 和，仍得到外向通量 $b$。整个证明无需控制 $\epsilon|v|\to0$ 的真面均值。这固定了系数。

## 谱测度

每个 $B_F$ 有唯一的有限正测度 $\rho_F$ 使
$$
                  B_F(x)=\frac{1}{4\pi |x|}
                                  \int_0^\infty e^{-s|x|}\,d\rho_F(s).
                                                                    \tag{3}
$$
给出只用分离配对的证明。以 $x=(t,y)$，$y\in\mathbb R^2$，对 $t>0$ 的反射配对插入正转移。横向大正方形内的平均标号取 $|Q|^{-1/2}$ 倍积分。其正时间二点为正测度的 Laplace 变换，负一阶时间导数亦然。因核径向且有[远距导数界](decay.md#反射核的远距导数)，横向支撑放大时，这个导数收敛到
$$
       -\int_{\mathbb R^2}\partial_t B_F(t,y)\,dy
                        =2\pi t B_F(t,0).
$$
被积函数在 $|y|\gg t$ 至多 $C t |y|^{-3}$，由反射偶性及二阶界。等式直接按半径积分，使用 $B_F(x)\to0$。正时间 Laplace 变换的逐点极限仍为同类，先在每个正时间上对测度加指数权再抽列即可。$t B_F(t,0)$ 一致有界，故测度有限，乘二即为 (3)。这给每组标号的正半定矩阵测度。

$X$ 的极限另可用全分布取得。在格步 $1/r$ 上作测试求和，真空[横向次高斯上界](../lattice/maxwell.md#定理二分出-coulomb-自能)使所列缩放的真实磁通在 $L^2$ 测试上有常数一的界，离散闭性给极限守恒。轴和面对角的反射、立方及反号对称传递，故由[全旋转](rotation.md#结论)和[无隙磁通谱](../gauge/spectrum.md#从法向读数取零横动量)，所得协方差乘子为
$$
      \Pi_T(p)\int_{[0,\infty)}
                       \frac{|p|^2}{|p|^2+s^2}\,d\rho_X(s),
           \qquad \rho_X([0,\infty))\le1 .                           \tag{4}
$$
这里只需要二点，也可对协方差构造同一反射正性的中心高斯场来应用旋转判据。离开原点的核由 (1) 同一取极限方式识别。$Y$ 的分离核恰为 $X$ 的负值，接触项不进入以下计算。

## 共同零质量部分

取 $F_\epsilon=\sum_b a_b\mathcal T_{\epsilon,b}$，$v=\sum_b a_b b\sqrt{M_b^*}$。极限的混合反射矩阵给出
$$
          \boxed{\qquad
               \rho_F(\{0\})\,\rho_X(\{0\})\ge v^2/c_e^2 .
          \qquad}                                                   \tag{5}
$$
在间隔 $t>0$、非零横向动量 $q$ 处，对 $F$ 与 $Y$ 的法向分量用 Cauchy–Schwarz。记 $\omega_s=\sqrt{|q|^2+s^2}$。由 (2) 的混合项、(3) 和[法向磁通切片](../gauge/spectrum.md#从法向读数取零横动量)，得到
$$
       \frac{v^2}{4c_e^2}e^{-2t|q|}
             \le
       \int\frac{e^{-t\omega_s}}{2\omega_s}\,d\rho_F(s)
       \int\frac{|q|^2 e^{-t\omega_s}}{2\omega_s}\,d\rho_X(s).
$$
$Y$ 的法向反射符号抵消它与 $X$ 的分离核之间的负号。可先用横向 Schwartz 测试，再用离零集中窗，因各密度在 $q\ne0$ 连续。上式乘 $e^{2t|q|}$ 后送 $t\to\infty$，由支配收敛得 (5)。

因 $M_b^*$ 有正下界，$\rho_X$ 的总质量至多一，所以任一共同长波极限中的横向实标号均有非零质量零原子。反过来，$\rho_F$ 的总质量有一致上界，也给出 $\rho_X(\{0\})$ 的正下界。这个推论只使用两点、单荷的通量与平台，并未假设只有一种无质量激发。

## 空间方向的一致性

写 $R=\epsilon |x|$。对每个 $b$，当 $R$ 足够大时，全方向有
$$
        \frac{c'}R
          \le E\,\mathcal T_{\epsilon,b}(0)\mathcal T_{\epsilon,b}(x)
          \le \frac{C'}R,\qquad
        \frac{c'}R\le S_{\epsilon,b}(x)-M_{\epsilon,b}
                           \le\frac{C'}R .                           \tag{6}
$$
若首个下界失败，取 $R\to\infty$ 的违反列，令 $L=R$ 并固定极限方向。由 (3)、(5)，单位球上的横向极限至少为 $b^2 M_b^*/(4\pi c_e^2)$，矛盾。纵向在这一极限中由 (3) 非负，因此总二点下界亦同。特别对任意这样的序列，
$$
    \liminf \frac{\epsilon |x|}{M_{\epsilon,b}}
                    (S_{\epsilon,b}(x)-M_{\epsilon,b})
                     \ \ge\ \frac{b^2}{4\pi c_e^2}.
$$
若还知道所有这些极限的 $\rho_X(\{0\})$ 的更小上界，可在右边再除以该上界。
