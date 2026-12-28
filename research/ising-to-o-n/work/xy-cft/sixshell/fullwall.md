# 先按活动读盒内存在性，每只固定盒都给同一近满盒常数

**原格研究推导，待复核。** 沿用[活动高度](unit.md)，选择局部项时采用[低权的同一局部试验](../closure/width.md#将-ga1-的局部项取成同一份)，以便使用[一枚活动的两位置界](../closure/calibrate.md#内侧只留一枚)。本页取 $Z_w=|z_w|$。固定 $c_\chi>0$，记
$$
                       T_\chi=(8a c_\chi)^{-1}.
$$
在每个固定 $r>0$ 以 $rR$ 作物理单位，写 $C=[-1,1]^3,\ C_\theta=\theta C,\ S=\partial C$。$F_\psi(x)$ 为 $x$ 处的 $\psi$ 正底点给到 $S$ 的真实预测，$F_\psi^\theta$ 为在 $C_\theta$ 内的均匀平均，$G_\psi$ 是共轭远点预测，$d\mu_\psi^\theta=F_\psi^\theta G_\psi\,dP$。

## 结论

对任意 $b>0$ 有
$$
 \boxed{\qquad
    \lim_{\theta\uparrow1}\ \sup_{r>0}\ \limsup
         \mu_\chi^\theta
                  \{|F_\chi^\theta/T_\chi-1|>b\}=0 .
            \qquad}                                               \tag{1}
$$
这里没有再取 $r\to\infty$，上确界仍在原格及点制备极限以后。事实上对任意固定 $1/2<\theta<1$ 有
$$
 \begin{aligned}
   \lim\mu_\chi^\theta\{\theta^3 F_\chi^\theta/T_\chi>1+b\}&=0,\\
   \limsup\int(1-\theta^3 F_\chi^\theta/T_\chi)_+\,
                                               d\mu_\chi^\theta
                                   &\le C(1-\theta) .              \tag{2}
 \end{aligned}
$$
第二行常数与 $r,\theta$ 无关。这补足[近满盒校准](../closure/calibrate.md#假设与结论)在任意固定尺度的集中前提，使用该文两位置估计和已选试验，不调用其 (1)。

## 给子盒计数作预测

简记 $R'=rR$，令 $J_\theta=\sum_{|w|_\infty\le\theta R'} Z_w$，$\widehat J_\theta=E_P[J_\theta\mid S]$。每个固定 $\theta<1$ 最终都留出足够的真壁余量。由[活动分解 (1)–(2)](cubic.md#结论)和[同一份系数 (3)](unit.md#固定倍率下的一份实际列)有
$$
        \widehat J_\theta =
             Y_\theta+8\theta^3 a\sum_\psi c_\psi F_\psi^\theta
                       +E_\theta,\qquad
        \|Y_\theta\|_\infty=o(1),\qquad m(E_\theta)=o(a) .           \tag{3}
$$
在 $\theta$ 固定时逐项给活动用半宽 $(1-\theta)R'/32$ 的小壁。磁项上确界可相加，至多 $C_r R^3 d^{1/10}$。各余项的 $m$ 先在自己的小壁估计再传到 $S$，总误差至多 $C_{r,\theta}d^{\gamma+\kappa}$。最后对 $\tau_w W_3(t(R'))v$ 在共同单位取正底点和。$m$ 误差在当前小壁有界且趋零，平移后可统一传到 $S$。求和时的每格体积为 $(R')^{-3}$，用[紧内点位移](../pulse/cube.md#任意严格内点的混合式)即可换成积分。

还有确定数 $\epsilon_d=o(1)$ 使
$$
                      m((\widehat J_\theta-1-\epsilon_d)_+)=o(a).
                                                                    \tag{4}
$$
逐格将每项小于 $d^{1/10}$ 的部分全额支付，取 $\epsilon_d=C (R')^3 d^{1/10}$。其它各项至多一，有两项时按见证对数上盖超过一的量。按[两位置的见证 (8)](../closure/calibrate.md#内侧只留一枚)的证明，各分量给一处只读对数幂盒、概率至多 $d^{3\rho/4}$ 的见证，不同分量的见证相距大于 $d^{-\xi/2}$。给两只小壁分别作真二阶起步，在本壁四倍自由盒内同时切出，成本至多 $C (R')^6 d^{3\rho/4}=o(a)$。条件 Jensen 给 (4)。

在事件 $8\theta^3 a c_\chi F_\chi^\theta>1+b$ 上，(3) 中其它系数非负，故在该事件上
$$
      a F_\chi^\theta\le C_{b,\theta,\chi}
               \big((\widehat J_\theta-1-\epsilon_d)_++|E_\theta|\big).
$$
配 $G_\chi$ 即得 (2) 第一行。也可将 $\chi$ 换成整个轨道 $O$ 并用同一 $T_\chi$，因为轨道系数相同。

## 用外路径读有界幅度

写 $F^\theta=\sum_{\psi\in O} F_\psi^\theta$，$G=\sum_{\psi\in O}G_\psi$。本次取
$$
        X=F^\theta\,\mathbf1_{\{\theta^3 F^\theta\le 2T_\chi,\
                                          G\ge d^{-\gamma+\varepsilon}\}},
$$
其中 $\varepsilon>0$ 按[初壁费用](../closure/floor.md#在第一张真壁先截高度)预取充分小。由上段和[各非磁正底的真一阶](../activation/floor.md#真壁上的小一阶)，
$$
       \lim P[XG]=\lim P[F^\theta G]=|O|,\qquad
       0\le X\le C U,\quad PX\le C d^{\gamma-\varepsilon}.
                                                                    \tag{5}
$$
对第二个删项，可给每个内点自己的固定小壁再用真一阶近似，按位移的固定有限和逼近作平均，同[轨道和的低尾 (4)](../closure/calibrate.md#用同一段外路径)，不需该文的近满盒假设。给 $S$ 的 $m$ 费用有共同上盖，因 $X\le F^\theta$，各内点可在四倍自由盒中还原后统一切小盒，见[还原内点 (3)](../pairball/faithful.md#把远点收回到全部物理荷的外测)。

在 $8R'$ 壁用[正路径外端 (5)](../closure/calibrate.md#用同一段外路径) $V$，保持 $X$ 所在的实际内盒样本。此时
$$
   \limsup |P[X V(1-J_\theta)]|\le C(1-\theta).                      \tag{6}
$$
逐项核实原来[只留一枚 (7)](../closure/calibrate.md#内侧只留一枚)的使用条件。

* 存在一枚低权活动的证明只用 $m(X)\le C$、$PX\le C d^{\gamma-\varepsilon}$，$X$ 的上确界为 $O(U)$，与外行的配对有正下界。后者由 (5) 和固定小的外行精度给出。由 $U=d^{-\gamma+o(1)}$，两枚活动的同图上盖照旧。故在 $6R'$ 内计数的 (6) 左端为零。
* 对任一固定 $\zeta>0$，在 $(1+\zeta)R'$ 以外排除地方异常时，用 $X\le F^\theta$ 还原各内点。点到所读异常有固定正距，成本按原证明至多 $C_\zeta (R')^3 d^{1/8}=o(1)$。
* 对中间的 $\theta R'<|w|_\infty\le(1+\zeta)R'$，单项按[三次系数的费用 (8)](../closure/floor.md#单个三次系数的费用)，$X$ 的上确界只付 $C U$，且 $U|f|=1$。合计至多 $C(1-\theta+\zeta)+o(1)$。先送实际指标再让 $\zeta\downarrow0$。

至此各步常数在固定 $r,\theta$ 的极限后共同。$X$ 的群对称处理也可先用轨道和的群平均，远点的群平均与 $G$ 的 $m^*$ 差趋零。确实在大固定距离改用该处一只小壁上的实际正底和，群平均后由[实际点列的等变性](../extended/dual.md#真格对称和首层的选择)及[同点的壁比较](../extended/alphabet.md#一枚点的读法)只改变任意小的 $m$ 误差，按两壁切出给任意小的 $m^*$ 误差。不同远点方向在无穷远的行相同。因此 $V$ 在 $S$ 的预测距 $c G$ 至多 $C\sigma+o(1)$，$c\asymp1$，$\sigma$ 为任意小的固定外行精度。这里先在 $8R'$ 壁用[外行 (5)](../closure/calibrate.md#用同一段外路径)，再向内过一个固定倍率，$8^{-3}$ 收入 $c$。

在 (6) 将 $J_\theta$ 换成 $\widehat J_\theta$，等式逐格由真壁分隔成立。由 (4)–(5)，
$$
            m(X\widehat J_\theta)
              \le (1+\epsilon_d)m(X)+ C U\,o(a)\le C+o(1).
$$
所以 (6) 中换 $V$ 为 $cG$ 只损失 $C\sigma+o(1)$。此外 $P[XG(\widehat J_\theta-1)_+]\to0$，亦由 (4) 和同一上确界。令 $\sigma\downarrow0$，在余下的有界正部里按 (5) 恢复 $F^\theta$，得到
$$
          \limsup P[F^\theta G(1-\widehat J_\theta)_+]\le C(1-\theta).
                                                                    \tag{7}
$$

## 留回单荷

在 $\mu_\chi^\theta$ 下，$8\theta^3 a\sum_{\psi\ne\chi} c_\psi F_\psi^\theta$ 依概率趋零。事实上在 $\theta^3 F_\chi^\theta\le 2T_\chi$ 上按 $O(1)$ 乘异荷配对估计，其补集已有 (2) 第一行。同样在这份截断下 $E_\theta$ 的绝对均值为 $o(1)$，由 (3) 和 $m^*(G_\chi)\le C$。故 (7) 的正部在单荷律下换成 $(1-\theta^3 F_\chi^\theta/T_\chi)_+$，损失趋零。得到 (2) 第二行。由 $1-\theta^3\le3(1-\theta)$ 即得 (1)。

若采用任意给定的固定边长比例长方体，至少在[向外取最终单位](../pulse/shape.md#形状和体积常数)的读法中保留同一 $T_\chi$。本页的直接证明只对三边相等的盒使用，不预设任一真格长方体都有固定比例统一的上盖。
