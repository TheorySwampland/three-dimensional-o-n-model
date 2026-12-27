# 开盒中均匀磁场的物质流面积

**研究定理，推导待复核。** 取[正质量开盒](opentrace.md)的两份原格概率，$r>0$，$s\in[1,S]$，$t=s/r^2$，外立方 $D$ 边长 $Ar$，内立方 $D'$ 边长 $(1-\eta)Ar$，$0<\eta<1/8$。$\epsilon=d5^{-N}$ 为最细格距。$0$ 为大偶环面，$1$ 为保留 $D$ 内 Maxwell 和 $D'$ 内标量的开盒。以下在各自的[整数物质流](../diagonal/matter.md#有限格与极限)概率中读 $I$，与模长共用同一份联合律。开盒中的流只在 $D'$ 内的键上，按该盒的跳跃权 Fourier 展开，真面在闭面空间的 Gaussian 积分保持非负。

## 结论

取单位向量 $n$。用缩放坐标 $y=x/r$，令
$$
      \beta_A(y)=\tfrac12(n\times y)\chi_A(y),
            \qquad X=\sum_l I_l\int_l r^{-1}\beta_A(x/r)\cdot dx .
$$
$\chi_A$ 是积分盒内的一枚光滑切口，在缩放的 $D'$ 的邻域为一、支在缩放的 $D$ 的严格内部，由边长一的固定切口伸长 $A$ 倍得到。因而 $X$ 在开盒中等于沿流取均匀场 $n$ 的有向面积，单位为 $r^2$。在 $s=1$，
$$
        \boxed{\quad
        \liminf_{A\to\infty}\liminf_{r\downarrow0}
          \liminf_{N\to\infty} A^{-3} E_1 X^2
                           \ \ge\ \frac{(1-2\eta)^3}{24\pi}.
               \quad}                                               \tag{1}
$$
这里 $\phi$ 可选任意充分接近内一层立方指标的截尾。对每枚固定 $A$，还有
$$
             \limsup_{r\downarrow0}\limsup_{N\to\infty}
                         E_1 X^4<\infty .
                                                                    \tag{2}
$$
两结论对所有单位向量一致，允许沿各次极限变化。取冻结中心或实际配平后先取大偶环面体积极限均可。右边是逐渐缩小外层损失后所需的常数。

## 两份物质流的核

取 $0\le\phi\le1$ 光滑，支在边长 $(1-2\eta)A$ 的立方内，令
$$
    U=\frac1{e r^2} T_N(\phi(\cdot/r)),\qquad
     \delta=E_0 U-E_1 U,\quad
     \chi_j(\tau)=E_j e^{i\tau X},\quad
     C_j(\tau)=-\operatorname{Cov}_j(U,e^{i\tau X}).
$$
在有限格均有
$$
      \delta\ge0,\quad
         1\ge\chi_1(\tau)\ge\chi_0(\tau)>0,\qquad C_j(\tau)\ge0 .
                                                                    \tag{3}
$$
为说明带 Maxwell 改权的用法，先在有限参数放宽的环面实现中，联合使用[两种正核](../diagonal/quadratic.md#两参数的副本比较)和[带热权的物质流源变换 (2)](../gauge/joint.md#两份联合律)的原格式。记 $b$ 为 $\beta_A$ 的线积分表。角移动将 $e^{i\tau X}$ 换为真面实指数，线性系数为 $\tau J db/g_N$，常量指数为 $-\tau^2(db,Jdb)/(2g_N^2)$，其中 $J$ 是实际 Maxwell 精度。
因切口有余地，格距充分小时 $db$ 严格支在 $D$ 内，故两份都用 $J db=db$。对独立两份，
$$
 \begin{aligned}
    H(\alpha,\beta)&=E e^{i(\alpha+\beta)X_1+i(\alpha-\beta)X_0},\\
    H_U(\alpha,\beta)&=E[(U_0-U_1)
                                  e^{i(\alpha+\beta)X_1+i(\alpha-\beta)X_0}]
 \end{aligned}
$$
均为实对称半正定核。确实双份常量指数可分别归到行列，照[有质量短距窗口 (2)](../gauge/crossover.md#不同质量下的正核)成立。各自取同一份参数也成立。再取开盒极限，原磁实指数由有限参数的次高斯界传递，向开盒时只涉及有限个格点，模长矩用四次势或径向序。等价地可在开盒独立作同一实变量换元。由第一核在 $\pm\tau/2$ 的子矩阵得 $\chi_1\ge\chi_0$，严格正由源变换。第二核在同参数两份的对角元给 $C_j\ge0$，即 (3)。

在 $H$ 的零点对两行各取三阶导数，用差商正性得
$$
               E(X_0^2-X_1^2)^3\ge0 .
$$
故 $\|X_1^2\|_3\le2\|X_0^2\|_3$，由 $(X_1^2-X_0^2)_+$ 的三次矩受 $E X_0^6$ 控制即知。取周期真空的[有质量短距极限 (1)](../gauge/crossover.md#结论)，对固定 $A$ 给 (2)。

## 比较热导数

第二核在 $0,\tau$ 的非对角元给
$$
 \left|\delta\chi_1(\tau)\chi_0(\tau)
                  +C_1(\tau)\chi_0(\tau)-C_0(\tau)\chi_1(\tau)\right|
            \le\sqrt{\delta(E_0|U|+E_1|U|)} .
$$
这是因为 $H_U(0,0)=\delta$，而另一对角元可在原整数物质流中用相位模一取绝对值。由径向随机序，$E_1|U|\le E_0|U|+\delta$，只须对正部作比较。故只要 $\chi_0(\tau)\ge1/2$，就有
$$
             C_1(\tau)\ge C_0(\tau)
                          -C\delta-C\sqrt{\delta E_0|U|}.
                                                                    \tag{4}
$$
这一估计避免了开盒真实中心热插入的高阶矩问题。

取 $\tau=A^{-4}$，$A$ 固定后先取体积、格距及 $r$ 的极限。以下界对 $s\in[1,S]$ 一致，必要时用这些次序的上、下极限。按[大正质量开盒热均值 (1)](opentrace.md#结论)，$\delta$ 的上极限至多 $C_{m,S,\eta}A^{-m}$，任取 $m$。周期真空由[共同短距律 (1)](../gauge/crossover.md#结论)，$E_0 X^2$ 趋向 $\int\Phi_{\beta_A}^2 d\Lambda_{\sqrt s}\le C_\eta A^3$，用[有质量极化](../gauge/screening.md#极化与全窗极限)及 $\|\operatorname{curl}\beta_A\|_\infty\le C_\eta$。$E_0|U|$ 的上极限也至多 $C_{\eta,S}A^3$，用同一回路律下的均值和热协方差即可。
所以 $\chi_0(\tau)\ge1/2$ 在所需极限中有余量。又
$$
    C_0(\tau)\ \longrightarrow\
       \exp\!\left(-\int(1-\cos(\tau\Phi_{\beta_A}))
                                                    \,d\Lambda_{\sqrt s}\right)
            \int O_\phi\,(1-\cos(\tau\Phi_{\beta_A}))\,d\Lambda_{\sqrt s}.
                                                                    \tag{5}
$$
这些取限直接用 $\beta_A,\phi$ 固定的窗口。若 $s$ 在紧段内随 $r$ 变动，可沿 $s$ 的任一收敛列应用共同短距极限，因而有上述一致性。

对开盒的 $s$ 微分有
$$
          \partial_s\chi_1(\tau)
                 =-\tfrac12\operatorname{Cov}_1
                    \left(\frac{T_N(\mathbf1_{D'})}{e r^2},e^{i\tau X}\right)
                      \ge\tfrac12 C_1(\tau)
$$
由 (3) 施于剩余热窗即得。于是
$$
       \left.E_1 X^2\right|_{s=1}
                  \ge 2\tau^{-2}(1-\chi_1(\tau)|_{s=1})
                  \ge\tau^{-2}\int_1^S C_1(\tau)\,ds .
                                                                    \tag{6}
$$
至此可用 (4) 和 (5) 作下界，(4) 的误差乘 $\tau^{-2}$ 仍小于 $A$ 的任意固定负幂。若不作统一取限，也可用 $C_1\ge0$ 逐重应用 Fatou。

## 热窗读出的面积方差

在 (5) 中，指数因子为 $1+O_\eta(\tau^2 A^3)$。另一因子除以 $\tau^2$ 后为
$$
         \frac12\int O_\phi \Phi_{\beta_A}^2\,d\Lambda_{\sqrt s}
                            +O_\eta(\tau^2 A^3).
$$
确实 $\|\nabla\beta_A\|_\infty$ 一致有界。按[闭桥两半的矩界](crossrate.md#确定低频值)，每时长 $u$ 的线积分四阶矩至多 $C_\eta u^4$。对根积分时，若闭桥不接触热支撑占时为零，故由八阶矩和桥最大位移的高斯尾，只多付 $C(A^3+u^{3/2})u$，乘 $e^{-su/2}$ 后可积。这也证明在第一项中把 $\beta_A$ 换成全空间的 $\tfrac12 n\times y$ 只损失 $o(A^3)$。因为闭桥要同时接触热支撑和切口非平坦处，直径至少 $c_\eta A$。由[均匀场的闭桥方差 (4)](thermaldensity.md#一枚局部试探窗)，所得正是
$$
                      \frac{\int\phi}{48\pi s^{3/2}} .
$$
在 (6) 用此下界。可取 $\int\phi\ge (1-2\eta)^3 A^3-o(A^3)$。再令 $A\to\infty$ 及 $S\to\infty$，得 (1)。不需要给定 $S$ 之后让 $A$ 与 $r$ 联动。单位向量变化时只需三枚固定测试的线性组合，紧性给同一结果。
