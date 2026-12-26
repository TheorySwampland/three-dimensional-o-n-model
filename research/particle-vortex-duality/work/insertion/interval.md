# 反射小端与长度阶尾部的前因子

**研究推导，待复核。** 取[稳定 Higgs 真空的复源结论](corridor.md)或[同一参数的点荷概率](moment-shift.md)。$X_L=J(F(\cdot/L))$，$F$ 为实光滑紧支非梯度测试，固定 $e>0$，先取连续极限。记
$$
        Q=\chi\int|\operatorname{curl}F|^2>0,\qquad
        p=F(0)\cdot P_q,\qquad
        K_L(z)=\log E_q e^{zX_L}.
$$
无荷取 $p=0$。$s_*>0$ 表相应复矩形的实半宽，允许按 $F$ 归一再换回。

## 结论

对每个 $0<t<s_*$，$x=tQ$，
$$
 \boxed{\quad
   \Pr_q(X_L\ge xL)
      \sim \frac{\exp[-Lx^2/(2Q)-tp]}{t\sqrt{2\pi Q L}} .
 \quad}                                                           \tag{1}
$$
严格大于给同一渐近。可在紧的上端以下取 $t=t_L>0$，只须 $t_L\sqrt L\to\infty$。取负测试得另一侧。固定 $t$ 时，对任意有界区间 $I$，
$$
   \sqrt{2\pi Q L}\ e^{Lx^2/(2Q)+tp}\Pr_q(X_L-xL\in I)
                         \longrightarrow\int_I e^{-ty}\,dy .
                                                                    \tag{2}
$$
$|t|<s_*$ 均可，包括 $t=0$。不需要先假定真面读数已有光滑密度。

## 任意固定频段

对每个 $U<\infty$ 可取 $c_{F,U}>0$，使对所有充分大的 $L$，
$$
             0<\phi(u F_L)\le e^{-c_{F,U} L u^2}
                    \qquad (|u|\le U),                           \tag{3}
$$
$\phi$ 为**无荷真空**特征函数。此处 $U$ 可在复矩形虚半宽之外。下面用一次反射把所给频率范围压回小幅度粗面区。

选坐标 $i$ 使某一 $\partial_i F_j-\partial_j F_i$ 非零。沿 $x_i$ 从正无穷积分，令
$$
      a=\sup\{x_i:\exists j,\ \partial_i F_j-\partial_j F_i\ne0\},
        \qquad
      G=F-d\left(\int_{+\infty}^{x_i} F_i(x_\perp,v)\,dv\right)
                      \qquad(x_i>a-1).
