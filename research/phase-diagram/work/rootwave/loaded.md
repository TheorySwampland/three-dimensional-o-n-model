# 倾斜开路在剩余内轴上的层谱

研究推导，待复核。三维最近邻单位球面，$N\ge3$。取平面 $P$ 上的同面实场 $hX$ 与沿时间轴的化学势 $\mu$，$0<h\le1$，$\mu>0$，另取一根与 $P$ 垂直的单位轴 $U$。先固定周期横截面，在无限时间柱上用首向量的局部读数，再送横宽趋于无穷。记
$$
       M=\partial_h\mathcal P(\mu,h),\qquad
       j=\partial_\mu\mathcal P(\mu,h),\qquad
       F_l=\sum_{y\in\mathbb Z^2}\langle U_0 U_{(l,y)}\rangle_{\mu,h}.
$$
这里 $\mathcal P$ 为[同面联合压强](biased.md#体压强的导数与一阶跳跃)，局部读数可为复数，勿将带偏移的原自旋律当作概率。$F_l$ 仍然非负，且绝对可和。下列主恒等式在周期横宽取极限以前也成立，横向层和改用周期位移，压强用每面积对数首值。

## 一份正谱和两份导数

有正测度 $\omega$ 及其支撑下端 $\tau$，使
$$
 \begin{aligned}
    F_l&=\int e^{-b|l|}\,d\omega(b),\qquad
              \tau\ge\max\{c h,\mu+c h^2\},\\
       \frac M h&=\sum_l e^{\mu l} F_l
               =\int \frac{\sinh b}{\cosh b-\cosh\mu}\,d\omega(b),\\
       \frac{2 j}{h^2}&=\sum_l l e^{\mu l} F_l
            =\int\frac{\sinh b\,\sinh\mu}{(\cosh b-\cosh\mu)^2}
                                \,d\omega(b).
 \end{aligned}                                                       \tag{1}
$$
允许 $b=\infty$，指数在 $l=0$ 取一，积分核按连续极限。第二个积分给出的 $j$ 是**整个压强**的偏移导数，在右端求和时没有再对 $\omega$ 微分。常数在正紧温区和有界偏移上统一。$\tau$ 是剩余实轴 $U$ 的时间质量，通常不同于平面 $P$ 内插入 $Y$ 的质量。

因此当 $j>0$ 时，
$$
      \boxed{\qquad
           \cosh\tau-\cosh\mu
                    \le \frac{h M\sinh\mu}{2 j},
            \qquad
           \tau-\mu\le \frac{h M}{2 j}.
        \qquad}                                                      \tag{2}
$$
若 $g(\mu)=\mathcal P(\mu,0)>0$，则充分小的 $h$ 上 $j\ge g(\mu)/(2\mu)$，由凸性 $j\ge(\mathcal P(\mu,h)-P(h))/\mu$ 和 $\mathcal P(\mu,h)\ge g(\mu)$ 即得。故 $\tau\to\mu$，且
$$
                  c h^2 \le \tau-\mu\lesssim_{\beta,\mu} h M .
$$
若该偏移背景中的弱场响应 $M/h$ 有界，隙与 $\mu$ 的差上下皆为 $h^2$ 的常数倍。这里没有对该响应预设有界性。

## 极限以前的端点

在时间自由的长方柱取原格点的实场配对图，允许时间半边两端都是完整实场。由[定向场腿路](termination.md#自由时间柱的实际开路)，每条开路的场因子恰为 $h^2\cosh(\mu l)$，$l$ 是有向的两端时间差，任一方向均可。对每对格点 $a,b$，以两种方向都计的场腿路数，其期望为
$$
            h^2\cosh(\mu(t_b-t_a))\langle U_aU_b\rangle_{\mu,h}.
                                                                    \tag{3}
$$
这是因为指定两枚场腿后，若它们相连，可把颜色换到剩余实轴。相反，两个 $U$ 标签只能互连，所有其余路、闭圈和分母的权不变。相同位置的零步配对也保留有序的两种选择。此式不用额外的正交**平面**，第三根实轴已经足够。

设柱体积为 $V$，$p_V$ 为每点对数配分。沿用[倾斜磁化的端点导数 (4)](../../../ising-to-o-n/work/large-charge/detachment.md#两种读数来自同一条开路)，结合 (3)，有
$$
 \begin{aligned}
   \partial_h p_V &=\frac hV
        \sum_{a,b}\cosh(\mu(t_b-t_a))\langle U_aU_b\rangle_{\mu,h},\\
   \partial_\mu p_V&=\frac{h^2}{2V}
        \sum_{a,b}(t_b-t_a)\sinh(\mu(t_b-t_a))
                                         \langle U_aU_b\rangle_{\mu,h}.
 \end{aligned}
$$
偏移导数中闭圈没有贡献，因为时间方向自由，任意闭圈净时间差为零。原文用于 XY 的开路增量单调性没有在这里使用。

为说明极限与和式可换，对固定 $a$，(3) 在格距至少为 $r$ 的所有 $b$ 上的和至多 $C e^{-c h^2 r}$。确实只要从 $a$ 选择一根有向场腿，按该腿走至少 $r$ 步，再用[起点总质量与逐步终止 (3)](termination.md#自由时间柱的实际开路)。这个界同样控制在时间差上再乘任意固定次数幂后的尾，前因子可依赖 $h$。局部读数的收敛用[相同邻域的近似 (4)](biased.md#局部收敛与指数尾)，先送时间长度再送横宽，或用正场的首投影和同一局部界。对固定正场的导数也可由[复域 (1)](biased.md#联合复域与柱隙)正规族直接取极限。按时间反射并把 $P$ 上的角反号，$F_l=F_{-l}$，所以可把两式中的双曲函数都换成 $e^{\mu l}$。

## 由层谱读距离

在有限横截面把 $U$ 的层和除以 $\sqrt A$，乘到首向量上。对首值归一后的正自伴时间转移取谱，给出 (1) 的首行。谱向量属于 $U$ 奇子空间，故[全谱隙](biased.md#联合复域与柱隙)和[剩余隙](termination.md#结论)同时适用。在 $[0,1]$ 的谱坐标 $r=e^{-b}$ 上，总质量 $F_0$ 由 (3) 有界，全部矩在横宽极限中收敛，所以弱极限存在并保留所述支撑。几何级数求和即得 (1)。

定义概率
$$
     d\gamma(b)=\frac hM\frac{\sinh b}{\cosh b-\cosh\mu}\,d\omega(b),
            \qquad Y(b)=\frac1{\cosh b-\cosh\mu}.
$$
则 $\mathbb E_\gamma Y=2j/(hM\sinh\mu)$，取支撑上界并用 $\cosh$ 凸性即得 (2)。另对每个 $|v|<\tau$，
$$
    \sum_l e^{v l}F_l
       =\frac M h\mathbb E_\gamma
          \frac1{1-(\cosh v-\cosh\mu)Y}
       \ge\frac M h
          \left[1-\frac{2j(\cosh v-\cosh\mu)}{hM\sinh\mu}\right]^{-1}.
                                                                    \tag{4}
$$
这里用了 Jensen，$v<\mu$ 时同样有凸性。取 $v=0$ 时左边为实际偏移下正交于 $P$ 的剩余磁化率。未证明该谱的端点权有与 $h$ 无关的下界。零偏移处的[切面与端点原子](pole.md)使用未偏移的同场四点比较，不能直接用于同面非零偏移。
