# 倾斜时正交剩余轴的三维 Yukawa 极限

研究推导，待复核。三维最近邻单位球面，固定 $N\ge3$ 和有序逆温。沿第一格轴给内平面 $X,Y$ 加化学势 $\mu$，取同面实场 $hX$，$U$ 是平面外任一内轴。以下先取体极限。记
$$
      m=m_*(\beta),\quad \rho=\rho_*(\beta),\quad
      A=m^2/\rho,\quad \lambda=m/\rho,\qquad
      F_{\mu,h}(x)=\langle U_0 U_x\rangle_{\mu,h}.
$$
用[同面场和化学势](biased.md)的真实模型。平面外记录的边缘是正概率，整个自旋的作用可以是复的。

## 结论

若 $h\downarrow0$，$\mu/\sqrt h\to u$，$k/\sqrt h\to p\in\mathbb R^3$，则
$$
  \boxed{\qquad
       h\widehat F_{\mu,h}(k)
                  \longrightarrow \frac{A}{|p|^2+\lambda+u^2}.
         \qquad}                                                   \tag{1}
$$
故在 $(u,p)$ 的紧集上一致。对 $M=\partial_h\mathcal P(\mu,h)$，[定向场腿端点](loaded.md#极限以前的端点)的全三维分布满足
$$
   \boxed{\qquad
      \frac hM\sum_x e^{\mu x_1} F_{\mu,h}(x)\,\delta_{\sqrt h x}
         \ \Longrightarrow\
              \lambda\,\frac{e^{u y_1-\sqrt{\lambda+u^2}\,|y|}}
                                    {4\pi |y|}\,d^3y .
         \qquad}                                                    \tag{2}
$$
这里给出[层和极限](moving.md#结论)之外的两个空间方向。没有用偏移后模型在这两轴上的反射正性。以下记 $F=F_{\mu,h}$，其各项非负，只需给定全部平面外分量中除 $U$ 符号以外的记录，角配分不依赖这些符号，剩余是零场铁磁 Ising。

## 给正交场波分配幅度

给定一列参数。$k=0$ 时 (1) 即[正交实场公式 (4)](moving.md#正交于偏移平面的场)。可设 $k\ne0$，对每个 $h$ 可先取有理周期格频，最后用固定场的绝对可和性作任意精确逼近。令 $f(x)=\cos(k\cdot x)$，另加 $v h f(x) U_x$。写 $P_\mu(v)$ 为相对普通零场的体增压，$h,k$ 在下标中省略。对 $|v|$ 充分小，有
$$
         P_\mu(v)=P_\mu(0)+\frac{h v^2}4\,
                     h\widehat F_{\mu,h}(k)+O(h v^4).               \tag{3}
$$
余量常数一致。确实在有限盒上 $|\Im v|<1$ 时由[两荷源锥管](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)有无零点性，按平面外正边缘，增量对数除以 $hV$ 后实部至多 $|\Re v|$。故在固定小圆盘内一致有界。$U$ 反号消掉奇次项。固定 $h,\mu$ 后，各阶系数只用均匀图的连通读数。由[局部收敛和指数尾 (4)](biased.md#局部收敛与指数尾)，它们可按相对位置绝对求和，任意固定阶只须把相距最远的点组分成正比例距离的两组，在连接量中用独立时为零即可。因此自由盒和周期盒都有相同的系数极限。常数项也相同，可在平面角 Fourier 展开后沿实偏移积分局部键读数，固定 $h>0$ 时局部界在偏移紧段上一致。$k$ 非零且充分小，$2k$ 不是零格频，故余弦平方的平均为 $1/2$。以上也允许若干个固定周期的外波。

给定平面外记录 $z$，用 $G_z(\mu)$ 表示在场 $h$ 的条件圆周内加偏移的对数配分增量。正交场不改变这份函数。由[圆周倍增](../../../ising-to-o-n/work/continuity/cumulant.md#共同无向图)，取 $\delta=4^{-l}$、$l$ 为正整数，有 $G_z(\mu)\le\delta G_z(\mu/\sqrt\delta)$。在实际无偏移场 $h$ 的记录律上对两个因子作 Hölder，得
$$
        P_\mu((1-\delta)v_0+\delta v_1)
           \le (1-\delta)P_0(v_0)+\delta P_{\mu/\sqrt\delta}(v_1).
                                                                    \tag{4}
$$
对固定 $l$ 可以把 $v_0,v_1$ 取为任意给定实数同时乘一个充分小的参数。

按[方向选择 (1)](../../../ising-to-o-n/work/continuity/charge-direction.md#定理)，(4) 在零点的余量为 $o(h)$，因为
$$
            P_\mu(0)/h\longrightarrow m+\rho u^2/2 .
$$
另由非负二点和[零频 (4)](moving.md#正交于偏移平面的场)，
$$
        \limsup h\widehat F_{\mu/\sqrt\delta,h}(k)
                            \le \frac{A}{\lambda+u^2/\delta}.
$$
固定实数 $a,b$ 满足 $(1-\delta)a+\delta b=1$，取 $(v_0,v_1)=v(a,b)$。用 (3) 后依次送 $h\downarrow0$、$v\to0$，无偏移项用[横向谱](../thermal/correction.md#结论)。得到
$$
 \limsup h\widehat F_{\mu,h}(k)
     \le (1-\delta)a^2 \frac A{\lambda+|p|^2}
                       +\delta b^2\frac A{\lambda+u^2/\delta}.
$$
在约束下取最小值，右边为 $A/[\lambda+(1-\delta)|p|^2+u^2]$。现在才令 $l\to\infty$，得到 (1) 上界。

## 反向使用一份未偏移记录

在时间自由盒中，用 $v' h f U$、无偏移的 $z$ 边缘作试验律。条件角增量至少是零偏移方差的二次项。把时间偏移移到场腿，在这份真实记录下取平均，条件角的一次项逐表为零，故得到
$$
 P_\mu(v)\ge P_0(v')+(v-v')P_0'(v')+\frac{\mu^2}2\,K(v') .          \tag{5}
$$
这里先用有限盒的每点对数。$K(v')$ 是同盒中无偏移、实场 $h(X+v'f U)$ 下的总时间角流方差除以体积。有
$$
 K(v')=\frac{h^2}{2V}\sum_{x,y}(x_1-y_1)^2
                              \langle Y_xY_y\rangle_{0,v'} .
$$
下标 $0,v'$ 中第一位指无偏移。各项非负，故对任意 $q\ne0$，
$$
 K(v')\ge\frac{\mathcal E(\cos qx_1)+\mathcal E(\sin qx_1)}{q^2},
 \qquad
 \mathcal E(b)=\frac{h^2}{2V}\sum_{x,y}(b_x-b_y)^2
                                  \langle Y_xY_y\rangle_{0,v'} .
                                                                    \tag{6}
$$
$\mathcal E$ 正是把 $X$ 轴场沿平面转角 $t b_x$ 时每点对数配分的负二阶导。只须将 (6) 的右端放入 (5) 后送体极限。因而不必先假定非齐次场的总角流方差有体极限。以下 $q$ 也可用趋近目标的有理周期格频。

固定 $a$，取 $v'=a v$，$0<v<1$ 充分小。下面证明 (6) 右端在 $q/\sqrt h\to d=v^2$ 时的体极限再取 $h\downarrow0$ 的下极限至少是
$$
      \rho-\frac{\rho}{2}
              \left(\frac{\lambda}{\lambda+|p|^2}\right)^2
                                 a^2 v^2-O_a(v^4).                  \tag{7}
$$
先用此式。按 (3) 的未偏移展开及其一次导数，将 (5) 减 $P_\mu(0)$，除以 $hv^2/4$。依次送 $h\downarrow0$、$v\downarrow0$ 得
$$
 \liminf h\widehat F_{\mu,h}(k)
       \ge (2a-a^2)\frac A{\lambda+|p|^2}
                   -\rho u^2 a^2
                     \left(\frac{\lambda}{\lambda+|p|^2}\right)^2.
$$
选 $a=(\lambda+|p|^2)/(\lambda+|p|^2+u^2)$，用 $\rho\lambda^2=A$ 即为 (1) 下界。

## 两枚慢角波

把 (6) 中两份 $\mathcal E$ 的和除以 $h$，在 $v'=0$ 作至六阶的 Taylor 展开。余量为 $O(|v'|^8)$，常数与频率、周期及 $h$ 无关。确实实角 $t b_x$ 与 $v'$ 同时取复小圆盘，场仍在锥管内，实部界可用实场增量的绝对上界 $C h V$。先对 $t$ 作二阶微分，$U$ 反号后仅有偶次幂。除以 $q^2/h$ 后，此项只付 $O_a(v^8/d^2)=O_a(v^4)$。

各个保留系数用[真实场波的变分极限 (2)](../thermal/texture.md#结论)。实角微分时一阶场腿为 $b Y$，二阶接触项为 $-b^2 X$，其余腿为 $fU$。在正余弦两份相加后，角腿只保留一正一负的频率，二阶接触项只剩常数。$f$ 的腿只保留总频率为零的部分，因为每个 $h$ 的非零 $k$ 在固定有限个倍数下都不折回。此规则也用于 $p=0$ 的极限，须先保留配平再让频率趋零。

写 $y$ 为连续缩放坐标。在变分式中场为 $X+v'fU$，驻点写成 $n=w X+z U$，$w=\sqrt{1-z^2}$。则
$$
           z=\frac{\lambda v'}{\lambda+|p|^2}f+O((v')^3),
             \qquad w=1+O((v')^2).
$$
每个固定阶系数及其一阶空间导数在有界频率上一致有界，由[驻点方程](../thermal/texture.md#变分式的系数)逐阶求解即可。沿 $b$ 的负二阶导为
$$
       \min_\theta\ \operatorname{Av}
                    [\rho w^2|\nabla\theta|^2+m w(\theta-b)^2].
                                                                    \tag{8}
$$
这是把 $n$ 的平面投影角写成 $t\theta$，场角写成 $tb$。$z$ 的一阶变化为零，二阶变化乘驻点的一阶变分也为零。式 (8) 可逐系数使用。

代 $\theta=b$ 的值减去极小值恰为
$$
 \operatorname{Av}\big[D_b
       (-\rho\operatorname{div}w^2\nabla+m w)^{-1}D_b\big],
       \qquad D_b=-\rho\operatorname{div}(w^2\nabla b).
$$
这里取 $b=\cos(d y_1)$ 或 $\sin(d y_1)$。$D_b$ 的零阶项是 $O(d^2)$，各正偶次系数至多 $O(d)$。逆算子的各固定阶展开只有有限次频移和有界频率乘子，因 $m>0$。故除以 $d^2$ 后，所扣项的零次系数为 $O(d^2)$、二次系数为 $O(d)$，四、六次系数至多 $O(1)$。另一方面，两份 $\theta=b$ 的值相加再除以 $d^2$ 正是 $\rho\operatorname{Av}w^2$。由 $\operatorname{Av}f^2=1/2$，得 (7)，其中 $d=v^2$。以上系数计算可先用共同周期，再按保留的外腿配平规则连续延拓。

## 端点

(1) 与零频等式给有限正测度 $h\sum_x F_{\mu,h}(x)\delta_{\sqrt h x}$ 弱收敛到密度 $A e^{-\sqrt{\lambda+u^2}|y|}/(4\pi |y|)$，由 Fourier 连续性定理即可。乘 (2) 中的指数权并除以 $M\to m$，先在紧支测试上得到极限。极限密度的积分为 $\lambda/(\lambda+u^2-u^2)=1$，原测度经相同加权归一后也是概率，见[场腿端点 (1)](loaded.md#一份正谱和两份导数)。故为概率弱收敛，得到 (2)。
