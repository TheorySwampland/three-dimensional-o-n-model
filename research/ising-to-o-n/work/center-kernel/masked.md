# 省略端场方向后的布朗桥

## 设定

沿用[中段边缘输运](../infrared/hodge.md#两个不同平面的整体旋转)及[层间布朗桥](heat.md)。$N\ge5$，端面距离为 $n$，横截面面积 $A$，中间三分之一从 $a=\lceil n/3\rceil$ 到 $d=\lfloor 2n/3\rfloor$。取五个正交单位轴 $X,T,U,Y,Z$，$c,b>0$，$c^2+b^2=1$。外场取为
$$
       L(cX+bT)+R(cX+bU)+W X ,
$$
其中 $L,R$ 是左右端面上的非负场，$W$ 在中间三分之一上为 $w_n=b_n\log(2n)/n^2$。记 $K$ 为横向二点，$u=KL,v=KR,\gamma=L^{\mathsf T}K R$。用 $S_t$ 表示接入布朗桥的整层，整数处是原来的自旋。对 $a\le t\le d$ 记
$$
 \begin{aligned}
     P_t&=\mathbb E[L\cdot Y\mid S_t],& x(t)&=\mathbb E P_t^2,\\
     Q_t&=\mathbb E[R\cdot Y\mid S_t],& y(t)&=\mathbb E Q_t^2.
 \end{aligned}
$$
仍有 $x(t),y(t)\le C A/n$，$x(t)y(t)\ge\gamma^2$，$x$ 不增、$y$ 不减，二阶矩损失为[预测梯度积分](heat.md#一连续切口)。左侧的角速度估计可在 $T,Y$ 平面做，右侧在 $U,Y$ 平面做，只付固定常数 $b^{-2}$。把 $u_i(t),v_i(t)$ 定为相邻两真实层 $u,v$ 值的线性插值，$i$ 指横截面坐标。则
$$
       \mathbb E S_{t,i}^T=b u_i(t),\qquad \mathbb E S_{t,i}^U=b v_i(t).
$$

## 一　省略一个分量后的速度

在整层各点都不读 $T$ 分量，记记录为 $O_t=\operatorname{pr}_{T^\perp} S_t$。定义
$$
   P_t^0=\mathbb E[L\cdot Y\mid O_t],\qquad
   x_0(t)=\mathbb E(P_t^0)^2,\qquad M_i(O_t)=\mathbb E[S_{t,i}^T\mid O_t].
$$
则 $0\le M_i\le1$。确实，给定**全图**各点除 $T$ 分量外的坐标，$T$ 符号是只有非负场的铁磁 Ising，条件磁化在零和一之间。桥上省略的高斯噪声均值为零，且独立于保留记录，故由[插值 (1)](heat.md#一连续切口)及再次条件化得结论。

对任意光滑有界且有界梯度的测试 $\phi(O_t)$，
$$
      b\mathbb E[P_t^0\phi]
         =\mathbb E\sum_i M_i(O_t)\partial_{i,Y}\phi .
$$
因为对整图及布朗桥在 $T,Y$ 平面同时旋转，$Y$ 分量的速度为 $T$，其它保留分量不变，只有左端场贡献对数密度导数。故
$$
 \boxed{\qquad
      |\mathbb E[P_t\phi(O_t)]|^2
          \le b^{-1}U(t)\,\mathbb E|\nabla\phi(O_t)|^2 ,
             \qquad U(t)=\sum_i u_i(t).
 \qquad}                                                             \tag{1}
$$
这给出[中段输运速度](../infrared/hodge.md#有限转角和零角)的一阶投影版本，使用二次梯度代价。$t$ 非整数时取 $\phi=P_t^0$，梯度在每个固定图、固定 $t$ 下有界，得
$$
                  x_0(t)^2\le b^{-1} U(t)\,E_0(t),\qquad
               E_0(t)=\mathbb E|\nabla P_t^0(O_t)|^2 .                \tag{2}
$$
省略 $U$ 轴、改看右端时完全相同。这里 $U(t)$ 表示左响应总和，字母 $U$ 单独出现仍表示右端独有的轴。

## 二　省略引起的协方差

取 $t=k+s$，$0<s<1$。令 $r_s$ 为[整层热卷积](heat.md#一连续切口)中来自右端的因子，$\nabla_0$ 表示保留坐标的梯度。置
$$
 \begin{aligned}
   C_t(O_t)
     &=\operatorname{Cov}(P_t,\nabla_0\log r_s(S_t)\mid O_t)\\
     &=\frac{\beta}{1-s}
             \operatorname{Cov}(L\cdot Y,
                     \operatorname{pr}_{T^\perp}S_{k+1}\mid O_t).
 \end{aligned}
$$
第二个等式用完整切口上的左右条件独立和
$\nabla\log r_s(S_t)=\beta(\mathbb E[S_{k+1}\mid S_t]-S_t)/(1-s)$。
若保留全部坐标，该协方差为零。省略时则有
$$
 \boxed{\qquad
      -\beta x_0'(t)=E_0(t)
                       -2\mathbb E[\nabla P_t^0(O_t)\cdot C_t(O_t)].
 \qquad}                                                             \tag{3}
$$

为证此式，设 $\psi$ 为记录的光滑紧支函数。由一正一反的两热方程，直接对积分微分得
$$
  \beta\frac{d}{dt}\mathbb E[(L\cdot Y)\psi(O_t)]
   =\mathbb E\left[P_t\left\{
       \tfrac12\Delta\psi(O_t)+\nabla_0\log r_s(S_t)\cdot\nabla\psi(O_t)
                                     \right\}\right].
$$
把 $L\cdot Y$ 和 $P_t$ 都换成一也成立。设 $\rho_t,\zeta_t$ 是 $O_t$ 的密度及其乘 $P_t^0$ 后的密度，点表示 $t$ 微分。对 $\int \zeta_t^2/\rho_t$ 求导，分别以 $2P_t^0,-(P_t^0)^2$ 测 $\dot\zeta_t,\dot\rho_t$。二阶项合并给负梯度平方，漂移项给两倍条件协方差，即得 (3)。开步的紧子段内，密度及其带有界插入的版本都是均值有界的高斯混合，梯度及二阶导数的分部积分可由截断后去极限得到。

$x_0$ 在各整数处两侧连续，且 (3) 可积分至步端点。说明如下。在一步上，给定两真实层的保留部分 $V_0,V_1$，
$$
      O_t=(1-s)V_0+s V_1+\sqrt{s(1-s)/\beta}\,\xi_0 ,
$$
噪声独立。$s\downarrow0$ 时去掉 $s V_1$ 使连同端点及 $L\cdot Y$ 的联合律总变差至多 $O(\sqrt s)$，常数可依赖截面，比较相同协方差的高斯即可。平方预测范数是
$\sup_\psi\mathbb E[2(L\cdot Y)\psi(O_t)-\psi(O_t)^2]$，可限 $|\psi|\le\|L\cdot Y\|_\infty$，故其改变量趋零。去掉后是 $V_0$ 加独立噪声，数据处理及有界连续函数逼近给极限。另一端交换 $V_0,V_1$。在 $s\downarrow0$ 时 $C_t$ 有界，由 (3) 和二次均值可知 $E_0$ 在零端可积。在 $s\uparrow1$ 时可反向计算
$$
   \beta x_0'(t)=E_0(t)-
       2\mathbb E[\nabla P_t^0\cdot C_t^{\rm left}],
       \qquad C_t^{\rm left}=
       \frac{\beta}{s}\operatorname{Cov}
            (L\cdot Y,\operatorname{pr}_{T^\perp} S_k\mid O_t).
$$
这是直接对含插入的左端测度使用反向热方程。这里 $C_t^{\rm left}$ 在一端有界。也可由
$\nabla P_t^0=C_t+C_t^{\rm left}$ 验证反向式，等式由高斯条件化微分得到。故 $E_0$ 在一端也可积。由最后一个等式，$C_t$ 的平方也可积。

## 三　显著样本的必要条件

若 $m_*=0$ 且出现固定中心平移异常，沿[两平面端场的显著样本](../infrared/hodge.md#两个不同平面的整体旋转)，
$$
                   \int_a^d U(t)\,dt\le C n^2\gamma/b_n,
                   \qquad b_n\to\infty ,
$$
右侧响应总和也有同样界。记 $h=(a+d)/2$。可以选择左侧与 $I=[a,h]$ 或右侧与 $I=[h,d]$，使该侧完整预测的平方范数在整个 $I$ 上至少为 $\gamma$，因为 $x(h)y(h)\ge\gamma^2$。右侧时把时间反向，以下按选择到左侧书写。

由 (2)、(3)，有
$$
 \boxed{\qquad
   \frac1{|I|}\int_I\frac{x_0(t)}{x(t)}\,dt
     \le \frac{C}{\sqrt{b_n}}
       \left(1+\gamma\int_I
                \frac{\mathbb E|C_t|^2}{x(t)^2}\,dt\right)^{1/2}.
 \qquad}                                                             \tag{4}
$$
事实上 (3) 给
$E_0\le-2\beta x_0'+4\mathbb E|C_t|^2$。再用 $0\le x_0\le x$ 和 $x$ 不增，
$$
    \int_I \frac{-x_0'}{x^2}
       =\frac{x_0(a)}{x(a)^2}-\frac{x_0(h)}{x(h)^2}
                  +\int_I x_0\,(1/x^2)'
       \le \frac{2}{x(h)}\le\frac{2}{\gamma}.
$$
对 (2) 的平方根除以 $x$ 作 Cauchy 即得 (4)。

故若省略端场方向仍在时间平均保留固定比例的预测平方范数，那么
$$
             \gamma\int_I\frac{\mathbb E|C_t|^2}{x(t)^2}\,dt
                              \ge c\,b_n.
$$
在完整观测下，相同的加权梯度预算仅为
$\gamma\int_I \mathbb E|\nabla P_t|^2/x(t)^2\le\beta$。这里保留的是一个真实的条件协方差。把省略后的记录直接当作 Markov 切口会漏掉它。
