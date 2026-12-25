# 跨格层磁窗的精确消去及角能量

**研究推导，待复核。** 在[真实全表试验](bath.md)中，模型给定 Laplace 型平滑磁窗的报告后，一张原格格层通常不能分开内外。这里同时消去横跨格层的全部报告和最近邻边。得到与[单点报告下的活动切口](../pressure/diffusion.md#二活动切口的精确能量)相同的扩散尺度能量界，但要把各窗沿径向的一维系数计入角能量。所用噪声、输入值和两张表均不变。下述能量的不等式是确定的，应用所需的后验 Poincaré 界尚未在 XY 证明。

## 一张报告的分解

固定原格、位置、所有报告数值和插值参数。对一张磁窗写
$$
             X=\sum_i c_i s_i,\qquad
             p(y-X)\propto e^{-\sqrt{1+|y-X|^2}} .
$$
令 $d=\sqrt{1+|y-X|^2}$。由
$$
    \int_0^\infty
          e^{-1/(2\lambda)-d^2\lambda/2}
                  \frac{d\lambda}{\sqrt{2\pi}\lambda^{3/2}}
               =e^{-d}
$$
引入辅助精度 $\lambda$，给定自旋后取被积密度乘 $e^d$。此积分可将 $\lambda=u^{-2}$ 后配方为 $(u-d/u)^2$，再用 $u\mapsto d/u$ 配出换元的 Jacobian。对 $d^2$ 微分两次得
$$
          E(\lambda\mid\sigma)=1/d,\qquad
          \operatorname{Var}(\lambda\mid\sigma)=1/d^3 .               \tag{1}
$$
固定一处切口，令 $X=L+R$ 为其左、右部分。再取
$$
                         T=\sqrt\lambda(L-R)+N
$$
其中 $N$ 为独立标准二维高斯。给定 $\lambda,T$ 后，原报告对自旋的权重与这一辅助记录的联合因子只含
$$
 -\tfrac\lambda2 |y-L-R|^2-\tfrac12|T-\sqrt\lambda(L-R)|^2
     =-\lambda(|L|^2+|R|^2)+\lambda y\cdot(L+R)
             +\sqrt\lambda T\cdot(L-R)+\text{常数}
$$
作为对数。两侧完全分离。另一方面，固定自旋后辅助记录的对数密度对 $L,R$ 的导数分别为
$$
              Z^0+Z^1,\qquad Z^0-Z^1,\qquad
     Z^0=(\lambda-1/d)(y-X),\quad Z^1=\sqrt\lambda N .               \tag{2}
$$
两向量均条件均值为零，互不相关，各自的条件协方差算子范数至多一，由 (1) 即得。一张报告只抽一次 $\lambda,N$。不同切口之间要共用这两个变量。

## 所用能量与结论

以原格步数计立方壳层号 $h_i$，可用 $\lfloor |x_i-z|_\infty/a\rfloor$。相邻点的层号至多差一。在 $H_s,H_{As}$ 之间选 $m\asymp s/a$ 道**连续**切口，第 $t$ 道切开 $h\le t$ 与 $h>t$，取最初编号为一，$t=1,\ldots,m$。两端均留出固定比例距离。仍令 $R=s/r$，取 $K\asymp r/a$ 充分大，使任何碰到这些切口的磁窗支撑层号跨度严格小于 $K$。$R$ 足够大时有 $K\ll m$，所涉窗均属两张模型的共同部分。第 $j$ 张这样的窗记为 $X_j=\sum_i c_{ji}s_i$，所占层号的整数包络为 $I_j$。在模型后验的等权混合 $\nu$ 上记
$$
             D=\operatorname{Var}_\nu E_\nu[F\mid H_s],\qquad
             P=\operatorname{Var}_\nu E_\nu[F\mid H_{As}]
$$
其中 $F$ 是支在 $H_s$ 内侧的有界实变量。两份模型相同时也适用。

对自旋的光滑实函数 $g$，定义二次型
$$
 \begin{aligned}
 \mathcal E(g)=E_\nu\inf_{A}\bigg\{&
       \sum_i\Big|\partial_{\theta_i}g-
                s_i'\cdot\sum_{j:c_{ji}\ne0} c_{ji} A_{j,h_i}\Big|^2\\
    &+\sum_j\left(K^{-3}\sum_{h\in I_j}|A_{j,h}|^2
       +K^{-1}\sum_{h,h+1\in I_j}|A_{j,h+1}-A_{j,h}|^2\right)\bigg\}.
                                                                         \tag{3}
 \end{aligned}
$$
这里只计碰到所选切口的窗，$s_i'=\partial_{\theta_i}s_i$。在每个自旋构形上对二维向量 $A_{j,h}$ 作有限维最小化，无须它们本身是某个势的导数。系数项是按 $K$ 格为单位的一维 $H^1$ 范数平方乘 $K^{-2}$。例如整张磁窗的一个分量取常系数，代价至多 $C K^{-2}$。无跨切口报告时 (3) 恢复普通转角能量。

存在只读所选层及跨切口窗全部支撑的光滑 $g$，取值不超出 $F$ 的闭凸包，满足
$$
       \boxed{\qquad
       E_\nu[g\mid H_{As}]=E_\nu[F\mid H_{As}],\qquad
       \mathcal E(g)\le \frac{C_\beta}{m^2}(D-P).
       \qquad}                                                        \tag{4}
$$
常数不依赖报告数、相互重叠次数、磁场单位和报告数值。$g$ 允许依赖给定的报告作为参数。

## 连续的切口预测

所有跨切口窗按 (1) 及其独立噪声扩充模型。切口 $t$ 上的全部 $(\lambda_j,T_j(t))$ 记为 $B_t$。同一张窗在两处相邻切口均有贡献时，
$$
      T_j(t+1)=T_j(t)+2\sqrt{\lambda_j}
                                      \sum_{i:h_i=t+1} c_{ji}s_i .
$$
令 $U_t$ 包含第 $t$ 层自旋和 $B_t$。给定 $U_t$ 后内外独立。另在跨切口的每条最近邻边 $e=(i,k)$ 上按[活动切口](../pressure/diffusion.md#二活动切口的精确能量)加上
$$
        W_e=\sqrt{\beta\alpha}\,s_i+
                      \sqrt{\beta/\alpha}\,s_k+N_e,\qquad 1\le\alpha\le2 ,
$$
$N_e$ 为独立标准二维高斯。给定 $C_{t,\alpha}=(B_t,(W_e)_e)$，由消边及报告分解，内外再次独立。一张以后才开始横跨的报告所用辅助变量仅由右侧自旋和独立随机数产生。一张已经横跨且仍会横跨的报告只需上面的更新式。于是有两条预测关系
$$
       F-U_t-C_{t,\alpha},\qquad F-C_{t,\alpha}-U_{t+1}.
$$
第二条对任意更远的 $U$ 也成立。给定 $H_s$ 后 $F$ 与全部这些记录独立，给定每次切口记录后 $F$ 与 $H_{As}$ 条件独立。分离性在两模型混合下保持，因为标签只涉及外端之后的报告。

记 $q_t=\operatorname{Var} E[F\mid U_t]$，
$f_{t,\alpha}=E[F\mid C_{t,\alpha}]$，所有期望均按扩充的 $\nu$。置 $q_j=P$ 对 $j>m$。预测关系与[边精度微分式 (4)](../pressure/diffusion.md#二活动切口的精确能量)给出
$$
 \begin{aligned}
     P\le q_{t+1}\le \operatorname{Var} f_{t,\alpha}
                    &\le q_t\le D,\\
     \int_1^2 E\sum_e |\nabla_{W_e} f_{t,\alpha}|^2\,d\alpha
                    &\le 2(q_t-q_{t+1}).                             \tag{5}
 \end{aligned}
$$
边精度微分时先固定 $B_t$，它的边缘不依赖 $\alpha$。给定 $C_{t,\alpha}$ 后 $F$ 与每个右端自旋的协方差为零，故该微分式原样适用。

## 撤去辅助变量

取
$$
       g_t(\sigma)=\int_1^2 E[f_{t,\alpha}\mid\sigma] \,d\alpha,
            \qquad g=m^{-1}\sum_{t=1}^m g_t .
$$
切口分离即给 (4) 第一式。对 $g_t$ 关于原角微分，边记录用普通平移导数，报告记录用 (2)。因此
$$
   \partial_{\theta_i}g_t=b_{it}
       +s'_i\cdot\sum_{j\text{ 跨 }t} c_{ji}
            (a_{jt}^0+\varepsilon_{t,h_i}a_{jt}^1),\qquad
   \varepsilon_{t,h}=2\mathbf1_{h\le t}-1,
$$
其中
$$
      a_{jt}^u=\int_1^2 E[Z^u_{jt}f_{t,\alpha}\mid\sigma] \,d\alpha,
                   \qquad u=0,1 .
$$
$b_{it}$ 只在第 $t,t+1$ 两层，链式法则和 (5) 给
$\sum_i E|b_{it}|^2\le C_\beta(q_t-q_{t+1})$。对固定有限表，报告辅助密度关于原角的各阶导数在局部可积，源自 (1) 的指数尾及条件高斯矩；边记录给有界信号的高斯卷积。故条件积分光滑且微分合法。

给定原角，各报告的 (2) 相互独立，拼出的向量条件协方差算子至多为一。Bessel 界和 Jensen 给
$$
   \sum_{j,u} E|a_{jt}^u|^2
        \le \int_1^2 E\operatorname{Var}(f_{t,\alpha}\mid\sigma)
                                                     \,d\alpha
        \le q_t-q_{t+K}.                                             \tag{6}
$$
第二步中，$U_{t+K}$ 与 $C_{t,\alpha}$ 没有共用任何报告辅助变量，给定原角后独立。故将 $f_{t,\alpha}$ 先投到原角，再投到 $U_{t+K}$，等于 $E[F\mid U_{t+K}]$。当 $t+K>m$ 时改用 $H_{As}$。这解释了 (6) 中仅付出跨度 $K$ 的损失。求和得 $\sum_{t,j,u} E|a_{jt}^u|^2\le K(D-P)$。

在 (3) 取
$$
       A_{j,h}=m^{-1}\sum_{t:\ j\text{ 跨 }t}
                   (a_{jt}^0+\varepsilon_{t,h}a_{jt}^1).
$$
第一行只余 $m^{-1}\sum_t b_{it}$，每点至多两项，故其平方和期望至多 $C_\beta m^{-2}(D-P)$。每窗至多横跨 $K$ 道切口，$|I_j|\le K+1$，由 Cauchy，
$$
     \sum_{h\in I_j}|A_{j,h}|^2
          \le C K^2 m^{-2}\sum_{t,u}|a_{jt}^u|^2,
 \qquad
     \sum_{h,h+1\in I_j}|A_{j,h+1}-A_{j,h}|^2
          \le 4m^{-2}\sum_t |a_{jt}^1|^2 .
$$
代入 (6) 即得 (4)。

## 可用的动力学条件

若对这些壳变量有
$$
             E_Y\operatorname{Var}_{\nu_Y} g
                          \le C_* E_Y\mathcal E(g),
$$
允许 $g$ 依赖所用报告，至少覆盖上述构造，则
$$
      E_Y P\le\frac{C_\beta C_*}{m^2+C_\beta C_*}\,E_Y D .
$$
因此只要在[全表真实平均](variance.md#只在实际全表检验的形式)的尺度和极限顺序内 $C_*=o((s/a)^2)$，即可得任意幂屏蔽。若先平均仅对构造的 $g$ 验证，不需让不等式覆盖按表任意择取的全部变量。也可在每张表上先用 Poincaré 常数，再对多个分开的子段如[奇偶热浴的尾界](bath.md#单张全表的快速衰减)处理。此时在大段的固定壳区用 (3) 计入其全部跨切口窗，对子段可把未使用的系数设为零，子段之间须各留 $O(K)$ 层余量。

(4) 的能量并非未经修正的全格角扩散。若只将 $A$ 项用普通梯度估计，一张窗会多出 $K^2\sum_i c_{ji}^2$，多张还可能积累重叠。对 $a^{-\Delta+o(1)}$ 的磁单位及固定物理宽度，单窗这一因子已有 $K^{2\Delta-1+o(1)}$。上面保留了一维修正以免要求在格距极限中消去这项代价。