$$
势可向小 $x_i$ 截断为紧支，原测试读数不变。所述区域内 $G_i=0$，其它分量沿此轴的导数即原来的旋度条目，故 $x_i\ge a$ 时 $G=0$。取 $r<a$ 充分靠近 $a$，在 $x_i\ge r$ 有 $U\|G\|_\infty<b\ell/(2d)$，$b$ 为[末层界](gas.md#结论)的常数，此处 $d$ 作分母时指末层间距。记 $G_+$ 为该半空间限制，$R_*$ 为镜面 $x_i=r$ 的普通极向量反射。令 $H=G_++R_*G_+$，则 $H$ 为紧支 Lipschitz 测试，分片光滑，旋度不为零。轴向量流加复共轭使**相位**测试按普通极向量反射。因此在缩放后镜面，用反射 Cauchy 并把另一半特征函数按模一估计，得
$$
                    \phi(u F_L)^2\le \phi(u H_L).
$$
分割面的读数可由严格半空间 $L^2$ 近似，镜面本身无需共同边变量。

对 $H_L$ 取[末层连续阶梯帐篷](corridor.md#平移所有粗格原点) $Y_L=\mathcal B_0 H_L$。有
$$
                \|P_T(Y_L-H_L)\|_2=O_H(1).
$$
确实远离镜面的 $O(d)$ 邻域用原一阶法向原函数消去，余项为 $O_H(L^{-1/2})$ 的二阶范数。把原函数在该邻域截成零，额外项至多 $O_H(L^{-1})$ 乘一份厚度固定、面积 $O_H(L^2)$ 的指示，邻域内原始插值误差本身也满足此界。故由 (3) 对应的[平方根 Lipschitz 界](corridor.md#虚源的凸函数)，把 $\sqrt{-\log\phi(uY_L)}$ 换成 $\sqrt{-\log\phi(uH_L)}$ 至多差 $O_H(|u|)$。

$H$ 在 $H^1$ 内，由正谱和支配收敛，
$\operatorname{Var}J(H_L)/L\to\chi\int|\operatorname{curl}H|^2>0$，$Y_L$ 同样。对后者用[末层多项式](gas.md#结论)的纯虚四次版，误差为 $O_{H,U}(u^4/L)$，因变化量为 $O_H(|u|/L)$。故
$\sqrt{-\log\phi(uY_L)}\ge c_H |u|\sqrt L$，足以给 (3)。这里只声称有限频段，未从此式推出全频 Fourier 可积。

## 局部中心极限

用 $e^{tX_L-K_L(t)}$ 倾斜，记概率为 $\nu_{L,t}$，$Y=X_L-xL$。由[Gram 不等式 (2)](../current/gram.md#同一正型的三个读法)，
$$
        |E_{\nu_{L,t}} e^{iuY}|\le\phi(uF_L).
$$
而在 $u=v/\sqrt L$，复源展开给极限 $e^{-Qv^2/2}$，对 $t$ 在允许实区的紧子集内一致。于是对 Fourier 变换光滑紧支的 Schwartz 函数 $f$，
$$
         \sqrt{2\pi Q L}\ E_{\nu_{L,t}} f(Y)\to\int f .
                                                                    \tag{4}
$$
只需 Fourier 反演，用 (3) 在相应固定频段支配。还可把 $Y$ 换成 $c_LY$，在左端再乘 $c_L$，其中 $0<c_L\le C_0$ 且 $c_L\sqrt L\to\infty$。换元 $u=v/(c_L\sqrt L)$ 即得。

为去掉测试限制，取一枚这类非负函数在 $[-1,1]$ 上至少为一，例如一枚原点非零的实函数先扩张再平方。由反演绝对界，(4) 的归一化测度在任一单位区间的质量一致有界，因平移只附模一因子。光滑紧支函数在 Schwartz 拓扑中可由截频逼近，故 (4) 给局部弱收敛至 Lebesgue 测度。区间端点无质量。还可对 $e^{-y}\mathbf1_{y\ge0}$ 用单位区间界去尾。取 $c_L=t_L$ 即得
$$
         E_{\nu_{L,t}} e^{-tY}\mathbf1_{\{Y\ge0\}}
                       \sim 1/(t\sqrt{2\pi Q L}).
$$
换回原律并用 $K_L(t)-t xL=-Lx^2/(2Q)-tp+O(1/L)$，得 (1)，取固定区间得 (2)。

## 可截频测试的第一项误差

若 $f$ 如 (4)，令
$$
   B(t)=t\sum_{ij}\partial_j F_i(0)(D_q)_{ij}
         -\tfrac12t^2\chi_2\int|\nabla\operatorname{curl} F|^2
         +\tfrac1{24}t^4 a_4\int|\operatorname{curl} F|^4 .
$$
则
$$
 \sqrt{2\pi Q L}\ e^{Lx^2/(2Q)+tp}
     E_q\!\left[e^{t(X_L-xL)} f(X_L-xL)\right]
     =\int f(y)\left[1+\frac{B(t)-(y+p)^2/(2Q)}L\right]dy
          +o(L^{-1}).
$$
在 (4) 的反演中，$|v|>(\log L)^2$ 部分按 (3) 已为任意次幂小量。余段的倾斜特征函数为
$e^{-Qv^2/2-ip v/\sqrt L}(1+O_F(|v|L^{-3/2}))$，这由 (2) 对应的[复源展开及其导数](moment-shift.md#结论)得到。先对主高斯反演，再展开移位密度，归一化因子由 $K_L(t)$ 的同一展开给出。此阶误差只对所述测试证明，未直接传给区间指示。
