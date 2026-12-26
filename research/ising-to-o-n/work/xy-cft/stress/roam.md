# 整面高水平必须同时看到一簇移动的内洞

**条件推导，研究推导待复核。** 三维临界自由 XY，设标准柱曲率一致有界。以第三坐标为时间，$\Pi$ 为过原点的完整格点平面，$p$ 为全格自由律。下面先只用曲率，随后接[缺盘面上的消失](../charge/puncture.md)。几何从开始就在格距 $1/n$ 的物理单位下指定。结论允许根据**整张实际角表**选择一批孔位，而非在取极限前指定某个固定孔位。

## 移动的读数

固定 $d>0$，取 $Q_{\lfloor dn\rfloor}$ 内任意一组边 $F_n$。对 $u\in n^{-1}\mathbb Z^3$，$u_3>4d$，令 $b_n(u)$ 为删除 $F_n+nu$ 的归一乘子
$$
      b_n(u)={\exp(-\sum_{e\in F_n+nu}\beta_\chi s_{e_-}\cdot s_{e_+})\over
                       E_p\exp(-\sum_{e\in F_n+nu}\beta_\chi s_{e_-}\cdot s_{e_+})},
       \qquad g_n(u)=E_p[b_n(u)\mid\Pi].
$$
连续实位置默认取最近格点，所有断言在紧集内与取整约定无关。记 $\Omega=\{u_3>4d\}$。给定任意紧集 $K\subset\Omega$、$0<\delta<|K|$，取 $E_n(\Pi)\subset K$ 为角表决定的可测集，要求体积至少 $\delta$。设事件 $D_n$ 只读 $\Pi$，且 $p(D_n)\to0$。

若对某个固定 $M<\infty$，在 $D_n$ 上都可选择上述 $E_n$ 使

$$
                   g_n(u)\le M\quad (u\in E_n),
$$

则对任意紧集 $K'\subset\Omega$ 有

