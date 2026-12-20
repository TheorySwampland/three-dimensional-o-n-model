# 梯度记录下的中心化指数矩与相对熵

取[五次恢复式](recovery.md)的图和零场 Gibbs 律 $\mu$，$N\ge2$，$Y=t\nabla s+\sqrt t\,\xi$，$\xi$ 是独立标准高斯，$t>0$。记 $\nu_Y$ 为后验自旋律，$\rho$ 为 $Y$ 的律。令
$$
 F(s)=\sum_i f_i\cdot s_i+\sum_{e=ij}d_e\,s_i\cdot s_j,\qquad
 D_t(f,d)=(1+t^{-5})\sum_i|f_i|^2+(1+t^{-2})\sum_e d_e^2 .
$$
系数有有限支撑，可任意变号。令 $\mu_F=e^F\mu/\mu(e^F)$，$\rho_F$ 为先抽 $\mu_F$ 再用同一高斯记录通道的记录律。常数只依赖于 $N$、图度及原耦合度的共同上界。

## 结论

给定 $Y$ 后独立抽取 $s,s'$ 两份后验自旋，则
$$
 \boxed{\quad
 \mathbb E_\rho \nu_Y(e^{F-\nu_Y F})
 \le \mathbb E_\rho[\nu_Y(e^F)\nu_Y(e^{-F})]
 \le e^{C D_t(f,d)} .
 \quad}                                                             \tag{1}
$$
从而有两个方向的相对熵损失上界，
$$
 \boxed{\begin{aligned}
 0&\le D(\mu\Vert\mu_F)-D(\rho\Vert\rho_F)\le C D_t(f,d),\\
 0&\le D(\mu_F\Vert\mu)-D(\rho_F\Vert\rho)\le C D_t(f,d).
 \end{aligned}}                                                     \tag{2}
$$
无穷图也可只记录接触 $f$ 支撑的边和 $d$ 支撑的边。若还记录其它边，仍用同一估计。估计对确定性的 $f,d$ 一致。它不允许在看过记录后无代价地选择 $f,d$。

## 截断读数

