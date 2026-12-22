# 通过场方向平均控制全图角度截断

采用[固定整层](end.md)的柱和 $\mu_\theta,\ell,d,h$，设 $\beta$ 是有序点，$m>0$。本页把[有限总场的单层隔离](pin.md)推广到两张固定自旋的整层。令 $H=2^{4k}$，总是先取 $L\to\infty$，再取整数 $k\to\infty$。以下为研究推导，待复核。

## 结论

有
$$
       \boxed{\qquad
           \lim_{k\to\infty}\limsup_{L\to\infty}
                            L_+^{\mathsf T} K L_-=0 .
             \qquad}                                                \tag{1}
$$
即使 $\beta A$ 随截面增大，两端场的**全部**角响应也被第零层隔开。下文在一个固定区间平均共同的场方向，左边本身与此方向无关。

## 一　只计离开本端的能量

沿用[两色终点](pin.md#一两个端点概率)的 $a_i,b_i,M_i,N_i,x_i,y_i,v_i,A_{ij},c_{ij}$。这里 $M_i,N_i$ 是两种符号均值。取
$$
  q_i=\ell_i y_i,\qquad q'_i=d_i x_i,\qquad
  u_i=M_i[\ell\mathbf1_V]/M_i,\qquad
  z_i=N_i[d\mathbf1_S]/N_i .
$$
则 $Bu=q\mathbf1_V,\ B'z=q'\mathbf1_S$。按[互伴随公式 (3)](../../continuity/scalar-variance/adjoint.md)，
$$
  \gamma_\theta:=\mu_\theta\sum_V q_i z_i
        =\cos\theta\sin\theta\,L_+^{\mathsf T}K L_- .
$$
更精确地，求平均前 $\sum_V q_i z_i=\cos\theta\sin\theta\, L_+^{\mathsf T}K^2 L_-$，其二阶矩由[跨端计数 (5)](end.md#三给定象限角以后)一致控制。

在 $u$ 的能量式中写 $f=\mathbf1_V$。将源项配成平方给出
$$
 \begin{aligned}
 \mu_\theta\!\left[
      \sum_{\{i,j\}}c_{ij}(u_i-u_j)^2+
             \sum_i(q_i+q'_i)(u_i-f_i)^2\right]
     &=\mu_\theta\sum_i\left[(q_i-q'_i)f_i^2+2q'_i f_i(f_i-u_i)\right]\\
     &= 2\cos\theta\sin\theta\, L_+^{\mathsf T} K(h-L_+) .
 \end{aligned}                                                       \tag{2}
$$
等式用 $\mu_\theta q_i=\mu_\theta q'_i$，以及第一色终点不在 $V$ 的概率。对 $z$ 换端、换色即可。因此用[离端计数 (4)](end.md)，有
$$
    \mu_\theta\mathcal E\le C,\qquad
    \mu_\theta\operatorname{av}_{\Lambda_0}
               [(x+y)(u^2+z^2)]\le C/H ,
             \quad
    \mathcal E=\sum_{\{i,j\}}c_{ij}
                    \big[(u_i-u_j)^2+(z_i-z_j)^2\big].                \tag{3}
$$
常数可依赖 $T,\beta$，下同。零场点按[补正场的极限](pin.md#一两个端点概率)处理。

## 二　对同一次旋转积分

用[电阻估计](resistance.md)的 $\zeta=2^{-k}$、$\delta=2^{-j}$，$k\le j\le2k$。仍取该文第三节的两个事件 $G_-,G_+$，分别要求第一、二色在零层的条件平均足够大且各带重置后的符号磁化逆矩有界。两事件现依赖 $\theta$。令 $G=G_-\cap G_+$，则
$$
               \limsup_L\sup_{\theta\in I}\mu_\theta(G^c)
                       \le C e^{-c/\zeta},\qquad I=[\pi/6,\pi/3].     \tag{4}
$$
该文电阻界 (2) 及[电流界 (1)、层均值界 (3)](potential.md)仍成立，误差可对 $\theta$ 一致。说明三个改动。

* 强场选向中的两根坐标均有至少 $m/2$ 的目标值。固定带上的自旋坏事件直接用[中部密度界 (2)](end.md#一中部相对于真空的密度)比较，先看真空加一次场的层平均及局部测试。因而该文 (3)–(5) 的估计和层均值替换仍可用，只须一开始把 $d$ 所表示的门槛选足够小。此门槛与本页第二色场表无关。旋转角在紧区间变化时，局部替换误差在固定 $H$ 下直接由真空误差乘 $C e^{2H}$ 控制。
* 由实际自旋转为条件磁化的证明在给定**全部**象限角后进行。所用坏盒及局地振幅读数在中部，六路和重置的估计只要求给定符号图铁磁、非负场和局部有界参数。故相同证明给 (4) 和电阻界，仍有 $p=1.01$。没有将全图符号均值当成中部可测函数。
* 电流的次高斯界只要求场同向。局部多项式部分用第一点的层替换，控制 $u,z$ 用 (3)。这样电流及层均值两式的证明不变。

对固定 $\theta$，若直接用原来[截断式 (4)](pin.md#二单调事件的导数只付一次)，会在坏事件前面多乘端场总量。改用以下关系。$G_-$ 同时对 $\alpha$ 的所有坐标和 $\theta$ 不增，$G_+$ 同时不减。对 $\alpha$ 的单调性见电阻证明，关于 $\theta$ 的单调性来自第一色场下降、第二色场上升及条件 Ising 的正关联。对依赖二者的光滑同向单调函数 $0\le g\le1$，
$$
 \begin{aligned}
    \frac{d}{d\theta}\mu_\theta g
       &=\mu_\theta\!\left[\partial_\theta g
                          +g\sum_i(q_i-q'_i)\right]\\
       &=\mu_\theta\!\left[\partial_\theta g+
                                        \sum_i v_i\partial_{\alpha_i}g\right].
 \end{aligned}                                                       \tag{5}
$$
第一步是把全部场同时旋转，配分不变。第二步用 $B1=q,\ B'1=q'$。各导数同号，因此
$$
     \int_I\mu_\theta\sum_i v_i|\partial_{\alpha_i}g|\,d\theta
        \le \left|\mu_{\pi/3}g-\mu_{\pi/6}g\right| .
$$
对事件指标先在 $(\theta,\alpha)$ 上作正卷积。可从更大的紧子区间 $I'\subset(0,\pi/2)$ 出发，仍按 (4) 的证明使整个 $I'$ 满足同样的界。固定 $L,k$ 时 $\mu_\theta$ 的角密度随 $\theta$ 在 $L^1$ 连续，端点卷积平均的坏概率上极限不超过 $I'$ 内最大坏概率，也可直接把积分端点选在 $I'$ 的几乎处处连续片上。于是对两个指标乘积，导数的积分代价在极限中至多为 $C e^{-c/\zeta}$。这里卷积尺度先在固定图上趋零。

## 三　跨端交量

在[输运剖面](pin.md#二单调事件的导数只付一次)的分部积分中，剖面在 $R_\delta$ 的 $l=\lfloor\delta A\rfloor$ 道割从零增到一。代入上节的截断乘积，先在 $I$ 积分。删去源项的坏事件只付 $C\mu_\theta(G^c)^{1/2}$，由第一节的二阶矩得到。剖面导数外的截断误差用 (5)。于是由[实际电流分解 (6)](pin.md#三剩下的一项是实际电流)和[尺度估计 (3)](memory.md#一用能量很小的一段过渡)，
$$
       \int_I\gamma_\theta\,d\theta\le
           C e^{-c/\zeta}+ C\delta^{1/4}+
           C\left(\int_I\mu_\theta\mathcal E_{R_\delta}\,d\theta\right)^{1/2}
           +o_L(1).
$$
这里 $\mathcal E_{R_\delta}$ 仍增厚二十层，$c$ 可缩小。对给定 $k,L$ 选积分能量最小的带，由有界重叠和 (3)，根号项至多为 $C/\sqrt{k+1}$。最后 $\int_I\cos\theta\sin\theta\,d\theta>0$，先送 $L$ 再送 $k$，得到 (1)。