$$
         \boxed{\quad
            E_p\big[\mathbf1_{D_n}\sup_{u\in K'}g_n(u)^2\big]\to0 .
         \quad}                                                     \tag{1}
$$

从而在任一移动镜像双孔 $b_n(v_n)\theta b_n(v_n)$ 增权下，$v_n\in K'$，除去概率趋零的样本，$D_n$ 一旦发生，则每个固定 $K$ 中**几乎全部比例**的孔位都给大于任意预定常数的单孔密度。按双孔增权解释为真实删边律时应取确定孔位，其归一化常数由[分离乘子 (2)](../smoothing/pair.md#反向比较的方向)夹在一与常数之间。

下面更一般地证明，只要在 $D_n$ 上有 $|E_n|\ge\delta$ 且

$$
        E_p\left[\mathbf1_{D_n}
              \int_{E_n(\Pi)} g_n(u)^2\,du\right]\to0                     \tag{2}
$$

并有 $p(D_n)\to0$，就有 (1)。

## 解析函数的普通二阶界

用正转移写 $P=e^{-H}$，切向格移写为 $\exp(\mathrm i m\cdot p_\parallel)$。在 $v=(0,0,\lfloor 2dn\rfloor/n)$ 处取 $v_n^0=E_p[b_n(v)\mid\Pi]$，$n$ 足够大。按[整面分隔](../../ising-ii/plane.md)及两组删边比较，$\sup_n\|v_n^0\|_2<\infty$。在实点的取整之前，有 $L^2(\Pi)$ 值延拓

$$
        u\mapsto
         \exp\left(-(nu_3-\lfloor2dn\rfloor)H+
                    \mathrm i n u_\parallel\cdot p_\parallel\right)v_n^0 .
                                                                    \tag{3}
$$

为保证所有实点实值，可按共轭对称取平均，即将 $F(w)$ 换成 $(F(w)+\overline{F(\bar w)})/2$，不改变格点值。由[谱锥](../../ward/flux/cone.md#联合谱的下界)，在某个含 $\Omega$ 的连通复开集 $\Omega_\mathbb C$ 上全纯且二阶范数一致有界。可取
$\Re u_3>4d,\ |\Im u_\parallel|<c(\Re u_3-2d)$，$c>0$ 足够小。零转移谱上的乘子取零。此步与[同一孔位的双边传播](../charge/puncture.md#小盘外的反射双孔比较)用的向量相同。

记 (3) 的标量解析版本为 $G_n(w,\Pi)$。确有这样的版本，且在每个紧集 $D\Subset\Omega_\mathbb C$，

$$
                   E_p\sup_{w\in D}|G_n(w)|^2\le C_D .              \tag{4}
$$

在可数多圆盘上作 Taylor 展开，用 $L^2$ 值的 Cauchy 估计，在稍小圆盘上系数绝对级数的和有一致二阶界，因而逐样本绝对收敛。重叠处比较可数稠密点即得共同版本。有限子覆盖给 (4)。在各实紧集上，$G_n$ 与取整的 $g_n$ 的上确界之差在二阶中为 $O(n^{-1})$，对一阶导数用稍大紧集上的 (4) 即可。

## 定比缩小后再用零点集

固定连通有界复开集 $V$，满足
$$
    K\cup K'\Subset V\Subset\Omega_\mathbb C .
$$
令 $R_n=1+\sup_{\overline V}|G_n|$，$h_n=G_n/R_n$。则 $E_p R_n^2\le C$，且各份样本的 $h_n$ 都在 $V$ 上模至多一。

给任意 $\varepsilon>0$，存在 $\lambda>0$ 使对 $V$ 上任一模至多一的解析函数 $h$，
$$
       \sup_{K'}|h|\ge\varepsilon
          \ \Longrightarrow\
       \int_E |h(u)|^2du\ge\lambda
                \quad (E\subset K,\ |E|\ge\delta).                  \tag{5}
$$
否则取紧开收敛的子列，极限在 $K'$ 非零，因而实零点集在 $K$ 中 Lebesgue 零测。取一个足够低的绝对值门槛使其下水平集的体积小于 $\delta/2$。由一致收敛，子列上任一 $E$ 中至少半数所需体积仍在此门槛的一半以上，矛盾。

应用到各样本，分 $\sup_{K'}|h_n|<\varepsilon$ 及另一种情形，得

$$
    E_p[\mathbf1_{D_n}\sup_{K'}|G_n|^2]
       \le C\varepsilon^2+
          \lambda^{-1} E_p\!\left[\mathbf1_{D_n}
                         \int_{E_n}|G_n(u)|^2du\right].               \tag{6}
$$

由 (2) 及取整误差先送 $n\to\infty$ 再令 $\varepsilon\downarrow0$，得到 (1)。对 $g_n\le M$ 的应用，(2) 由 $p(D_n)\to0$ 成立。

## 一项分位数检验

固定上述 $K,\delta$，定义随机分位数
$$
        m_n=\inf\{b\ge0:\ |\{u\in K:g_n(u)\le b\}|\ge\delta\}.
$$
则下列条件等价。

* $\{m_n^2\}$ 在 $p$ 下一致可积。
* 对每个 $K'\Subset\Omega$，$\{\sup_{u\in K'}g_n(u)^2\}$ 在 $p$ 下一致可积。

后一项取 $K'=K$ 即得前一项。反向在任一罕见事件 $D_n$ 上取 $E_n=\{u\in K:g_n(u)\le m_n\}$，则 (2) 的积分不超过 $|K|m_n^2$，故 (1) 成立。由 (4) 已有统一一阶界，得到一致可积。

还可改用固定法向高度区间的**任意一个横向点**上纵向读数的分位数检验，此时 (5) 只在一复变量的圆盘链上使用，$K'$ 也只限该直线。若结论只求单个孔位的平方一致可积，横向整体平移不改分布，故此单线版本足够。对任一固定高度，实际孔位的取整误差仍由 (4) 处理。

## 不可见点的必要条件

取[缺盘测试](../charge/puncture.md)中任一非零不可见点 $A_n$ 及其实际整层预测 $a_n$。取该文 (3) 中的删边组作 $F_n$，选 $d$ 包住它，使固定插入位置 $v$ 仍在 $\Omega$。则

$$
             E|a_n|\to0,\quad E|a_n|^2\to c>0,\quad
                            |a_n|\le C\,g_n(v).
$$

于是上述每一项分位数平方检验都失败。更定量地，以 $|a_n|^2/E|a_n|^2$ 增权，任一上述 $K$ 及 $0<\delta<|K|$ 均满足
$$
   \lim_{\tau\downarrow0}\limsup_{n\to\infty}
     {E_p[|a_n|^2\mathbf1_{\{m_n\le\tau |a_n|\}}]\over E_p|a_n|^2}=0.
                                                                    \tag{7}
$$
确实在该事件上取 $E_n$ 为下分位数集合，(6) 的末项至多为 $C\lambda^{-1}\tau^2 E|a_n|^2+o(1)$，首项仍为 $C\varepsilon^2$。取 $K'=\{v\}$，按所写次序送极限，再令 $\varepsilon\downarrow0$。这里 (6) 本身对任意事件成立。

因此若有此种不可见点，在其平方增权下，任何一个预定的紧孔位族里除去任意小体积，单孔预测须同时达到 $|a_n|$ 的固定正比例。另一方面，缺掉任一固定小盘就有[条件一阶预测的平方消失](../charge/puncture.md#对条件均值取平方)。尚未证明两种要求矛盾。
