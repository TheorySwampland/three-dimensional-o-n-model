# 留一轴的 Walsh 预测给出正半定矩阵鞅加确定漂移

**研究推导，待复核。** 三维最近邻零场单位球面，固定有限整数 $N\ge3$。采用[宽纪录混色磁链](../duplicate/mixed.md#混色的分离极限)的[偶周期磁化率端点](../../continuity/endpoint.md)原温度周期热力学极限、W、$3/2<\rho<2$ 及分离共同子列。记
$$
                     k=K-2\alpha^2G^2 .
$$
下面不要求整核饱和、$k=0$ 或 $G^2$ 局部可积。目标是给[真面余张量](../frame/predict.md#结论)换一份可用实根的表示。代价是失去一根颜色轴的真磁预测。

## 结论

固定自旋颜色轴 $e$。对第一格轴作时间，采用[单轴 Walsh 转移](../fock/walsh.md#只变换一根轴)，时间 $t$ 的预测记作 $\nu_t$，对应格层 $\lfloor t R\rfloor$。先取横向偶周期、时间无限的柱宽极限，再取格距极限。每份可数的时间和位置表均可取共同分布聚点。对 $x_1>t$、实向量 $u\in e^\perp$，写
$$
 \begin{aligned}
     X_u&=\sqrt{2/g_R}\,s^u,\qquad s^u=u\cdot s,\qquad
     D_u=b_R^{-1}(|u|^2(s^e)^2-(s^u)^2),\\
     m_{t,u}(x)&=\lim\nu_t X_u(x),\\
     u^\top M_t(x)u&=\lim\left[\nu_t D_u(x)
                            +\tfrac\alpha2(\nu_t X_u(x))^2\right],\\
     h_t(x)&=G(x-\theta_t x),\qquad
     L_t(x)=M_t(x)-\tfrac\alpha2 h_t(x) I_{e^\perp}.
 \end{aligned}
$$
$\theta_t$ 是时间 $t$ 的反射。极限均按该共同分布聚点。记 $\mathcal F_t$ 为到 $t$ 为止的这些极限预测和横向磁窗历史，后者只许用已过去的时刻。则
$$
   \boxed{\qquad
           M_t(x)\succeq0,\qquad
           \mathbb E[L_t(x)\mid\mathcal F_r]=L_r(x)\quad(r<t<x_1).
          \qquad}                                                   \tag{1}
$$
对每个 $t$ 定义 $\mathcal A_t$ 为该面全部**横向**磁预测的资料，由位于严格未来的光滑实窗给出，也可包括未来点预测。令 $w=x-\theta_t y$，$x,y$ 允许相同。则
$$
 \boxed{\begin{aligned}
    \mathbb E[L_t(x)\mid\mathcal A_t]&=0,\\
    \mathbb E[(u^\top L_t(x)u)(v^\top L_t(y)v)\mid\mathcal A_t]
       &=\tfrac{\alpha^2}{2}G(w)^2 |u|^2|v|^2\\
       &\quad +\tfrac{k(w)}4
               \left(|u|^2|v|^2+(u\cdot v)^2\right).
 \end{aligned}}                                                     \tag{2}
$$
等价地，沿 $e^\perp$ 去迹的矩阵部分只有余核。对该空间上的实对称无迹阵 $T,U$，
$$
       \mathbb E[(T:M_t(x))(U:M_t(y))\mid\mathcal A_t]
                           = \operatorname{tr}(TU)\,k(w)/4 .
$$
正半定性同时限制这些非标量涨落和标量部分。(2) 只读两阶条件矩。

## 转移和横向磁窗

对横向坐标和各轴平方，乘法均与纵轴符号的 Walsh 变换交换。因此在正 Markov 链上，这些变量的任意多层联合律就是原物理律，$\nu_t$ 作用在这些读数上是真实条件期望。这里用柱态及其局部极限，整层变量本身不要求先作为全格 Walsh 基构造。按固定柱宽选时间转移，所有等式可沿局部矩和预测的共同聚点传下。

点上的 $\nu_t D_u$ 有全部固定阶一致矩。确实[单层实权](../frame/layer.md#单层内的实权)在 Walsh 链中按[同一层矩递推](../fock/walsh.md#同一枚二荷作测试)成立。该页[由横向平均回到一点](../frame/layer.md#返回一个格点)只再用平移差的二阶估计。这个估计由 Walsh 反射内积恰等于原物理二阶估计，故同样适用。每次只需先固定正时间间隙。

对横向磁窗，可在这份正转移上原样使用[给定一面后的高斯律及增量 (2)–(3)](../positive/mirror.md#给定截至一张平面的真自旋)。原因是给定一层后的两侧条件独立同分布，未条件化的全横向磁窗矩保持原值。故 $m_{t,u}$ 是按颜色内积计的高斯预测，协方差为 $(u\cdot v)G(x-\theta_t y)$。从光滑窗回到点只需跨面二点的连续性，给二阶逼近及点预测平方的一致可积性。对 $r<t$，给定到 $r$ 的历史，$m_{t,u}(x)-m_{r,u}(x)$ 在极限有均值零和确定的方差 $|u|^2(h_t(x)-h_r(x))$。这些结论也允许任意有界的已过层测试。对点用光滑窗逼近后，二次式只要求一次范数逼近。

对 $\nu_t D_u$ 直接用塔式。前述矩界保证对任意有限个过去变量的有界连续函数取极限，再用单调类即可得 (1) 的鞅式。预测点本身位于未来，在历史中只放入于已过时刻作出的预测。

## 只放一组卫星

先取单位 $u$。用 $P=(s^e+\mathrm i s^u)/\sqrt{g_R},\ B=(s^e+\mathrm i s^u)^2/b_R$。在严格未来的 $x$ 附近放 $d\ge2$ 枚卫星，距中心 $\epsilon$ 且互异。由[固定 Walsh 偶指标上的实根性](../fock/walsh.md#每个偶指标上的实根性)，
$$
           \nu_t\left[B(x)\prod_{\ell=1}^d
            \left(1+\frac{\mathrm i z\bar P(x_\ell)}
                                  {dG(\epsilon)}\right)\right]
$$
为实根式或恒零。此处 $\nu_t$ 用在含纵轴线性腿的乘积上，只作为半柱向量在该指标的系数除以首向量系数。其二阶范数由原反射平方控制。按[邻组卫星消去](last.md#正侧的条件四次式)只留一组，在先格距后 $\epsilon\downarrow0$ 的极限中，逐系数与
$$
          \nu_t B(x)+2\mathrm i\alpha z\,\nu_t P(x)
                                -\alpha(1-1/d)z^2
$$
之差在二阶范数消失。含磁腿的连通式将卫星接回中心，至多留两枚，不用任何纯二荷等号。偶指标看不到奇次纵轴腿，故 $\nu_t B(x)=\nu_t D_u(x)$，$\nu_t P(x)=\mathrm i\nu_t X_u(x)/\sqrt2$。送 $d\to\infty$，极限实根二次式的判别式非负，正得到 $u^\top M_t(x)u\ge0$。先取单位球面可数稠密集再用二次型连续性，得到 (1) 的矩阵不等式。

## 在带内消掉横向平方

下面核对 (2)，尤其标量项的常数。对 $t$ 后的有限个 $x$ 先取第二面 $s$ 严格在 $t$ 与全部 $x_1$ 之间。对任一 $u$，在 $s$ 面定义
$$
       Y_R(x,u)=\nu_s D_u(x)
               +\tfrac\alpha2\{(\nu_s X_u(x))^2-|u|^2 h_s(x)\}.
$$
计算带内磁窗时可以先对点磁变量作固定小半径 $\delta$ 的光滑概率窗 $\eta_{x,\delta}$，并相应把 $h_s(x)$ 改为该窗的跨面协方差。如此得到的 $Y_{R,\delta}$ 有每个固定阶的一致矩。对 $\nu_t Y_{R,\delta}$ 也有依赖 $\delta$ 的同样结论。由条件高斯公式，固定 $\delta$ 时在任意固定阶范数下可换成
$$
       \nu_s\left[
            D_u(x)+\tfrac\alpha2
                    :X_u(\eta_{x,\delta})^2:
             \right]+o(1),
$$
冒号在此减掉窗平方的**无条件**磁方差。这里的窗在 $s$ 面以远，也可在 $t$ 面作同一改写。为了送 $\delta\downarrow0$，两面预测的磁平方都可用[横向平均回到点](../frame/layer.md#返回一个格点)的插值办法控制。具体地对单个横向磁颜色，单层实权 $f$ 的 $p$ 范数至多 $C_p\sqrt{g_R}\,R\|f\|_2$，因[实窗指数矩](../../../../phase-diagram/work/targetclock/projection.md#格上估计)及切向两点行和 $O(R^2 g_R)$，用了 $\rho<2$。预测用 Jensen，横向差的二阶估计仍由物理反射内积。故点磁预测也有全阶界，二阶逼近插值给任意固定阶逼近。特别 $\nu_tY_R(x,u)$ 的极限就是 $u^\top L_t(x)u$。

按[带内磁创新 (1)–(4)](../frame/strip.md#命题)，取 $f,g$ 支于 $(t,s)$ 的横向磁窗，$E_{f,R}(z)$ 是减去无条件方差项的磁指数。取 $Y_R$ 为上述点表的任一实线性组合再加常数。需要计算
$$
   \mathbb E\{\nu_t[Y_R E_{f,R}(z)]\,\nu_t[Y_R E_{g,R}(z')]\}
$$
的任意固定系数。先用 $\delta$ 光滑化，误差在随后送 $\delta\downarrow0$ 时按固定阶 Hölder 消失。把一份反射到另一侧，撤去两份 $s$ 面预测。此时读数全为与 Walsh 交换的物理变量。按[真面余张量的带内计算](../frame/predict.md#所需的反射内积)用混色磁链及磁窗去碰撞，最后送 $\delta\downarrow0$。

具体地，含磁腿的连通式中，
$D_u$ 可换作 $\alpha(|u|^2{:X_e^2:}-{:X_u^2:})/2$。加回的磁平方消去了全部横向链。仅余的纵向磁平方与带内横向磁窗没有任何缩并。对两侧各一枚读数，记 $T_u=|u|^2ee^\top-uu^\top$，原始二荷对贡献 $\operatorname{tr}(T_uT_v)K(w)/4$。加回横向平方后净减 $\alpha^2(u\cdot v)^2 G(w)^2/2$。由于
$$
            \operatorname{tr}(T_uT_v)=|u|^2|v|^2+(u\cdot v)^2 ,
$$
恰为 (2) 右边。每侧只有一枚读数时其无条件均值为零，带内磁窗只留 $\exp\{zz'G(f,\theta_t g)\}$。故上式满足带内磁创新所需的矩假设，常数为这份二次型对组合系数的求和再加所用常数的平方。

带内论证只使用正转移、反向横向磁窗条件高斯律、上述矩假设以及磁窗指数矩，故在此仍适用。由其条件平方结论，取所加常数的一次项并极化，得 (2)。由[两端预测的稠密性](../frame/strip.md#两端预测的联合逼近)，带内窗的预测已张成满足定义的全部横向磁预测空间。此处所取的极限变量是 Walsh 层的预测，不将其联合律与真自旋层的预测等同。
