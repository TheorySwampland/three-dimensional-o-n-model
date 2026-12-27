# 单磁腿中的对数乘子和交换项

**固定共形聚点上的推导，待复核。** 用[单磁腿积分 Wf67](leg.md)的 $J$、$J_i$，以及 $m\ge8$ 的消矩表。下文用一种截断定义读数，不需为对数乘子作用后的场另指定支撑。结论给出一个只用 $H$ 的零式，亦说明不能把对数乘子下的平移当作普通平移。

## 记法

取一份普通光滑磁测试 $F$，可逐层读。测试只用有限个磁窗，消去到 $m-2$ 次为止的矩，允许光滑函数及导数的多项式增长。对无穷多层可取[该页两端估计](leg.md#两端的收敛)所用的 $H$ 或各个有限截断。沿用
$$
            d=x\cdot\partial+\Delta,\qquad
            k_i=2x_i d-|x|^2\partial_i.
$$
对线性算子 $L$，写 $\mathscr E_L$ 为把每条腿依次换成 $L\Phi$ 后的导数，即
$\mathscr E_L F=\int\delta_x F\cdot(L\Phi)(x)\,dx$。
于是 $D=\mathscr E_d$、$K_i=\mathscr E_{k_i}$，$\mathscr E_1$ 是振幅的 Euler 导数。设
$$
    U_v\Phi(x)=\Phi(x+v),\qquad
    R_{a,b}=\int_a^b\left(\int_{S^2}U_{r\omega}\,d\omega
                           -\mathbf1_{r<1}\right)\frac{dr}{r}
                       \quad(0<a<1<b).
$$
球面用概率。下文含 $R$ 的单个式子表示先用 $R_{a,b}$，再在所列读数中取 $a\downarrow0,b\uparrow\infty$。这个核在非零频率的乘子为常数减 $\log|\xi|$，由球平均 $\sin(r|\xi|)/(r|\xi|)$ 及尺度换元可见。

## 普通势公式

有
$$
 \boxed{\quad
     \frac13\int_0^\infty G_F(r)\,\frac{dr}{r}
          = JF+\frac12 J\mathscr E_1 F
                    -\frac16\sum_i J\mathscr E_{R\partial_i}K_iF .
       \quad}                                                       \tag{1}
$$
在 $F=H$ 时，左侧等于 $JH$，而 $J\mathscr E_1 H=g_H(0)=0$，后式由[Wf67 (2)](leg.md#两个加法核)及该文 (7) 以前对 $g$ 的伸缩计算得到。于是
$$
                         \sum_i J\mathscr E_{R\partial_i}K_iH=0.    \tag{2}
$$
该式对 $R$ 的常数选择不敏感，因 $J\mathscr E_{\partial_i}=0$。

证明时，Wf67 (4) 先取角平均。因为 $G_F(0)=0$，在半径一以内可减掉零点值，故 (1) 左端等于
$$
              J\mathscr E_{dR} F-
                       \tfrac16\sum_i JK_i\mathscr E_{R\partial_i} F .
                                                                    \tag{3}
$$
每个带对数的读数都在先微分再作球平均的意义下收敛。小半径用光滑性和常数减项。大半径用[单腿的远距](leg.md#两端的收敛)，把新增窗上的空间导数改到远处分离的磁点上。出现额外 $x_i$ 时至多少一次消矩，$K_iF$ 则至多又少一次。给出的 $m$ 足以使各带负幂的尾都可积。

## 角平均后计算交换子

两个足用的恒等式是
$$
             [d,R]=1,\qquad
             \sum_i[k_i,R]\partial_i
                       =2x\cdot\partial+(2\Delta-3) .              \tag{4}
$$
只在上述原场读数中使用。首式用 $[d,U_v]=-v\cdot\partial_v U_v$ 对半径积分。为核对次式，写 $V=U_v\Phi(x)$，$E=v\cdot\partial_v$。将 $k_i$ 在 $x$ 与 $x+v$ 处的差展开，得
$$
 \sum_i [k_i,U_v]\partial_i\Phi(x)
    =-4\sum_i x_i E\partial_{v_i} V
      +2\sum_i x_i v_i\Delta_v V
      +\left[-E^2+(3-2\Delta)E+\Delta_{S^2}\right]V .
$$
$\Delta_v$ 是平直 Laplace 算子，与磁量纲 $\Delta$ 区别。第一项的角径积分给 $4x\cdot\partial\Phi$，最后一项给 $(2\Delta-3)\Phi$。中项中
$$
     \int_a^b\!\int_{S^2} v_i\Delta_v V\,d\omega\,\frac{dr}{r}
              =\left[r^{-1}\int_{S^2}
                              \omega_i(E+2)V\,d\omega\right]_a^b .
$$
这是因为 $\Delta_{S^2}\omega_i=-2\omega_i$。零端 Taylor 展开由 $\int\omega_i\omega_j\,d\omega=\delta_{ij}/3$ 给 $\partial_i\Phi$，无穷远端为零，故中项给 $-2x\cdot\partial\Phi$。以上等式先同 $\delta_x F$ 相乘对 $x$ 涂抹，再作 $J$ 读数，端点交换仍由同一消矩估计保证。

最后，作用在场函数时有
$$
       [K_i,\mathscr E_{R\partial_i}]
               =\mathscr E_{[R\partial_i,k_i]}
               =2\mathscr E_{Rd}-\mathscr E_{[k_i,R]\partial_i}.
$$
代回 (3)，用 (4) 与 $JD=3J$，正得 (1)。

## 二次测试

若 $F=\Phi(f)\Phi(g)$，两个窗都满足上述消矩，(1) 中末项恒为零。事实上 $K_iF$ 为两条磁腿同时作位置生成元作用，仍是二次测试。对任意同类的两条腿，$\mathscr E_{R_{a,b}\partial_i}$ 作用到第一条后的 $J$ 配对等于负的作用到第二条后的配对。把第一条的平移移到另一条，再用 $JP_i=0$ 及球面对称即可。于是
$$
                \tfrac13\int_0^\infty G_F(r)\,\frac{dr}{r}=2JF .
$$
对多于两条腿的测试，一条腿的平移转移后会同时平移所有其余的腿，不能逐条配对相消。本页只对闭合根给出的 $H$ 有 (2)，没有把所有测试的积分读数认同为振幅 Euler 导数。