以下写 $P_i$ 为 (1) 所用图上的[自旋差多项式](recovery.md#一个局部多项式)，$\widehat s_i$ 为其去偏读数。对每条边有
$$
 \widehat C_e=1-\tfrac12|Y_e/t|^2+\tfrac{N}{2t},\qquad
 \mathbb E(\widehat C_e\mid s)=C_e=s_i\cdot s_j .
$$
因此对局部变量 $U_i=f_i\cdot\widehat s_i,\ U_e=d_e\widehat C_e$，设
$$
 q_i=(1+t^{-5})|f_i|^2,\qquad q_e=(1+t^{-2})d_e^2 .
$$
在任意给定自旋下有 $\mathbb E[U_l^2\mid s]\le C q_l$。把每一项单独截到 $[-1,1]$，记截断值为 $V_l$，并令 $\widehat F(Y)=\sum_l V_l$。有
$$
 |\mathbb E[U_l-V_l\mid s]|\le C q_l,\qquad
 \operatorname{Var}(V_l\mid s)\le C q_l.
$$
每项只读固定数目的实高斯，按所用边是否重叠作冲突图，最大度有界。分成有界种颜色，每种给定自旋后相互独立。对中心化的截断项，用 $e^x\le1+x+C_b x^2$ 于 $|x|\le b$，再对颜色作 Hölder，故每个固定 $a$ 满足
$$
 \mathbb E[\exp\{a(\widehat F-\textstyle\sum_i f_i\cdot P_i
                       -\sum_e d_e C_e)\}\mid s]\le e^{C_a D_t(f,d)} .
                                                                         \tag{3}
$$
这一截断是施加在乘完测试系数的每个标量上。未经截断的五次高斯多项式一般没有非零指数矩。

在原律下，
$\sum_i f_i\cdot(s_i-P_i)$ 的对数指数矩由[单点中心化式 (3)](recovery.md#一个局部多项式)控制。改用 $\mu_F$ 也有
$$
 \log\mathbb E_{\mu_F} \exp\left\{a\sum_i f_i\cdot(s_i-P_i)\right\}
             \le C_a\left(\sum_i|f_i|^2+\sum_e d_e^2\right).           \tag{4}
$$
事实上，给定除 $i$ 外的自旋，条件密度只改变一个模长至多 $|f_i|+\sum_{e\ni i}|d_e|$ 的指数。沿此指数作线性插值，或对条件均值在插值参数上求协方差导数，得到
$$
       |\mathbb E_{\mu_F}[s_i-P_i\mid s_{\ne i}]|
                     \le C\left(|f_i|+\sum_{e\ni i}|d_e|\right).
$$
余下的中心化项仍可按不相邻点分组，条件独立和有界性不变。条件均值项乘回 $|f_i|$ 后用二次均值上界即可。因此无论实际生成自旋的是 $\mu$ 还是 $\mu_F$，都有
$$
                    \mathbb E e^{a(F-\widehat F)}\le e^{C_a D_t(f,d)}.
                                                                         \tag{5}
$$

## 两份后验

先用 $\mu$ 生成自旋。Jensen 给 (1) 的第一步。第二步把双份后验中的 $F(s)-F(s')$ 写为
$$
                 (F(s)-\widehat F(Y))-(F(s')-\widehat F(Y)).
$$
两份各自与 $Y$ 的联合律都是原联合律，故 Cauchy–Schwarz 和 (5) 的 $a=2,-2$ 给上界。若原来用 $\mu_F$ 生成自旋，两份也取相应的后验，则同样的估计仍成立。

两种联合律的相对熵等于其自旋边缘的相对熵，因为从自旋到记录的通道相同。按记录边缘分解，(2) 第一行之差恰为
$$
       \mathbb E_\rho[\log\nu_Y(e^F)-\nu_Y F].
$$
它非负，并由 (1) 和 Jensen 至多为 $C D_t(f,d)$。第二行用改动律及 $-F$ 相同即得。

## 对均匀小场的后果

在三维偶周期立方体用 $V$ 记体积，$\mu_h$ 表示外加 $h\sum X_i$，$\rho_h$ 为对应记录律。设 $\mu$ 的逆温度为 $\alpha$，$\nu_Y$ 的逆温度正是 $\alpha+t$，实场为 $\nabla^*Y$。设 $P_{\alpha,L}(h)$ 为每点压强增量。由 (1)、(2)，
$$
 \begin{aligned}
 0&\le P_{\alpha,L}(h)-V^{-1}D(\rho\Vert\rho_h)
       \le C h^2(1+t^{-5}),\\
 0&\le V^{-1}\mathbb E_\rho
        \log\frac{Z_{L,\alpha+t}(\nabla^*Y+h e_X)}
                       {Z_{L,\alpha+t}(\nabla^*Y)}
       \le C h^2(1+t^{-5}).
 \end{aligned}                                                       \tag{6}
$$
两行的中间量相同，因为原零场下纵向均值为零。后验中心化压强先按真实记录律平均。还成立更直接的非对数界
$$
 \mathbb E_\rho
 \frac{Z_{L,\alpha+t}(\nabla^*Y+h e_X)
       Z_{L,\alpha+t}(\nabla^*Y-h e_X)}
      {Z_{L,\alpha+t}(\nabla^*Y)^2}
             \le\exp(C V h^2(1+t^{-5})).
$$

假设 $N\ge3$ 且体磁化率 $\chi(\alpha)=\infty$，取 $t=h^{1/10}$。由[盒涨落下界](field.md#不可和时的积分下界)，$h^2(1+t^{-5})=O(h^{3/2})=o(P_\alpha(h))$。故
$$
 \boxed{\qquad
       \lim_{h\downarrow0}\limsup_{L\to\infty}
       \left|\frac{D(\rho\Vert\rho_h)}
                        {V P_\alpha(h)}-1\right|=0 .
 \qquad}                                                            \tag{7}
$$
这里先过体积上极限，不要求每点记录熵本身已证明存在热力学极限。固定 $t>0$ 也有同一结论。若轴向体磁化率有限，所用压强尺度为 $O(h^2)$，上述推导不能再给 (7)。

因此在任意不可和点，强度趋于零且只观察邻差的记录已经携带了相对于弱均匀磁场的全部首阶反向相对熵。此处尚未比较典型随机梯度场背景下的压力与同温度无背景的均匀增压。两者的差异正是将该现象用于相变阈值时还需控制的量。
