# 线性漂移的单磁腿积分

**固定共形聚点上的推导，待复核。** 用[R44 的消矩表](../relative/difference.md#只读消矩窗的替换表)，消矩阶数 $m\ge8$。保留[光滑核 Casimir 势](../modulus/casimir.md)的 $T,q_T,\mathcal U,h,H$。只要求闭合根属于某个 $\mathcal S_p(q_T)$，$p>1$。本页只在原场作一次加法微分，给出一个绝对可积的漂移系数。与[过渡区的局部矩](mismatch.md)相比，不在两份线性混合的场上评价长表，代价是尚须证明这个单磁腿积分为零。

## 两个加法核

对一份光滑场函数 $F$，记 $\delta_xF$ 为关于两色磁场的加法导数密度，
$$
         \delta_\psi F=\int\delta_x F\cdot\psi(x)\,dx .
$$
这在每个有限字母层是有限组光滑磁窗及其导数的线性组合。置
$$
 \begin{aligned}
          u_h(x)&=\sum_c (\delta_x T_c)\,\mathcal U h_c,
                &u_H(x)&=\delta_x H,\\
          q_f&=\int_{\mathbb R^3}\tau_{-x}u_f(x)\,dx,
                &f&=h,H .
 \end{aligned}                                                       \tag{1}
$$
定义 $\overline q_f=\int_{SO(3)}q_f(\Phi^{1,O})\,dO$，这里沿用[共同搬动的尺度记号](transition.md#结论)。这两个向量读数是相位平均后的总改字费、物理总差的加法导数在位置零的密度。具体地，
$$
 \begin{split}
 \left.\frac{d}{dt}\right|_0\mathcal H_T h(\Phi+t\psi,\Phi)
             &=\int(\tau_y q_h)\cdot\psi(y)\,dy ,\\
 \left.\frac{d}{dt}\right|_0\mathcal I H(\Phi+t\psi,\Phi)
             &=\int(\tau_y q_H)\cdot\psi(y)\,dy .
 \end{split}
$$
第一式对紧支光滑 $\psi$ 先在[有限改写式](../modulus/casimir.md#有限改写与光滑性)中求导。每枚受动的报告核只留下自身改写费，再将单位相位及格位的和拼为全空间。第二式直接在物理总差中求导。各式按局部层和固定阶导数有绝对可和上盖，只需将实矩略降并用全部多项式层权。没有使用真实场律在加法下绝对连续。

写 $D$ 为对磁读数作共同伸缩的生成元，$\kappa=3-\Delta$。有
$$
             \overline q_H
                   =\big((D-\kappa)^2+3(D-\kappa)\big)\overline q_h .
                                                                    \tag{2}
$$
事实上对 $\Phi,\Phi+t\psi$ 同时伸缩 $e^\tau$，第一式右侧的 $y$ 槽密度成为
$e^{-\kappa\tau}(\tau_y q_h^{\,e^\tau,1})$。在同时转动时，位于零的密度只作场读数的转动。先对[Casimir 方程 (1)](../modulus/casimir.md#记号和结论)求加法一阶，再取角平均。转动平方项积分为零，故得 (2)。可先对光滑紧支 $\psi$ 取分布等式，再用局部窗和各层的平移连续性取零点。

## 一枚初级和它的三个后裔

取三层空间标量初级 $Z$，写 $J(F)=\langle Z,j_3(F)\rangle$ 及 $J_i(F)=J(K_iF)$。第二个泛函由球面上的 $P_i Z$ 给出，$K_i$ 的约定见[单点公式 (6)](../modulus/driftindex.md#只用一枚位置导数的等式)。定义以下关于 $v\in\mathbb R^3$ 的分布，
$$
 \begin{aligned}
      g_f(v)&=J\big(\overline q_f\cdot\Phi(v)\big),&
      b_{f,i}(v)&=J_i\big(\overline q_f\cdot\Phi(v)\big),\\
      G_f(v)&=3\Delta g_f(v)-\tfrac12
                                  \sum_i\partial_{v_i} b_{f,i}(v).
 \end{aligned}                                                       \tag{3}
$$
这些分布都是普通光滑函数。点乘积只在给定 $v$ 的测试后先由磁窗读出。为见光滑性，先不作 $q$ 的角平均，在 (3) 中代入 (1) 并移心，得到
$$
 \begin{aligned}
      g_f^0(v)&=J\left(\int u_f(x)\cdot\Phi(x+v)\,dx\right),\\
      b_{f,i}^0(v)&=
              J_i\left(\int u_f(x)\cdot\Phi(x+v)\,dx\right)
                   -6J\left(\int x_i u_f(x)\cdot\Phi(x+v)\,dx\right).
 \end{aligned}                                                       \tag{4}
$$
这里用了 $J_i\tau_{-x}=J_i-6x_iJ$，由 $[K_i,P_j]$、$JP_j=JM_{ij}=0$ 和 $JD=3J$ 即得。每层将 $u_f$ 先展开为光滑窗乘系数，$x$ 积分只把一枚平移磁窗乘到系数上，导数均可落到该窗。$J,J_i$ 分别付支撑半径的三、四次幂及任一固定大于一的实矩。其余计数代价都是层半径的固定幂。在 $v$ 的紧集上可逐阶求和。最后对 $g_f^0$ 作标量角平均，$b_f^0$ 作矢量角平均即得 (3)。因而 $G_f$ 是径向函数，下文也写作 $G_f(r)$。

在原点有
$$
                     G_h(0)=JH,\qquad G_H(0)=0 .                   \tag{5}
$$
确实 $g_f(0)=g_f^0(0)$，矢量散度在零点也不受角平均影响。对 $f=h$，(4) 代入 (3) 得
$$
       G_h(0)=3J\sum_c(DT_c)\mathcal U h_c
                      -\tfrac12\sum_{i,c}J_i((P_iT_c)\mathcal U h_c),
$$
正是上述单点公式。对一般普通势 $F$ 以 $u_F=\delta F$ 计算，结果是
$3J(DF)-\tfrac12\sum_i J(K_i P_i F)=0$，因 $J(K_iP_i F)=2J(DF)$。特别取 $F=H$ 即可。

## 两端的收敛

在 $r\ge1$ 有
$$
        |G_h(r)|+|r\partial_r G_h(r)|+|G_H(r)|
                                \le C(1+r)^{4-\Delta-m}.            \tag{6}
$$
说明 (4) 中的远距估计。先保留半径小于 $c r$ 的局部层，$c$ 足够小。$u_h$ 的每枚窗消去次数 $0,\ldots,m-1$ 的矩。$u_H$ 至多把这一阶数降低一，因为每个显式磁窗至多有一个特殊共形生成元，见[消矩表的导数](../relative/difference.md#宏观确定扰动)。另乘 $x_i$ 又至多降低一次。各窗以本格为中心工作，换中心只多付层半径的固定幂。

对 $\Phi(x+v)$ 先以离开其它变量的半径 $c' r$ 球取[真球面代表](../oddgain/fixed.md#有限带在真球上的矩)，再配 $J,J_i$。其任一固定 $k$ 阶位置导数在所需有限矩中有 $C_k r^{-\Delta-k}$ 界。可用[带缓冲的径向导数](../stress/radial.md#两个任意径向态的分离配对)及[有限带插值](../modulus/balls.md#从普通-casimir-密度取体积项)，各点在自己的中心球用同一阶后裔也给这个界。Taylor 余项可在同一枚球上估计，因小球代表与较大球代表经条件预测相容。结合窗的消矩，每个剩余阶数给一次 $r^{-1}$。读 $J_i$ 虽多付一个半径，但散度多一次导数。带 $x_i$ 的窗少一次消矩，读的是 $J$ 且仍有一次导数，费用也足够。多出的 $r\partial_r$ 由同一估计支付。其余层的半径至少 $cr$，直接用 (4) 的光滑估计及任意多项式尾。由此得 (6)。在零端，$G_H(r)=O(r^2)$ 且 $r\partial_r G_h=O(r^2)$，由光滑径向性和 (5)。

## 一次径向积分

记 $E=v\cdot\nabla_v$。由磁点伸缩律、$JD=3J$ 和 $J_i D=4J_i$，把 (3) 中的 $\overline q_f$ 换为 $(D-\kappa)\overline q_f$ 时，$g_f$ 变成 $-E g_f$，$b_f$ 变成 $(1-E)b_f$。取散度后正好是 $-E$ 作用在散度上。故 (2) 给出
$$
       G_H=(E^2-3E)G_h,\qquad
               \boxed{\qquad
                 \int_0^\infty G_H(r)\,\frac{dr}{r}=3JH .
                     \qquad}                                       \tag{7}
$$
积分只在两端用 (5)、(6)，不涉及 Appell 级数的求和。右边由[M61](../modulus/driftindex.md#正负号和实际系数)给 $-9\langle Z,z\rangle/\log b$。左边对 $H$ 的每个物理层可分别计算，零端用普通势版本的 (5)，无穷远用同一消矩估计，按局部层绝对可和。

(7) 仅对来自闭合根的这类 $H$ 给出等式。对普通光滑势 $F$，有 $G_F(0)=0$，但不能据此断言 $\int_0^\infty G_F(r)\,dr/r=0$。证明该积分在所需的 $H$ 上为零仍有待补充。
