# 两种磁偶极的热系数严格不同

**研究推导，待复核。** 对 $h=1$，以 $A=A_1$ 表[普通 Coulomb 偶极的实势](sausage.md#偶极和切口)，$A^\circ=A_1^\circ$ 表[共形两端势](bipolar.md#确定场)。对任意整数 $d\ne0$，用 $dA$ 或 $dA^\circ$ 计算[单程损失率](sausage.md#一条运动的平均代价)，记作 $\mathfrak c_d,\mathfrak c_d^\circ$，这里 $d$ 乘联络，不表示外微分。

## 结论

对所有这些荷，
$$
        \boxed{\qquad
           0<2\pi\mathfrak a_d=\mathfrak c_d^\circ<\mathfrak c_d .
                     \qquad}                                      \tag{1}
$$
$\mathfrak a_d$ 见[单荷热系数](../gauge/monopole.md#单荷的精确系数)。两份损失率还有严格正有限的极限
$$
      \frac{\mathfrak c_d}{|d|}\longrightarrow L,\qquad
             \frac{\mathfrak c_d^\circ}{\sqrt{|d|}}
                           \longrightarrow L^\circ ,
                          \qquad |d|\to\infty .                    \tag{2}
$$
当 $4\Delta_d<3$ 时，(1) 比较的是[普通偶极](dipole.md)及[补偿后的偶极](bipolar.md#小偶极)的实部热系数。对普通偶极将[单桥极限](first.md)的势乘 $d$，原证明只需在常数处依赖 $d$，第一虚部相应乘 $d$。超过二阶均值的允许范围时，(1)–(2) 仍是磁背景下单桥的陈述，未在该处假设测试角场存在。


## 先对单桥识别共形系数

令 $\Theta^\circ$ 为共形两端势给出的闭桥相位。对全部整数荷，按根动标记，仍有
$$
   \int(\cos\Theta^\circ-1) O_f\,d\Lambda
           =-\frac{\mathfrak a_d}{2\pi}
                  \int\frac{|x-y| f(z)}{|z-x||z-y|}\,dz .           \tag{3}
$$
对低荷这是[两点插入的第一热系数](bipolar.md#第一热系数)。说明为何无需二阶均值假设。对光滑紧支实势 $u$，由[共同回路](../gauge/soup.md#结论)，
$$
       \frac{E[T_*(f)e^{iK_*(u)}]}{E e^{iK_*(u)}}
                           =\int (\cos\Phi_u-1) O_f\,d\Lambda .
$$
此式与 $F_\# f,F_*u$ 的值相同，见[热场与物质流的共形律](conformal.md#结论)。将 $u$ 换成[互离势极限](dressing.md#从两份互离的实势取极限)中第一份 $d$ 倍的紧支平滑弦，再加入截断后的 $b_{x,y,d}^\circ$。后者可先在 $H^1$ 逼近，在原坐标和反演后都远离变换的极点。截断的极限按同页的两端估计传递，因为这份剩余势在无穷远有同样的衰减，在另选的变换极点附近光滑。余下短时线段项由[热源与细管](../gauge/monopole.md#回路积分中的三次极限)控制，额外 $H^1$ 势与占时按二阶 Cauchy 控制。故按[补偿势的旋度 (2)](bipolar.md#确定场)，(3) 左端有同样的两点共形律，对 $d$ 不加限制。

由[三点传递性与另一端送至无穷](bipolar.md#第一热系数)得到 (3)。另一方面，[单条桥的小偶极](first.md)和[共形偶极的切口估计](bipolar.md#小偶极)均只对固定 $d$ 作相位比较，与 $\Delta_d$ 无关。令 $y=x+hn$，(3) 除以 $h$ 再对 $x$ 用与 $f$ 分离的测试，由单条桥的二阶极限及 $\int O_f O_g d\Lambda$ 的核 $1/(4\pi^2|z|^2)$，得 $\mathfrak c_d^\circ=2\pi\mathfrak a_d$。

## 轴对称的正势

取任一种 $a=dA,dA^\circ$，置 $W=|a|^2/2$。直接对普通布朗运动有
$$
      E_z\exp(i\textstyle\int_0^t a\circ dX)
                      =E_z\exp(-\textstyle\int_0^t W(X_s)ds)
                      =(Q_t^W1)(z) .                              \tag{4}
$$
确实除轴外用柱坐标 $(\rho,\phi,u)$，$u$ 沿轴。径向、方位角和轴向单位向量与 $dX$ 的积分是三个独立布朗运动，由二次协变矩阵恒为单位阵。$\rho$ 只由径向运动解 $d\rho=dB_\rho+ds/(2\rho)$，$u$ 由轴向运动给出。二维径向不碰零，在任意有限时间可先离轴截停再去掉。因 $a$ 只有方位分量且无散，积分是以 $a_\phi(\rho,u)$ 为系数、对独立方位运动的 Itô 积分，条件方差为 $\int|a|^2$。由此得 (4)，无需取方位角的主支。

令 $Q_t^W$ 表带此杀死权的普通热半群，$u_W=\lim_{t\to\infty}Q_t^W1$，$a_W=1-Q_1^W1$。

$a_W$ 可积，由[管体积与切口](sausage.md#偶极和切口)。$u_W>0$ 几乎处处。事实上布朗运动在任意有限时段几乎必不碰该段，三维运动最终离开任意固定球，故在球内的总积分几乎必有限。球外 $W=O(|z|^{-4})$，总积分期望由三维 Green 核控制。正性、自伴性给出
$$
   \mathfrak c[a]
        =\lim_{m\to\infty}\frac1m\int (1-Q_m^W1)\,dz
        =\int a_W u_W\,dz .
                                                                    \tag{5}
$$
因为中间积分即 $\sum_{j<m}\int a_W Q_j^W1$。这也说明 $0<\mathfrak c[a]<\infty$。

写 $W^\circ=|dA^\circ|^2/2$，$W=|dA|^2/2$。由[两势之比](bipolar.md#确定场)，在轴外 $0<W^\circ<W$。用共同运动比较，$Q_1^{W^\circ}-Q_1^W$ 有严格正的积分核，故望远镜展开给
$$
    \frac1m\int(Q_m^{W^\circ}1-Q_m^W1)
                   \ge\int u_W (Q_1^{W^\circ}-Q_1^W)u_{W^\circ}>0 .
$$
由 (5) 得严格不等式。这里没有把单次损失严格较大直接传给长时平均。

## 大整数荷

记 $\rho(z)$ 为到轴的距离。第一种势取 $R=|d|$，第二种取 $R=\sqrt{|d|}$，令 $\widetilde W_d(z)=R^2 W_d(Rz)$。由[显式联络 (1)](bipolar.md#确定场)，
$$
    \widetilde W_d(z)\longrightarrow
          \frac{\rho(z)^2}{8|z|^6}
        \quad\text{或}\quad
          \frac{\rho(z)^2}{32|z|^8}
                                                                    \tag{6}
$$

在离原点的紧集上一致。在轴上以远离线段处的光滑延拓理解。两族在 $|z|\ge2$ 至多 $C|z|^{-4}$。由 Brownian 缩放，损失率除以 $R$ 等于用 $\widetilde W_d$ 计算的 (5)。对原点以外的起点，几乎每条三维路径到原点的全时间最小距离为正，且远端 $|X_s|^{-4}$ 在离开固定球以后的时间积分有限。因此 $\int_0^\infty\widetilde W_d(X_s)ds$ 收敛到 (6) 相应值在整条路径上的积分。单位时长相同。又 $a_{\widetilde W_d}(z)\le1$，在 $|z|\ge4$ 可停于移动一半距离，得 $C|z|^{-4}+C e^{-c|z|^2}$。故 (5) 可支配取极限，$L,L^\circ$ 就是 (6) 的两份 (5)，严格正且有限。这证明 (2)。
