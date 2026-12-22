# 条件横向响应的首阶误差等式

**研究推导，待复核。** 固定有限 $N\ge3$，在 W 和 $1<\rho<3/2$ 的[全色磁链](../polar/all.md#恢复全部含磁腿的词)子列上。取实轴 $X,Y$，均含 $\sqrt2$。用纵场 $t X_f$ 在原图抽取两轴所在平面的全部平方振幅 $a$，$f$ 非负非零光滑紧支；给定 $a$ 后用条件 XY 图，场仍为 $t X_f$，不重新抽振幅。沿用[首阶响应](../longitudinal/response.md#结论)的帽号、$X_g^\circ$ 和
$$
             W_a(h,k)=t(\widehat{Y_hY_k}-\langle Y_hY_k\rangle_t).
$$
$h,k$ 为实光滑受控窗，$|h|,|k|\le C f$。置 $p=G*f$，$q_h=(G*h)/p$。以下 $o(1)$ 先取偶周期热力学及格距上极限，再送 $t\to\infty$。[磁线性投影](energy.md#磁线性投影的记法)用 $X^\circ[u]$ 表示，其与格点读数的均方误差在最后送光滑磁窗的逼近误差趋零。

## 两个非负误差

先取 $h=f\theta$，$\theta$ 为任意实光滑函数，在 $f$ 支撑附近有界。记 $q=q_h$，$\ell=(\theta-q)^2$。在抽到的角图中按[双角展开](current.md#给定同一份边计数)抽边计数 $n$，只扭源边，表为 $\theta$。$\operatorname{Var}_n$ 是在给定 $a$ 后对这份计数的方差，$\mathbb E_t$ 在外面对原图取期望。则
$$
 \boxed{\begin{aligned}
    3\,\mathbb E_t|W_a(h,h)-X^\circ[pq^2]|^2
       &+\frac1{2t^2}\mathbb E_t\operatorname{Var}_n
                          \big(V_n(\theta)-N(\ell)\big)\\
                &=\mathcal J(q)+o(1).
 \end{aligned}}                                                       \tag{1}
$$
$\mathcal J$ 是[逆核跳跃积分](energy.md#能量恒等式)，不含时间定标系数 $\alpha$。式 (1) 也可以完全在逐次取限的共同聚点上读作等式。特别在 $G$ 为**单一 Yukawa 核，含牛顿核**时，
$$
    \boxed{\qquad
      W_a(h,k)-X^\circ[p q_h q_k]\longrightarrow0
                                  \quad\text{于二阶范数} .
        \qquad}                                                       \tag{2}
$$
(2) 允许全部受控 $h,k$；给定的振幅也可换为任意包含 $X,Y$ 且维数小于 $N$ 的固定块的振幅。对于原条件 XY 图还得到如下有号极化。取 $h=f\theta$，$k=f\varphi$，写 $[B]_n=B-\mathbb E_n B$，则
$$
      t^{-1}\big[V_n(\theta,\varphi)
                  -N((\theta-q_h)(\varphi-q_k))\big]_n\longrightarrow0
                                             \quad\text{于二阶范数}. \tag{3}
$$
此处的计数定在同一份零扭转权。单一核时这些读数的条件二阶误差在除以 $t^2$ 后一起消失，未在每个振幅样本上声明无误差。

## 源边计数的拟合量

在[正平方恒等式 (4)](current.md#源边上的任意有号测试)中，先取任意实光滑 $\ell$，条件 XY 图只受 $f$ 的场。按[条件换场 (1)](../longitudinal/change.md#结论)连同其导数，在原振幅律下一阶范数有
$$
    \frac{\widehat X_{f\ell^2}}t \to\int f\ell^2 p,\qquad
                       \operatorname{Var}_a X_{f\ell}\to0,\qquad
    \frac{\partial_z K_z(\theta)|_0}{t^2}
                          \to \int f\ell\,p(\theta-q)^2 .             \tag{4}
$$
第三式具体地令 $F=f+zf\ell$，$R_F=(I+G(F-f)/p)^{-1}G$。由[源边方差](current.md#只扭源边时的物理导数)，$K_z/t^2$ 的极限及导数按
$$
             \int F\theta^2 p-\langle F\theta,R_F F\theta\rangle
$$
求取。两端求导给 $-2\int f\ell\theta p q$，中间用 $R'_f=-G(f\ell/p)G$ 给 $+\int f\ell p q^2$。相加即为 (4)。这里只有一阶导数，换成 $F=f e^{z\ell}$ 不变。

代入正平方并取 $\ell=(\theta-q)^2$ 得
$$
  \frac1{2t^2}\mathbb E_t\operatorname{Var}_n(V_n(\theta)-N(\ell))
     =\frac{\mathbb E_t Q(\theta)}{t^2}
                  -\int f p(\theta-q)^4+o(1).                        \tag{5}
$$
若取其它 $\ell$，右边另加 $\int fp(\ell-(\theta-q)^2)^2$。在场支撑外 $\ell$ 的延拓无关紧要。

## 角流的四次项

把[物理四导数 (5)](current.md#只扭源边时的物理导数)除以 $t^2$。条件均值项和条件二点项按原图 W 取极限。纵向条件方差趋零。由[条件换场的导数](../longitudinal/change.md#结论)，
$$
       t\,\operatorname{cum}_a(X_{f\theta^2},Y_h,Y_h)
                       \longrightarrow -\int f\theta^2 p q^2 .
$$
最后一项用 $\widehat Y_h=0$ 得
$$
       t^2\mathbb E_t\kappa_{4,a}(Y_h)
          =t^2\kappa_{4,t}(Y_h)-3\mathbb E_t W_a(h,h)^2 .
$$
第一项在每个固定 $t$ 先送格距后为零。于是
$$
       \frac{\mathbb E_t Q(\theta)}{t^2}
          =\int f p(\theta^4-4\theta^3q+6\theta^2 q^2)
                       -3\mathbb E_t W_a(h,h)^2+o(1).
$$
减去 (5) 中的四次幂，只剩
$$
          4\int h p q^3-\int f p q^4
                         -3\mathbb E_t W_a(h,h)^2 +o(1).             \tag{6}
$$
按[任意有号纵窗的投影](../longitudinal/response.md#条件三阶响应)，
$$
      \mathbb E_t W_a(h,h)X_g^\circ\to\int g p q^2
                               \qquad(g\in C_c^\infty,\ g\ \text{实}).
$$
故 $\mathbb E_t W_a(h,h)^2=\mathcal E(pq^2)
   +\mathbb E_t|W_a(h,h)-X^\circ[pq^2]|^2+o(1)$，只须用固定磁测试先作有限逼近。将[能量恒等式 (1)](energy.md#能量恒等式)代入 (6)，得 (1)。

## 极化、零点和更大块

无跳跃时 (1) 两项各自趋零。对 $\theta+\varphi,\theta-\varphi$ 用同一份 $a,n$ 并相减，即得 (2)、(3) 的光滑比例形式。一般核时，把 (1) 看作 $\theta$ 的四次型，可在两项误差相加后对任意四个有号测试极化，右边为
$$
   \tfrac12\int dx\int J(dz)\,p(x)p(x+z)
             \prod_{i=1}^4(q_{h_i}(x+z)-q_{h_i}(x)).
$$
若左边写成两份双线性误差的内积，取三种配对的平均。没有把单一配对直接等同于这个核。

对于全部受控窗 $h$，可直接在有限图取 $\theta=h/f$，在零点任取零。**不**先把 $W_a(h,h)$ 中的 $h$ 改为截断窗。需要延拓的是 (4) 和物理四导数中的若干已定标项。$f$ 乘 $\theta,q$ 的任意固定多项式都连续，且可按[去掉内部支撑](../longitudinal/change.md#去掉纵向变化的内部支撑限制)用 $f>\epsilon$ 内的光滑窗逼近，误差受 $C f\mathbf1_{\{f\le2\epsilon\}}$ 控制。分项说明如下。

* 均值除以 $t$ 的误差直接用纵向磁化非负，取平均后按 W 控制。条件磁协方差的误差用 Cauchy 及全方差公式，其二阶费用的格距上极限由同一窗误差的 $G$ 范数平方控制，与固定 $t$ 无关。横向二点亦同。连续磁窗的格距极限只须用光滑上包络及磁矩界。因而 (4) 的纵向方差结论及各二点均允许上述非光滑窗。
* 纵窗方向 $r$ 作用在条件二点上的导数 $t\operatorname{cum}_a(X_r,Y_h,Y_h)$，用[换场 (3)](../longitudinal/change.md#去掉纵向变化的内部支撑限制)逐点拆正负，绝对值至多 $C t^{-1}\widehat X_{|r|}$。误差同第一项；该有限图估计不需要 $r$ 的光滑性。对 $K$ 求导时还含 $f\ell\theta$ 这类普通横向窗，及 $X_{f\ell}$ 与 $X_{f\theta^2}$ 的条件协方差，已由前一项处理。

这样 (1) 对受控 $h$ 和上述比例仍成立。极化给一般受控的 $h,k$。

最后对含这两轴的固定较大块，记其振幅为 $a'$。条件于 $a,a'$ 后，平面内角图条件律只由 $a$ 决定，因球面测度按各正交子块的半径分解，作用和场都在块内相加。故 $W_{a'}=\mathbb E_t[W_a\mid a']$。另一方面[一块振幅的纵向预测](../longitudinal/learn.md)使每个固定 $X_g^\circ$ 与其 $a'$ 条件均值在二阶范数相差 $o(1)$，这里要用块维数小于 $N$。以这些磁窗逼近 $X^\circ[p q_h q_k]$ 再用条件收缩，即得 (2)。一般核时相同的收缩给 (1) 首项在较大块的上界。
