# 热磁场的可见质量与各电荷的谱底

**研究推导，待复核。** 此页给出三维 XY 版[同列质量和磁化率](https://github.com/TheorySwampland/research-atlas-cache/blob/dc8761a63bb01d48126b29ed0339e6cfc98ef2c3/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/limit.md)的条件结论。用[唯一调温](inversion.md)固定真实原格指数率，另用一项可检验的磁谱条件控制着眼的部分。相对 Ising 论证，没有借用[分隔面估计](https://github.com/TheorySwampland/research-atlas-cache/blob/dc8761a63bb01d48126b29ed0339e6cfc98ef2c3/problem/0013-three-dimensional-ising-limit/attempt/20261212-ising-cft-independent/surface.md)中有符号实场的协方差比较。XY 的[逐键恢复有反例](../../../ising-to-o-n/work/large-charge/positivefailure.md)。

## 同一格距和磁单位

取任意 $R\to\infty$，$a=1/R$，$X_R=\sum_{|x|_\infty\le R}G_{\beta_\chi}(x)$。全格自由态温度可沿列变化，$0<\beta_R<\beta_\chi$，$m_R=m(\beta_R)$。假定
$$
                  Rm_R\longrightarrow\mu\in(0,\infty).
$$
例如取 $\beta_R=\beta_R(\mu)$。用 $G_R=G_{\beta_R}$ 记本温度点积，$\chi_R=\sum_xG_R(x)$。下面选临界磁单位，
$$
 \Phi_R(f)=\frac{\sum_x f(x/R)s_x}{\sqrt{R^3 X_R}},
 \qquad \nu_R=X_R^{-1}\sum_x G_R(x)\delta_{x/R},
 \qquad B_R=\frac{\sum_x x_t^2 G_R(x)}{2 R^2 X_R}.
$$
与[临界非高斯列](../current/start.md#一条可直接使用的临界列)的差仅在 $R^3$ 改成 $\lfloor R\rfloor^3$，两者之比趋一。$\nu_R$ 为复磁场的位移测度，单色取其一半。

临界磁场已有极限的列内可再取子列，使热态 $\Phi_R$ 在强 Schwartz 对偶上按律及全部矩收敛。可同时保留[单流 Ward 插入](../current/start.md#一条可直接使用的临界列)。沿任何这样取得热磁极限 $\Phi$ 的列，$\nu_R$ 弱收敛到有限正测度 $\nu$，且有
$$
 \begin{aligned}
 \mathbb E[\Phi^b(f)\Phi^c(g)]
    &=\frac{\delta_{bc}}2\int\nu(dy)\int f(x)g(x+y)\,d^3x,\\
 \chi_R/X_R&\to\nu(\mathbb R^3),\qquad
 B_R\to B=\tfrac12\int y_t^2\,d\nu(y).
 \end{aligned}                                                       \tag{1}
$$
在 $\|\operatorname{Im}p\|_1<\mu$ 的每个紧子集有
$$
               \widehat G_R(p/R)/X_R\longrightarrow \widehat\nu(p)
$$
的全部导数一致收敛。对所有磁阶，反射正性、平移、立方对称、内部 $O(2)$ 与跨组配对上界传至极限。

证明先取 $0<\mu_0<\mu$，丢弃有限个初项。由[层谱](inversion.md#整层谱的原子)，沿每个方向的整层和是 $v^{|n|}$ 的正混合，$0\le v\le e^{-m_R}$。每个几何分布的归一两侧尾至多 $2v^l$，故
$$
    \sum_{|x|_\infty\ge l}G_R(x)\le6 e^{-m_R l}\chi_R\quad(l\ge1).
$$
取 $l=\lceil4R/\mu_0\rceil$，用 $G_R\le G_{\beta_\chi}$ 与[固定倍率盒和](../../../ising-to-o-n/work/infrared/scale.md)，得 $\chi_R\lesssim_{\mu_0} X_R$。因而 $\nu_R$ 紧且有任意低于 $\mu$ 的指数矩一致界。磁场紧性及全矩传递按[欧氏磁场的 Hermite 选择](../../../ising-to-o-n/work/os/field.md#一致矩和强对偶选择)，只需逐色 Wick 上界和紧盒二阶矩，由增边至临界得到。对 $f,g$ 用 Riemann 和得 (1) 第一式，积窗测试确定 $\nu$，例如令 $f$ 趋紧支近似恒等核。于是原热磁收敛列上 $\nu_R$ 已收敛，指数尾给余下结论。格点反射和跨组界只用[同一温度的两种比较](../../../ising-to-o-n/work/os/cluster.md)，故不要求 $\beta_R$ 固定。

## 一个二阶矩与一个层谱检验

在上述收敛列上，下列条件等价。

* $B>0$。
* 存在两枚支撑相隔正距的非负紧支光滑磁窗，使同色协方差的极限严格正。
* 对某个 $d>0$ 有
  $$
       \liminf_R R^3 G_R(\lfloor dR\rfloor e_t)/X_R>0 .           \tag{2}
  $$
* $\Phi$ 的半空间反射 Hilbert 空间中单磁场有非零向量。

这时 (2) 对每个固定 $d>0$ 成立，每个固定有界物理盒内的位移都有 $G_R(x)\ge c_{\rm box} X_R/R^3$。确实，$B>0$ 等价于 $\nu$ 在原点以外有质量，由立方对称及 (1) 即得相离协方差等价式。相离协方差与[坐标压缩](../../../ising-to-o-n/work/infrared/scale.md#自由态与两个方向的反射)给 (2)。轴向在 $dR/2$ 有 $C_d X_R/R^3$ 上界，用 $g_R$ 的对数凸性传给任意固定正倍数处的下界，再用一范数下夹即可。这也给任意非零非负正时间窗与其反射窗之间的正读数。仅有接触协方差时这些配对全为零。

若所用临界列的位移测度在原点无原子，上述条件还等价于
$$
                       \liminf_R \chi_R/X_R>0 .                   \tag{3}
$$
理由是 $G_R\le G_{\beta_\chi}$ 使 $\nu$ 也无该原子。可用[双向复返列](../bound/selection.md)或[普通纪录](../../../ising-to-o-n/work/xy-cft/drift/record.md#全部前缀)满足无原子前提。没有从临界非高斯定理单独推出 (3)。在 $B>0$ 时，令 $\xi_{2,R}^2=\sum_x x_t^2 G_R(x)/(2\chi_R)$，则 $\xi_{2,R}/R\to\sqrt{B/\nu(\mathbb R^3)}\in(0,1/\mu]$，上界由几何混合的半二阶矩 $v/(1-v)^2$ 得到。

将 $\rho_{\beta_R}$ 取为[整层谱](inversion.md#整层谱的原子)。把
$$
         \frac1{X_R}\frac{1+v}{1-v}\,d\rho_{\beta_R}(v)
$$
按 $E=-R\log v$ 推前到 $[0,\infty]$，$v=0$ 对应 $\infty$，记所得测度为 $\sigma_R$。则沿同一列有弱收敛 $\sigma_R\Rightarrow\sigma$，$\operatorname{supp}\sigma\subset[\mu,\infty]$，且
$$
 \boxed{\quad
 \nu_t(dt)=\sigma(\{\infty\})\delta_0(dt)
     +\int_{[\mu,\infty)} \frac E2 e^{-E|t|}\,d\sigma(E)\,dt,
 \qquad
 B=\int_{[\mu,\infty)} E^{-2}\,d\sigma(E).
 \quad}                                                             \tag{4}
$$
这里 $\nu_t$ 是时间坐标边缘。确实 $\sigma_R$ 总质量为 $\chi_R/X_R$，每个分量的归一特征函数为
$$
 \left(1+\frac{\sin^2(p/(2R))}{\sinh^2(E/(2R))}\right)^{-1}
                    \longrightarrow\frac{E^2}{E^2+p^2}.
$$
对 $E\ge\mu_0$ 一致，$\infty$ 处取一。右侧的积分确定有限测度，因为在 $p=0$ 的所有偶阶 Taylor 系数给 $E^{-2}$ 在紧区间上的全部矩，含总质量。此即 (4) 与原列唯一性。该方法亦见[临界角偏移的时间边缘](../../../ising-to-o-n/work/large-charge/mass.md#时间边缘的谱与小压强时的磁化率)。

设 $B>0$，定义
$$
          M=\inf\operatorname{supp}(\sigma|_{[\mu,\infty)}) .
$$
则 $\mu\le M<\infty$。原格轴向质量与极限可见质量相等，当且仅当对每个 $\epsilon>0$，
$$
       \liminf_R \sigma_R([0,\mu+\epsilon])>0.                     \tag{5}
$$
这由弱收敛的开闭集界即得。一个更强、只读一个数的充分条件是 $\liminf_R R a(\beta_R)/X_R>0$，因为原子在 $R m_R$ 处，其质量为 $a(\beta_R)\coth(m_R/2)/X_R$。此条件还给 $B>0$。若不预先知道原子保留，可用长程矩
$$
 M^{-2}=\lim_{k\to\infty}
    \left(\frac{1}{(2k)!}\int y_t^{2k}\,d\nu(y)\right)^{1/k}
$$
读出 $M$。此式是先取热磁场极限后才令 $k$ 增大。

## 不借用粒子极点的谱底

以下 $B>0$。在 $\Phi$ 生成的正时间反射 Hilbert 空间中，$H$ 表沿 $t$ 的连续转移生成元，$q$ 为内部旋转的整数荷。则
$$
 \boxed{\begin{aligned}
       \inf\operatorname{spec}(H|_q)&=|q|M &&(q\ne0),\\
       \inf\operatorname{spec}(H|_{q=0,\,\Omega^\perp})
           &=2M .
 \end{aligned}}                                                     \tag{6}
$$
第二式分别限制到内部反射偶、奇两部仍成立。这些是谱下确界，未断言有孤立质量壳。

取反射 $\vartheta$，平移记为 $\mathcal T_u$。正时间磁多项式按 $\mathbb E[(\vartheta\bar F)G]$ 取商完备。$\mathcal T_{u e_t}$ 在此型上对称，由对半步平方非负，由对数凸及通常二阶矩一致界为收缩。全矩测试连续性给强连续，因而是 $e^{-uH}$，$H\ge0$。由逐色矩界的次高斯尾，磁窗多项式已在各有限维读数的 $L^2$ 中稠密，可得到整个正时间磁记录的反射空间。

对任一非零、非负的紧支正时间光滑磁窗 $f$ 及 $Z(f)=\Phi^1(f)+i\Phi^2(f)$，有
$$
         -\lim_{u\to\infty}u^{-1}\log (Z(f),e^{-uH} Z(f))=M .     \tag{7}
$$
其上界读数为 $C_f e^{-Mu}$，由 (4) 在固定宽度时间区间求和。给出反向所需的横向定位。因 $f$ 在一个小盒上有正下界，由 (1)，该读数至少为常数乘
$$
       \nu\big(\{|y_\perp|_\infty\le r,\ y_t\in[u+b,u+b+r]\}\big)
$$
对固定 $b,r>0$ 成立，时间中心取小盒中心的两倍。对任意 $\epsilon>0$，(4) 给这段时间的整层质量至少 $c_\epsilon e^{-(M+\epsilon)u}$。由立方对称和 (4)，$|y_\perp|_\infty>Lu$ 的总质量为 $O(e^{-MLu})$，取 $ML>M+\epsilon$。从半宽 $Lu$ 截到半宽 $r$，至少保留 $c_{r,L}(1+u)^{-2}$ 的比例。确实每个格点层的 $G_R$ 对两横坐标绝对值分别不增，矩形平均随边长不增；可在极限中使用，因为非零坐标切片由 (4) 都是零测集。故得到 (7)，甚至无需预先使用空间连续旋转。

将磁多项式投影到荷 $q$，即将磁窗写为 $Z,\bar Z$ 并取正负次数差为 $q$ 的单项式。对 $q\ne0$，[带标签复配对 (2)](../../../ising-to-o-n/work/loop/overlap.md#极点以内)中的每个配对至少有 $|q|$ 条跨反射组的边。对 $q=0$ 的中心化读数改用[实分量的跨组配对 (1)](../../../ising-to-o-n/work/os/cluster.md#结论)，至少两条跨组。各跨组边均由 (4) 付 $C_f e^{-Mu}$，组内边有有限矩。因此谱定理及稠密性给 (6) 中所有下界。

为证明取等，先令 $q>0$。沿一根空间轴将 $q$ 份 $Z(f)$ 分别平移 $0,L,\ldots,(q-1)L$ 再取乘积。固定 $u\ge0$，先送 $L\to\infty$，由跨组配对及空间边缘尾，其自配对趋于 $(Z(f),e^{-uH}Z(f))^q$，包含 $u=0$ 时的范数平方。若整个 $q$ 扇区的谱下确界为 $D$，各读数至多为初值乘 $e^{-Du}$，故 (7) 给 $D\le qM$。负荷由共轭。中性部改用 $Z(f)\overline{Z(f_L)}$ 的实部或虚部，分别减去均值。两种反射自配对的极限均为 $(Z(f),e^{-uH}Z(f))^2/2$，因同号复二点为零。遂得两种内部反射奇偶的等号。

上述谱论证在固定高温原格也成立，取一站 $z_x$ 代替 $Z(f)$，(7) 就是 $m(\beta)$ 的定义。因此格点各非零电荷的谱底均为 $|q|m(\beta)$。[键流定理](threshold.md)更给出一枚指定键对中性谱底的可见性。极限中 (6) 只在磁记录生成的空间上成立，尚不能把该等号直接赋给实际的局域流。
