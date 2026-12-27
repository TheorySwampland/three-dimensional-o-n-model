# 两个无一次转动响应的远窗与同圈概率

研究推导，待复核。取[四横窗连通项](quartet.md)的严格零场纯态、中心化半颗星 $D=U-\nu U$ 及有序紧区间 $J$。$|x|,|y|,|x-y|$ 同在 $[cR,CR]$ 内。记 $q(x)=x/|x|^3$，$[F]=F-\nu F$。取两枚固定支撑的实或复局部读数 $F,G$，把它们在沿 $n$ 选向的纯态中的均值记作 $u_F(n),u_G(n)$。要求
$$
           \nabla_S u_F(T)=\nabla_S u_G(T)=0 .
$$
写 $H_F,H_G$ 为两份均值在 $T$ 的球面协变 Hessian，复乘积用双线性形式。

## 结论

固定任意 $N\ge2$，有某个 $\sigma>0$ 使得
$$
 \boxed{\begin{aligned}
   \nu([F_x][G_y])
        &= \frac{\operatorname{Tr}(H_F H_G)}{32\pi^2\rho^2|x-y|^2}
                                                +O(R^{-2-\sigma}),\\
   \nu(D[F_x][G_y])
        &=-\frac{\rho'\operatorname{Tr}(H_F H_G)}
                           {64\pi^3\rho^3 |x-y|}\,q(x)\cdot q(y)
                                                +O(R^{-5-\sigma}).
 \end{aligned}}                                                      \tag{1}
$$
误差常数可按两个先验一阶范数的积计。第一式是局部二次极限的格点形式，第二式需要额外消掉一份四横腿连通项。特别地，若 $F=G=T_0$，则迹为 $(N-1)m^2$。对下文的闭圈应用，$F,G$ 取相反的横向二荷。

## 固定点到两份二次式

用[一般远窗的先验更新](probe.md#先验一阶范数足够)将两枚读数各自换成光滑局部测试，光滑各固定阶范数由先验一阶范数控制。以下将两份范数定标到一。取[四横窗结论](quartet.md#结论)中的 $\theta$，令 $s=R^{1-\theta}$，$\tau=\theta/20$，$\delta=\tau/20$。分别在两点取宽 $l=\lfloor R^{1-\delta}\rfloor$ 的光滑高阶平均，系数记作 $l^{-3} f_i$，离散质量归一，$f_i$ 有固定上界且每步差为 $O(1/l)$。选足够多消失矩，由[三处撤平均](dipole.md#回到两个确定点)两式代价小于 $R^{-8}$。令 $n$ 为与 $R^{1-\tau}$ 同阶的二次幂，按边长 $n$ 的块 $B$ 铺格，$z_i$ 是横向向量。

由[局部二次式 (2)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/hessian.md#二单点平方换成块平方)，可将第一枚宽窗换为下面的中心化二次式
$$
       \frac{1}{m^2 l^3}
         \sum_B \frac1{|B|}\sum_{i,j\in B}
                (f_i-\overline f_B/2) z_i^{\mathsf T} H_F z_j .      \tag{2}
$$
这里 $\overline f_B$ 为块平均。用[两阶共同转动相消](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/rotation.md#两阶共同旋转导数和局部涨落的大小)再用所引二次式估计，各固定 $p$ 阶范数的合计误差至多
$$
       C_p\left(l^{-3/2}\sqrt{\log(2l)}
                       +l^{-1}\sqrt{n/l}+l^{-1/2}n^{-1}\right).
$$
对应于 $G$ 同理。接着将 (2) 中每个横向坐标换成 $s$ 宽、中心相同的光滑径向窄窗。对单块中 $z_i$ 的无权或 $f$ 加权和，这一变动的每阶范数至多
$$
                         C_p n^{5/2}\sqrt{s/n}.
$$
确实系数差的绝对和至多 $C n^2 s$ 且模有界，见[纵窗定标的换窗](dipole.md#用纵向窗求系数)。按[遍历态高斯支配 (2)](../../../ising-to-o-n/work/continuity/ergodic.md#一任何平移不变态的高斯支配)及格林核在块上的绝对行和上界 $C n^2$，得到所需各阶矩。未换前后各块和范数都至多 $C_p n^{5/2}$。因此换窗在 (2) 上的合计代价为 $C_p n^{-1}\sqrt{s/n}$。以上两种误差均小于 $C_p R^{-1-3\delta}$，原先中心化宽窗自身的各阶范数为 $O_p(l^{-1})$。

将这些变更代入普通两点，用 Cauchy 即可。带 $D$ 时，误差和原窗或替换窗的乘积与 $D$ 配对，费用至多
$$
           C_\epsilon R^{-3+\epsilon}R^{-1-3\delta}l^{-1}.
$$
同侧时用[半空间预测](harmonic.md)，其余方向用[互离点粗界 (6)](harmonic.md#互离点的粗界)的两组整体平移。两组各自支在宽 $O(l)$ 的盒内，离中心星的两个距离及相互间距都是 $R$ 阶。组内即使有许多块，作为一个转移插入只需上述各固定阶范数及多项式上确界，见[两组复带上的矩](quartet.md#把微分的小量传过原点)。取 $\epsilon<\delta$ 即保留严格幂次。

## 跨窗配对

在每个二次式中取一对窄窗，记四个实变量为 $A_1,A_2,A_3,A_4$，一、二属于 $x$ 盒，三、四属于 $y$ 盒。普通中心化二次式之间只留两个跨盒配对及四阶累积量。后者由[零场四阶余量](harmonic.md#零场四阶的幂余量)至多 $C R^{-2-1/4}(R/s)^{12}$。带 $D$ 时精确地有
$$
 \begin{aligned}
   \nu(D[A_1A_2][A_3A_4])
       &=\kappa(D,A_1,A_2,A_3,A_4)\\
       &\quad+\sum_{i\in\{1,2\},\ j\in\{3,4\}}
                       \nu(D A_i A_j)\nu(A_{i'}A_{j'}),
 \end{aligned}
$$
其中 $i',j'$ 分别是同盒的另一个指标。第一项由[四窗式 (1)](quartet.md#结论)为 $O(R^{-5-\sigma})$。每个跨盒二点及带 $D$ 的跨盒二点，分别由[零场横向核](harmonic.md#零场四阶的幂余量)及[单星双腿](dipole.md#结论)给出同坐标主项
$$
            \frac{m^2}{4\pi\rho|x-y|},\qquad
             -\frac{m^2\rho'}{16\pi^2\rho^2}q(x)\cdot q(y) .
$$
异坐标均为零，改变各窗中心 $O(l)$ 也只需在各自主项尺度上加 $O(R^{-\delta})$ 的误差。每份 (2) 的系数绝对和有界，矩阵以外的带号权和为 $1/(2m^2)$。故普通二点的两份配对留下 $2\operatorname{Tr}(H_F H_G)$，带 $D$ 时为四份，得到 (1)。

## 一个共同闭圈

取 $N\ge3$。沿用[两组普通步](strand.md)的实配对图、先送体积再撤场的读数以及 $V_0$。在 $x,y$ 盒各给一条指定边 $ij,uv$，$a_x,a_y$ 为各边上位于场路上的普通副本数的期望。令 $L_{xy}^{\rm loop}$ 为两处各选一份普通副本、要求它们在**同一闭圈**上的选法数。则
$$
 \boxed{\begin{aligned}
       \frac{\mathbb E L_{xy}^{\rm loop}}{a_x a_y}
                 &=\frac{N}{8\pi^2\rho^2 |x-y|^2}+O(R^{-2-\sigma}),\\
      \mathbb E^{L_{xy}^{\rm loop}}V_0-\mathbb E V_0
                 &=-\frac{\beta\rho'}{2\pi\rho}|x-y|\,q(x)\cdot q(y)
                                                    +O(R^{-3-\sigma}).
 \end{aligned}}                                                      \tag{3}
$$
取 $w=Y+\mathrm i Z$，$Y,Z$ 互相垂直且都横向。用 $F_x=\beta w_iw_j$，$G_y=\beta\bar w_u\bar w_v$。切开两枚标记步后，任何连到场端的段都给零，同一标记的两头若直接接通也给零。因此必须形成同一闭圈，原圈权 $N$ 换成 $4$，两个测试的均值乘积为零。即 $\nu(F_xG_y)=(4/N)\mathbb E L_{xy}^{\rm loop}$，带 $V_0$ 同理。$u_F(n)=a_x(w\cdot n)^2$，$u_G(n)=a_y(\bar w\cdot n)^2$，由[单盒方向 (5)](strand.md#将一端改成第三色)。两梯度为零，Hessian 迹积为 $16 a_x a_y$，代入 (1) 即得 (3)。

特别 $x=-y$ 时，闭圈重权的真实占用差为[同一场路](strand.md#结论)的两倍，误差严格低阶。若有序分支有有限退序右端，仅需按同一处的积分检验 (3) 把归一化因子减半。这里 $L_{xy}^{\rm loop}$ 是在有向外场撤场后保留的闭圈，不是从零场周期图上随意指定的宏观闭圈。

## 恰好共用两条场路

若 $N\ge4$，取[两组普通步](strand.md)的 $k,l\ge2$，要求各组内部仍在不同的场路上，而两组之间恰有两对步各自共用一条场路，记选法数为 $S^{(2)}_{xy}$。则
$$
 \boxed{\begin{aligned}
       \frac{\mathbb E S^{(2)}_{xy}}{a_xa_y}
                &=\frac{k(k-1)l(l-1)}{2\pi^2\rho^2 |x-y|^2}
                                                   +O(R^{-2-\sigma}),\\
       \mathbb E^{S^{(2)}_{xy}}V_0-\mathbb E V_0
                &=-\frac{\beta\rho'}{2\pi\rho}|x-y|\,q(x)\cdot q(y)
                                                   +O(R^{-3-\sigma}).
 \end{aligned}}                                                      \tag{4}
$$
在第一组指定两个不同步，第二组也指定两个不同步，建立一个匹配。按第一组原编号给两对排次序。取 $z=T+\mathrm i Z$ 如前，再选与该平面正交的两根不同实轴 $Y_1,Y_2$。每步原有两枚 $z$ 标签，在第一对的每步上改一端为 $Y_1$，第二对同样取 $Y_2$。于是每种给定的配对及所用端口，允许的实配对收缩恰是这两条指定共用场路，所有其它标记各自独占一条场路。两处单盒均值的方向函数为
$$
                a_x(Y_1\cdot n)(Y_2\cdot n)(z\cdot n)^{2k-2}
$$
及相应另一盒的函数，Hessian 迹积为 $2 a_x a_y$。总选择数 $\binom k2\binom l2\cdot 2\cdot 2^4=8k(k-1)l(l-1)$。求和并用 (1) 得到 (4)。同[步数增长界 (6)](strand.md#有编号的步可以增长)，可以在 $k,l\le c_J\sqrt{\log R}$ 上统一取正幂，允许常数缩小。尚未把这项恰好两条的分离用于 $N=3$。
