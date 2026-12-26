# 无散度消去接触项后的二荷频率上界

**研究推导，待复核。** 三维最近邻球面铁磁，固定有限 $N\ge3$，取偶周期立方盒的零场热力学极限 $\pi$，$\beta>0$ 固定。记
$$
 z=s^1+\mathrm i s^2,\qquad b_r^2=\pi(z_0^2\bar z_{r e_1}^2),
 \qquad j_i(x)=\beta(s_x^1s_{x+e_i}^2-s_x^2s_{x+e_i}^1).
$$
采用边中点 Fourier 约定。$K$ 为该平面的整数流协方差，$F(t)=\widehat K_{11}(0,t,t)$ 用离开零频率的连续代表。后文 $g$ 指同一平面的化学势体增压。

## 结论

对整数 $R\ge2$ 有
$$
 \boxed{\qquad
     F(1/R)\le \frac{C}{R^2}\sum_{r=1}^R r^4 b_r^2 .
 \qquad}                                                           \tag{1}
$$
特别若 $b_l\le C_0(R/l)^\rho b_R$ 对 $1\le l\le R$ 成立，$\rho<5/2$，则 $F(1/R)\le C_{\rho,C_0}R^3 b_R^2$。这些估计不用 W，也不要求已知零频谱值。

若 $m_*(\beta)=0$，可取常数 $a,\delta>0$ 使
$$
 \boxed{\qquad
        \frac{2g(t)}{t^2}
        \le C t^\delta+\frac C{R^2}\sum_{r=1}^R r^4 b_r^2,
        \qquad R=\lfloor t^{-a}\rfloor,\quad 0<t\le 2^{-1/a}.
 \qquad}                                                           \tag{2}
