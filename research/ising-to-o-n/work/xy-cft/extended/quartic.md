# 三点张量的一阶变分及全对称四次型

**研究推导，待复核。** 在[定量 Codazzi 式 (1)](codazzi.md#结论)上，$S$ 为三维临界自由 XY 的全部实对称三次层。各槽在同一实际表上取坐标。用 $I_4(f,w,g,u)$ 表
$$
    \operatorname{Fp}\int_{\mathbb R^3}
       [\phi_f(x_1)\phi_w(x_2)\phi_g(x_3)\phi_u(y)]_P\,d^3y ,
$$
其中三个 $x_i$ 构成单位正三角形，三个球孔共用半径。先把[两点单位 (1)](shape.md#对称三次层的单位)的窄窗 $h$ 选成
$$
        \int h(x)|x|^{-6}\log|x|\,d^3x=0 .
                                                                    \tag{1}
$$
只需在单位时间距离的两侧各选一个足够近的窄窗后取正组合。保留原来的 $\int h(x)|x|^{-6}d^3x=1$。若不作这一选择，文末给出所加的全对称项。

## 结论

$J:S\to\mathfrak{so}(S)$ 为一份固定线性行，定义在下文。若 $U$ 为一份三线性型，用 $U[A]$ 表将 $A$ 在三个槽依次代入再相加。对[三点张量](codazzi.md#结论) $\mathcal T$，有
$$
 \boxed{\begin{aligned}
       D\mathcal T(Z_P)\mathcal U(Z_P)u
               &=4\pi I_4(\cdot,\cdot,\cdot,u)
                                +\mathcal T(Z_P)[J(u)],\\
        \partial_t\mathcal T(Z_t^0)
              &=\mathcal Q(Z_t^0)(v)
                     +\mathcal T(Z_t^0)[J(v)]+O(a^2),\\
          \mathcal Q(Z_P)(u)&=4\pi I_4(\cdot,\cdot,\cdot,u).
 \end{aligned}}                                                       \tag{2}
$$
$\mathcal Q$ 是固定表参数间距上的全纯四线性型值函数，第四槽放速度。首末两式对任意 $u\in S$ 成立，包括未必实际到达的激发方向；其中 $I_4$ 对全部四个槽完全对称。中间式在真实表上几乎处处成立。故取 $\mathcal Q$ 的全对称化也只差 $o(a)$，这里 $o$ 对整段趋于 $P$ 读取。没有断言在任意复表上全对称化只需二次误差。

## 两点单位的有限部

令 $K(u)=K_3(u)|_S$，由[全纯场在基点的公式 (1)](base.md#公式)定义。它在 $S$ 中取值，因为 $u$ 对称，接触和定标方程保持 $\Gamma$。对于 $f,g,u\in S$，单位距两点的普通积分只要计算
$$
        \operatorname{Fp}\int |y|^{-3}|y-e|^{-3}\,d^3 y ,
                  \qquad |e|=1 .
$$
两个球孔半径为 $\epsilon$。在半径 $r$ 积球面方向，得到
$$
       2\pi\int_\epsilon^\infty
           \frac1{r^2}\left(
              \frac1{\max(|1-r|,\epsilon)}-\frac1{1+r}
                         \right)\,dr .
$$
在 $(\epsilon,1-\epsilon)$、$(1+\epsilon,\infty)$ 及中间带分别为
$$
 \begin{aligned}
      &4\pi\big(-\log\epsilon-\tfrac12\log(2\epsilon)\big)+o(1),\\
      &4\pi\big(-1-\tfrac12\log(\epsilon/2)\big)+o(1),\\
      &4\pi+o(1).
 \end{aligned}
$$
常数项为零。距离为 $l$ 时有 $8\pi l^{-6}\log l$，再乘 $\mathcal C(f,g,u)$。因此 (1) 的选择使两点定标方程的一次变分只留下 $K(u)+K(u)^{\mathsf T}=0$。该变分为零是因为[定标修正](insertion.md#接触与定标修正)正是在所有 $u$ 上解这些方程，未用实际速度的极限。取 $J(u)=K(u)$。

对单位三角形的普通三点，标号半径均为一，按同一基点公式，导数是 $I_4$ 加三处 $K(u)$ 的代入。乘 $4\pi$ 即 (2) 首式。实际微分用[原表方程 (2)](flow.md#结论)及
$$
        \mathcal Q(Z)(u)=D\mathcal T(Z)\mathcal V(Z)u
                                 -\mathcal T(Z)[J(u)] .
$$
三点读数是固定常系数线性函数，在每个输出表空间上都连续，给出余下两式。

## 四槽置换

三枚固定位置的置换由欧氏等距实现，积分域及孔径准确保持。对任一固定 $y$ 不在三点上，任一对换两次的置换 $(ij)(kl)$ 对四个**不同位置**的核保持数值。给出几何理由。四点共处一张两维球面或平面，可将该面送到扩充复平面。交比在任意 $(ij)(kl)$ 下不变，将前三点送到相应位置的分式线性变换也送对第四点。此变换可在三维中共形实现，因为平移、旋转、伸缩及复倒数均可延拓，末项是反演合一份镜像。对等维标量，四个长度因子的乘积为一：把六条边长在变换后的等式相乘，每一点的长度因子出现 $3/2$ 次，六条边长的乘积又未变。故由[全物理欧氏点的共形律](../copy/euclidean.md)，核在相应双换标下相等。只在每个固定 $y$ 用此等式，不改变积分变量，所以没有球孔变形。前三槽的置换与这些双换位生成四阶对称群，证明 $I_4$ 完全对称。

在一小段上还可取正交实基变化 $U'=-J(v)U$。将 $\mathcal T$ 的每槽一起换成 $U$ 后，(2) 中的三份旋转项精确抵消。速度换成 $U^{\mathsf T}v$ 时新增项为 $O(a^2)$，$D_*$ 作相同共轭后只多一个与 $J(v)$ 的交换子，仍满足[三槽限制 (2)](codazzi.md#结论)。这个局部作法没有给无穷长段上 $U$ 的极限。

若用一般的 $h$，置 $m_h=\int h(x)|x|^{-6}\log |x|\,d^3x$。则 $J=\operatorname{skew}K$，$\operatorname{sym}K(u)=-4\pi m_h\mathcal C(u)$。此时 (2) 的 $4\pi I_4$ 处须再加
$$
       -(4\pi)^2 m_h
          \sum_{\{i,j\}\sqcup\{k,l\}}
           \langle \mathcal C(f_i,f_j),\mathcal C(f_k,f_l)\rangle ,
                  \qquad (f_1,f_2,f_3,f_4)=(f,w,g,u).
$$
和式取三种无序分配，每对的 $\mathcal C$ 用二点单位变成 $S$ 中的向量。它同样完全对称。
