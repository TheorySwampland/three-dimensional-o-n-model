# 有序两侧的角涨落与流响应

**研究推导，待复核。** 将[有序侧的整荷和真磁通](../match/phase.md)推进到相对不变方向的首阶角涨落。以下比较有序半轴，未将该区的结论用于临界点。沿用角的定向 $D\theta=\theta_y-\theta_x$，实际流的正向以此角差的 Fourier 变量计。

## 三种次序

平衡两侧的单位用每格步刚度 $\sigma$ 和观测格步长度 $r$。记
$$
       v_e(h)=\frac{h_{i(e)}(x_e/r)}{\sqrt{\sigma}\,r^{3/2}},
         \qquad f,h\text{ 为光滑紧支实测试} .
$$
$x_e$ 为边中点。各自使用自己的正角概率。实角流以 $j$ 记，真实净流或单位磁通只在扭转权中读。选取如下。

* **XY。** 固定任一 $m_\beta>0$ 的有序温度，取方向为 $(1,0)$ 的平移遍历相，或从[旋转混合](../../../ising-to-o-n/work/continuity/state.md)取出不变角 $U$ 再除掉它。$\sigma=\rho_\beta$，$j_e=\beta\sin(D\theta)_e$，$Z_x=e^{i\theta_x}$，$a_b=E\operatorname{Re}(Z_x^b\bar U^b)>0$。取 $r\to\infty$。
* **固定格距 GG。** 取[固定层长波定理](variance.md)中的有序普通质量，先取这一层的热力学极限。$j_e=Y_e=c(D\theta-2\pi k)_e$，$\sigma=c w$，$w$ 是动能单位的[层 Maxwell 留数](../current/zone.md#结论)。$a_b=\sqrt{m_b}$，$\bar U^b=\bar U_b$，$r\to\infty$。
* **连续 GG。** 取[连续角场长波结论](pass.md#结论)的普通质量及单位荷平台假设。$j_e=Y_e$，$\sigma=c w_t$，$w_t$ 是连续模型的 Maxwell 留数，$c=c_e^2\epsilon$。$r=L/\epsilon$，先去格距，再送物理长度 $L\to\infty$。使用任一固定半径的[修正角](coat.md#定义)，$a_b=\gamma_{\epsilon,b}$。此处允许 $2\Delta_b<3$ 的荷，包括单位荷。修正球外的点荷配对保持原式，球内按该页的局部正概率读数。不同半径的选择不改变长波结果。

给任一非零整数 $b$，令 $Q_b(x)=Z_x^b$，第三份取 $Q_b(x)=C_b^\delta(x)$。记
$$
     \Psi_{b,r}(f)=\frac{\sqrt{\sigma r}}{a_b r^3}
                   \sum_x f(x/r)\operatorname{Im}(Q_b(x)\bar U_b),
      \qquad
       J_r(h)=(v(h),j).
$$
XY 中 $\bar U_b=\bar U^b$。令响应乘子为
$$
      \mathscr D_r(h)=
      \begin{cases}
        \exp\{\beta\sum_e(\cos((D\theta)_e+v_e)-\cos((D\theta)_e))\},
                                                           &{\rm XY},\\
        \exp\{-J_r(h)-c\|v\|_2^2/2\},&{\rm GG}.
      \end{cases}
$$
于是 $E\mathscr D_r(h)$ 是实际净流或单位磁通在 $v$ 上的特征函数。含角标号时约定先在角表示中给定读数再乘此权，非线性修正角不在调节 $h$ 时改写。不是给实际净流和角另造一份联合正概率。

## 同一带源公式

任取有限组允许的 $b$ 和实窗 $f_b$，置 $f=\sum_b b f_b$，$G=(-\Delta)^{-1}$。相应三种次序下，
$$
 \boxed{\quad
  \lim E\left[
       \exp\!\left(i\sum_b\Psi_{b,r}(f_b)\right)\mathscr D_r(h)
        \right]
       =\exp\left\{-\frac{\alpha}{2}(f,G f)
                 -i(\nabla G f,h)-\frac12\|P_T h\|_2^2\right\}.
       \quad}                                                      \tag{1}
$$
其中
$$
     \alpha_{\rm XY}=1,\qquad
     \alpha_{N}=c_e^2 w\,\lambda_{\epsilon,t}\ge1,\qquad
     \alpha_{\rm cont}=c_e^2 w_t\,\lambda_t\ge1.
$$
等式对流窗复系数在紧集上一致，允许任意固定阶流源导数及一次额外的角源导数。只有角窗时还可取两次导数。特别，保持单位通量及刚度单位，角源只插一次的**所有**上述联合响应已匹配。两份完整的长波公式等价，当且仅当相应 GG 的 $\alpha=1$。取 $h=0$ 和任一非零单位荷窗即可验证必要性。额外因子
$$
                \exp\{-(\alpha-1)(f,G f)/2\}
$$
恰是一份独立高斯自由场的特征函数。对实际 GG，$\alpha=1$ 还等价于[切面密度的线性预测误差](screen.md#未消去方差)为零。此处并未证明这个数值条件。

## 两个角概率中的计算

设 $P_L=I-P_T$ 为梯度投影，$\gamma$ 为
$$
              \gamma_{\rm XY}=\beta E\cos(D\theta)_e/\rho_\beta,
                   \qquad
              \gamma_{\rm GG}=1/w
$$
连续情形后式用 $w_t$。三份角概率各自的联合极限都是中心高斯，$\Psi_{b,r}\to b\Psi$，且
$$
       E\Psi(f)\Psi(g)=\alpha(f,Gg),\quad
       E\Psi(f)J(h)=(\nabla G f,h),\quad
       E J(h)J(k)=(h,(\gamma I-P_T)k).
                                                                    \tag{2}
$$
在 GG 取[固定层](parallel.md#结论)和[连续后长波](pass.md#结论)的联合律。$\Psi$ 的归一额外乘 $c_e\sqrt w$，边量除以 $\sqrt w$，故得到 (2)。所有联合弱极限都有完整的二阶矩传递。

在 XY 取[有序球面模型的刚度张量 (1)–(3)](../../../ising-to-o-n/work/continuity/stiffness.md#定理)的 $N=2$ 特例，正向为将第一轴转向第二轴，故角流符号与本页一致。横向振幅 $A$ 满足 $\rho_\beta A=m_\beta^2$。给 $R^{-5/2}$ 的横向标号乘 $\sqrt{\rho_\beta}/m_\beta$，给 $R^{-3/2}$ 的实角流除以 $\sqrt{\rho_\beta}$，得到 (2) 及 $\alpha=1$。对其它整数，$\sin(b\theta)$ 在横向反号下为奇，共同旋转导数的均值为 $b a_b$。由[有序非标量的局部读数 (1)](../../../ising-to-o-n/work/continuity/observable.md#定理)，归一后的极限为 $b\Psi$。$a_b>0$ 见[单点投影](../match/ordered.md#分离角角色)。

对 XY 按[角扭转的二次项](../match/ordered.md#真空与角权)有
$$
         \log\mathscr D_r(h)=-J_r(h)-\gamma\|h\|_2^2/2+o_{L^2}(1),
$$
因为 $\beta\sum_e v_e^2\cos(D\theta)_e$ 由遍历性趋于 $\gamma\|h\|_2^2$，余项由 $\|v\|_\infty\|v\|_2^2$ 控制。GG 的二次项已是确定性，同样有此式。两侧 $J_r$ 在固定测试上有共同次高斯界，故对有限组复流源在各紧集上，$\mathscr D_r$ 及每个固定阶流源导数的任意固定次矩有界。角指数模为一，额外一次角导数由二范数上界和这些高阶矩控制。由联合弱收敛、统一可积及全纯收敛，可在 (2) 的联合高斯上计算
$E e^{i\Psi(f)-J(h)-\gamma\|h\|^2/2}$，
得到 (1)。仅取角窗时的二次导数用平方一致可积。若遗漏扭转乘子内的二次接触项，(2) 的 $\gamma I$ 就不会消掉。

特别在 (1) 把 $h$ 换成 $h+\nabla\xi$，右端再乘 $e^{-i(f,\xi)}$。这条 Ward 响应的系数不读 $\alpha$，也不允许用对角窗再缩放来吸收 $\alpha$ 而保持该系数。上述比较只涉及固定有序参数的长波源，未证明任何临界点上的算符等价。