$$
故若 $p=\limsup_{r\to\infty}\log_r(r^3b_r)<3/2$，则有某个 $\eta>0$ 使 $g(t)\le C |t|^{2+\eta}$，$|t|\le1$。在[偶周期磁化率端点](../../continuity/endpoint.md)及该指数分支，[实磁窗的亏损 (2)](../onset/chemical.md#结论)在固定常数的宽二荷纪录上加强为 $d_R\ge c R^{-1+\eta}$。尚未达到三次增压上界，$p\ge3/2$ 时 (1) 也未给出统一幂次增益。

## 四腿移到两个点

令 $a,b$ 及 $c,d$ 分别是两条有向最近邻边。用[球面四腿配对](../../continuity/cut.md#两个交叉配对)的 $W$，在任一充分大偶周期图上有
$$
 \begin{aligned}
    \langle j_{ab}j_{cd}\rangle
         &=2\beta^2(W_{ac\mid bd}-W_{ad\mid bc}),\\
    \langle z_a z_b\bar z_c\bar z_d\rangle
         &=4(W_{ac\mid bd}+W_{ad\mid bc}).
 \end{aligned}
$$
两个配对权都非负，两式允许位置重合而保留标签。按[有界电荷换位](../../embedding/energy.md#有界电荷的局部换位)，第二行至多是 $\langle z_a^2\bar z_c^2\rangle$ 的常数倍。这里应用于冻结平面外投影后的 XY 图，说明半径的处理。先将 $a,b,c,d$ 处的平面半径限在 $[1/2,1]$，只损失常倍。确实给定其余点的平面外投影时，角积分连同外腿按各半径的非负幂展开，故逐坐标不减。接触这至多四个点的平面外作用只给上下有界乘数，球面先验独立且大半径区域有固定正质量。在所留区域，移动所经边的角强度至少 $\beta/4$，外腿的半径比也有界。作两次换位后再去掉限制即可。

在体极限利用 $z^2$ 两个实分量的正转移和沿最大坐标的反射 Cauchy，$\pi(z_0^2\bar z_x^2)\le b_{|x|_\infty}^2$。由不同边上整数流的协方差等于实角流二点的相反数，得到
$$
                |K_{ij}(x)|\le C b_{|x|_\infty}^2
                         \qquad(x\ne0).                            \tag{3}
$$
此处 $x$ 取两边起点之差。$x=0$ 时只用有界性。$b_1$ 一致离零，例如冻结角半径后只保留两点间的边，用 XY 余弦相关的边单调性及大半径的正概率即可。

## 把一处频率放大成一片

写 $k=(w,u)$，$u=(k_2,k_3)$。按[时间系数和横频单调性](../../infrared/decay.md#一条直线足够)，$\widehat K_{11}(w,u)$ 关于 $w$ 的 Fourier 系数 $c_n(u)=c_{-n}(u)$ 非负，$\sum_n c_n(u)=\widehat K_{11}(0,u)$。这些结论对一般分量数的适用性见[有限频率上界](../../uniform-phase-diagram/center/frequency.md#二内盒的曲率)。对几乎处处的 $u\ne0$，还有
$$
     c_n(u)=\int_0^{e^{-c|u|}}\lambda^{n-1}\,d\nu_u(\lambda)
                       \qquad(n\ge1),\qquad \nu_u\ge0 .
$$
这是以 $j_1(0)$ 为正时间半空间向量，反射过时间零层，反射改变法向边的符号，故一步的系数正是自配对。取正转移与横向平移的联合谱，横向边缘密度是 $c_1(u)$，再用[全联合谱锥](../../../../phase-diagram/work/erosion/cone.md)即可。核空间对应 $\lambda=0$，只影响 $n=1$。

对每个几何级数，二次矩和与总和之比是 $(1+\lambda)/(1-\lambda)^2$。因而
$$
 0\le \widehat K_{11}(0,u)-\widehat K_{11}(w,u)
   \le C (w/|u|)^2\widehat K_{11}(0,u).
$$
在 $|w|<c_1/R$、$1/R<k_2,k_3<2/R$ 取固定充分小的 $c_1>0$。由横频逐坐标单调性，上式说明 $\widehat K_{11}(w,u)\ge F(1/R)/2$。故可取固定非负光滑紧支函数 $\psi$，在坐标置换和各坐标反号下不变，支于 $1<|k|<3$，使
$$
           F(1/R)\le C R^3\int \psi(Rk)
                              \operatorname{Tr}\widehat K(k)\,dk .  \tag{4}
$$
只需在放大后的上述开盒中取一非零非负函数再对称化，用 $\widehat K\succeq0$ 即可。

## 消去原点的两阶

记 $v_i(k)=2\sin(k_i/2)$。由整数流无散度，$\widehat K(k)v(k)=0$。故 (4) 的迹可改成
$$
      \operatorname{Tr}\left[\widehat K(k)
             \left(I-3\,\frac{v(k)v(k)^\mathsf T}{|v(k)|^2}\right)\right].
$$
设 $L_{ij}(y)$ 是 $R^3\psi(Rk)$ 乘括号内矩阵的逆 Fourier 积分，允许 $y\in\mathbb R^3$。对称性给 $L_{ij}(0)=0$，因为原点处是标量矩阵且迹为零。整体反号还给 $\nabla L_{ij}(0)=0$。换元 $k=q/R$ 后，被积乘子在固定环带有一致各阶导数界，故任意 $A>0$ 都有
$$
       |L_{ij}(y)|\le C_A
           \min\{ |y|^2/R^2,\ (1+|y|/R)^{-A}\}.
$$
实际配对 $K_{ij}(x)$ 时要将 $y$ 取为两边中点之差，和 $x$ 相差至多一。由于频率测试支在基本区域内部，直接按起点的 Fourier 级数配对再吸收中点相移，以上逆积分正是所需的系数。

现在用 (3) 分壳。$|x|_\infty\le R$ 的和至多为 (1) 的右侧，包含 $x=0$ 处的 $O(R^{-2})$。其余壳用 $b_r$ 不增及 $A>3$，代价至多 $C R^3 b_R^2$，仍由前一和的后半段吸收。这证明 (1)。

最后 $m_*=0$ 时用[化学势的有限频率上界 (1)](../../uniform-phase-diagram/center/frequency.md#结论)，再用 $F(t^a)\le F(1/R)$ 即得 (2)。在 $p<3/2$ 时固定 $0<\sigma<\min(2,3-2p)$，则 $b_r^2\lesssim r^{-3-\sigma}$，可取 $\eta=\min(a\sigma,\delta)$。
