# 远记录的信息导数与平面局部能量

**研究推导，待复核。** 沿用[真图与外记录](external.md)的全部磁聚点。用[两侧条件分隔](../pruning/board.md#有限预测)、[局部真图一阶](../pruning/first.md)和[能量总量](../pruning/mass.md)。本页把信息导数识别成同一个局部 Dirichlet 型的两槽配对。全程使用真磁记录，不预设该型满足扩散链式法则。

## 结论

零时中面芽记为 $X$，热生成元为 $H\ge0$，$\mathscr E=\operatorname{Dom}H^{1/2}$。用 $Q_h$ 记[正型 (1)–(2)](../pruning/first.md#真图的预测)，符号约定为向上增高 $th$ 时预测平方的一次项是 $2t Q_h$。先对紧支光滑实 $h$。记 $Q_1(f,g)=\langle H^{1/2}f,H^{1/2}g\rangle$。外记录 $Z$ 只读高于 $d>0$ 的有界区域及独立随机数。置
$$
        J_Z(g)=I(\mathcal M(\{z<g(x)\}):Z),\qquad
        \mathcal D_Z(h)=\left.\frac{d}{dt}J_Z(th)\right|_{t=0}.
$$
对 $h=1$ 直接用[竖移的可微性 (2)](vertical.md#共同律)。

若 $Z$ 取有限个值，令 $f_i=E[\mathbf1_{\{Z=i\}}\mid X]$。则
$$
    \boxed{\quad
       \mathcal D_Z(h)
         =\lim_{\lambda\downarrow0}\sum_i Q_h(f_i,\log(f_i+\lambda)).
       \quad}                                                       \tag{1}
$$
$h\ge0$ 时各项均非负并单调增加。每个 $\sqrt{f_i}\in\mathscr E$，且
$$
              4\sum_i Q_h(\sqrt{f_i},\sqrt{f_i})
                                      \le \mathcal D_Z(h)
                                    \qquad(h\ge0).                  \tag{2}
$$

对任意外记录 $Z$，把它用递增有限分割 $Z_m$ 读出，分割生成同一完备事件域。则 $\mathcal D_{Z_m}$ 是递增的正测度，其极限为 $\mathcal D_Z$。所有这些测度均对切向面积绝对连续，且
$$
    \boxed{\qquad
            \int_{\mathbb R^2} d\mathcal D_Z
              =\mathcal D_Z(1)\le C d^{-C}.
         \qquad}                                                    \tag{3}
$$
特别是从下半空间向上移动得到的全部信息变化都由紧支局部速度测出。

## 正型的两份条件副本

设 $0\le h$，$t>0$。记 $X_t$ 为图 $z=t h(x)$ 上的芽，$\Pi_t$ 为其条件投影。对 $f,g\in\mathscr E$，
$$
       \lim_{t\downarrow0}
             \frac{\langle f,g\rangle-\langle\Pi_t f,\Pi_t g\rangle}{2t}
                                       = Q_h(f,g).                  \tag{4}
$$
说明从[局部 Markov 形式](../pruning/markov.md#实际条件投影)中只取不需 W 的形式极限。$X$ 在图下侧开域中可读，$\Pi_t f$ 也是给定图上侧开域的预测。对 $f=E[F\mid X]$，$F$ 为正时间余量的光滑磁词，若 $\vartheta$ 为中面反射，则 $\Pi_t f=\Pi_t\vartheta F$，先给 $X$ 即可。把图和词一起反射，(4) 正是[向下的真图导数](../pruning/first.md#真图的预测)。一般 $f$ 用二次型上界
$$
     0\le\|f\|_2^2-\|\Pi_t f\|_2^2
         \le\langle f,(1-e^{-2t\|h\|_\infty H})f\rangle
         \le 2t\|h\|_\infty Q_1(f,f).
$$
中间不等式来自上侧开域包含水平面 $t\|h\|_\infty$ 以上的开域。所用光滑磁词预测在 $\mathscr E$ 中稠密。确实先在 $L^2(X)$ 中稠密，再统一向上移一段固定正时间，得到图范数中的逼近，最后令时间降至零。常速度一也直接给 (4)。

将 $X$ 在给定 $X_t$ 后按同一律独立重抽为 $X'$。式 (4) 的商就是
$$
        (4t)^{-1} E[(f(X)-f(X'))(g(X)-g(X'))].
$$
对 $h=1$，取 $f=g$ 时此商的一致有界与 $f\in\mathscr E$ 等价，直接用 $H$ 的谱。故实 Lipschitz 函数作用于实 $f\in\mathscr E$ 保持该域。又由[能量密度 (6)](../pruning/first.md#正性密度和连续性)及[总量 (1)](../pruning/mass.md#结论)，对 $\mathscr E$ 上全部实 $f,g$ 有
$$
              Q_h(f,g)=\int h e_{f,g},\qquad
                       \int e_{f,g}=Q_1(f,g).
                                                                    \tag{5}
$$
从磁词延拓时只须用
$\int|e_{f,g}|\le Q_1(f,f)^{1/2}Q_1(g,g)^{1/2}$，由逐点正性可得。对一般向量只主张密度可积。

## 镜反两侧之差

令 $F$ 为上端真输入的实函数，$|F|\le1$，$f=E[F\mid X]$。私有随机数可在给定真输入后先平均。因有正时间余量，$f=e^{-(d/2)H}v$ 且 $\|v\|_2\le1$。置
$$
                a=\Pi_tF,\qquad b=\Pi_t\vartheta F=\Pi_t f.
$$
有
$$
   \|a-f\|_2+\|b-f\|_2=O(\sqrt t),\qquad
                         \|a-b\|_2=o(\sqrt t).                     \tag{6}
$$
第一项中，$a$ 是图下域给出的预测，$f$ 是水平下域的预测，用水平上移 $t\|h\|_\infty$ 夹住即可，$f$ 的热余量给出线性平方差。$b$ 的界来自 (4)。

为证第二项，取二值记录 $Z_\eta$，给定真场取两个值的概率为 $(1\pm\eta F)/2$，$0<\eta\le1/2$。置
$$
       \phi_\eta(r)=
            \tfrac12(1+\eta r)\log(1+\eta r)
                    +\tfrac12(1-\eta r)\log(1-\eta r).
$$
$J_{Z_\eta}(th)$ 在扣去同一边缘项后为 $E\phi_\eta(a)$，在 $-th$ 时由反射为 $E\phi_\eta(b)$，零时为 $E\phi_\eta(f)$。在 $[-1,1]$ 上
$|\phi_\eta''-\eta^2|\le C\eta^4$。$E[a\mid X]=f$，而 $E[f\mid X_t]=b$，所以两次以条件均值为中心的 Taylor 余项给
$$
  E[\phi_\eta(a)+\phi_\eta(b)-2\phi_\eta(f)]
       =\tfrac{\eta^2}{2}
            (\|a\|_2^2+\|b\|_2^2-2\|f\|_2^2)+O(\eta^4 t).
$$
因 $E[ab]=E[F\vartheta F]=\|f\|_2^2$，括号恰为 $\|a-b\|_2^2$。左侧按[图下信息的两侧展开 (1)](external.md#图形与上端)为 $o(t)$，常速度一用[竖移 (2)](vertical.md#共同律)。先令 $t\downarrow0$，后令 $\eta\downarrow0$，即得 (6)。这一论证适用于任意有界的上端真测试。

关键配对不需要任意中面测试也有同样的镜反差。对 $g\in L^2(X)$，
$$
           E[(a-b)g]
              =\langle f,g\rangle-\langle\Pi_t f,\Pi_t g\rangle .   \tag{7}
$$
确实 $g$ 可在图下开域中读出，而 $a$ 就是给图下开域的预测。第二项只用 $\Pi_t$ 为正交投影。

## 信息导数

先设有限记录 $Z$ 的每个条件概率 $F_i$ 有正常数下界。取 $\phi(r)=r\log r$，对每一项用 $F=F_i$。$a,b,f$ 都在同一正区间内。由 (6)，
$$
     E[\phi(a)-\phi(b)]
       =E[(a-b)\phi'(f)]
          +O\big(\|a-b\|_2(\|a-f\|_2+\|b-f\|_2)\big)
       =E[(a-b)\phi'(f)]+o(t).
$$
$\phi'(f)\in\mathscr E$。两侧除以 $2t$，用 (7)、(4)，再对各项求和，得到 $\mathcal D_Z(h)=\sum_i Q_h(f_i,\log f_i)$。常数的配对为零。

对一般 $m$ 值记录，给每个值的概率增加 $\lambda$ 再除以 $1+m\lambda$。固定 $t$ 的信息收敛到原信息。由 (1) 所用的[统一一次余项](external.md#图形与上端)或[常速余项](vertical.md#共同律)，在原点的一阶导数也收敛，只要先固定差商，再送 $\lambda\downarrow0$，最后送步长到零。左边逼近所得配对和为
$(1+m\lambda)^{-1}\sum_i Q_h(f_i,\log(f_i+\lambda))$。由 (4) 的两副本式，各项对 $h\ge0$ 非负，且随 $\lambda$ 下降单调增加，故 (1) 成立。有号 $h$ 作两个光滑非负函数之差即可。

对 $r,s\ge0$，
$$
       (r-s)(\log(r+\lambda)-\log(s+\lambda))
                 \ge4(\sqrt{r+\lambda}-\sqrt{s+\lambda})^2.
$$
在 (4) 中先用 $h=1$ 得各个 $\sqrt{f_i+\lambda}$ 的能量一致有界，所以 $\sqrt{f_i}\in\mathscr E$。沿 $\lambda\downarrow0$ 在 $\mathscr E$ 弱收敛，由 $Q_h$ 正且在此空间有界得到 (2)。再用 (5)，(1) 的每一项都给递增的绝对连续正测度，在常速度一处已有总质量上界。单调收敛给有限记录的 (3)。

最后，若 $Z'$ 可由 $Z$ 私有生成，对 $t>0$、$h\ge0$ 有
$$
      J_{Z'}(th)-J_{Z'}(0)\le J_Z(th)-J_Z(0).
$$
这是嵌套两域的信息链式及数据处理。故 $\mathcal D_{Z_m}$ 递增，常速度也相同。递增分箱时每个固定参数的信息收敛，再用同一差商和统一余项，导数收敛。对密度取单调极限，得一般的 (3)。尚未将 (2) 提升为等式，后者需要排除有限增量在稀有事件上的耗散。
