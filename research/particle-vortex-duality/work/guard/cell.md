# 正场小流速的局部二次压强，允许任意缓变磁剖面

**研究推导，待复核。** 取临界三维 XY，自由耗尽。先陈述一个应用，与[次幂费用](drizzle.md)相同，只假设
$$
                 \mathcal T_s=s^{o(1)},\qquad X_s=s^{p+o(1)}
$$
于所有充分大整数。写 $h=H_s=1/\sqrt{s^3 X_s}$，$\rho(h)$ 为[实际齐次刚度](../../../ising-to-o-n/work/lee/stiffness.md#正场刚度)。固定 $\epsilon>0$，取
$$
                L\ge s^{1+\epsilon},\qquad
                         0<a\le s^{-1-\epsilon}.
$$
第一轴非齐次磁场为 $h_x=h\,b(x/L)$，$0<b_-\le b\le b_+<\infty$，$b$ 固定 Lipschitz。令普通边相位
$$
                     A_i(x)=a F_i((x+e_i/2)/L)
$$
其中 $F$ 为紧支实 Lipschitz 向量窗。用整数 Fourier 流 $I$，记
$$
        P(A)=\log E_{h_\cdot}e^{A\cdot I},\qquad
        D(A)=-\log E_{h_\cdot}e^{\mathrm i A\cdot I},\qquad
        V(A)= E_{h_\cdot}(A\cdot I)^2 .
$$
实角比始终为正，三者均可在有限图定义后送自由耗尽。则
$$
 \boxed{\quad
       P(A),\quad D(A),\quad V(A)/2
             \ =\ \frac{a^2 L^3}{2}
                            \int_{\mathbb R^3}\rho(h b(y))|F(y)|^2dy
                         +o(a^2 L^3\rho(h)) .
       \quad}                                                       \tag{1}
$$
等号对列出的每一个量分别成立。允许 $a^2 L^3\rho(h)$ 趋零、有界或趋无穷。特别当 $a=1/L$ 时，尺度 $L\rho(h)$ 趋无穷，给非梯度和梯度在同一实扭角、实增压下的首项。不要求 $s\rho(h)$ 本身存在非零极限。重点是对齐次正场在一只格盒内的带权横色核控制，特别要处理壁端至内部磁端的混合项。

## 一般充分条件

实际上结论不需要齐次磁单位的下幂次或增长指数。允许任意 $0<h\le1$ 随 $L$ 变化，写
$$
        S_R=1+\sum_{d\le R,\ d\text{ 为二幂}}\mathcal T_d .
$$
只需有中间二幂 $R\to\infty$ 满足
$$
       \boxed{\qquad
        R/L\to0,\quad aR\le C,\quad
           Rm_T(h)\to\infty,\quad \frac{S_R}{R\rho(h)}\to0 .
       \qquad}                                                      \tag{2}
$$
这些条件在 $t\in[b_-h,b_+h]$ 上一致，因刚度随场不减且除以场平方后不增，[横色指数质量](../../../ising-to-o-n/work/large-charge/clock.md)随场不减且除以场后不增。特别有以下三种用法。

* 在开头的次幂条件下，按[三个参数的尺度](drizzle.md#本尺度的三个参数)，$m_T(h),\rho(h)=s^{-1+o(1)}$。取 $R$ 与 $s^{1+\epsilon/2}$ 同阶即够。
* 若有全尺度柱界，$X_{\lfloor\delta s\rfloor}\le(1-\eta)X_s$ 且[线代价](chord.md) $L_s\le C$，则 $h=H_s$ 时有 $\rho(h)\asymp1/s,\ m_T(h)\gtrsim1/(s\log(2+s))$。第一项见[实扭角的上下界](helical.md)。故只要 $L/(s\log(2+s))\to\infty$ 且 $a s\log(2+s)\to0$，就能选到 (2) 中的 $R$。这包括非零全格距磁极限与标准柱界的情形。
* 不对柱曲率作任何先验时，可直接使用 (2) 检验实际场强。固定 $h>0$ 时已有 $S_R=o(R)$，由[零刚度](../../../ising-to-o-n/work/continuity/onset.md)的柱曲率推论或[严格幂次](../../../ising-to-o-n/work/xy-cft/intersect/stiff.md)即得。故在该情形只需 $L\to\infty$ 及 $a\to0$。

## 一只中间尺度的立方体

先取齐次场 $t\in[b_-h,b_+h]$，记 $m=m_T(t)$。
用边长 $R$ 的格点块，最外一层记为壁，去壁后记为 $\Omega$。把壁全部固定到第一轴正方向后，每条内点 $i_b$ 至壁点 $z_b$ 的边产生一个标签 $b$，对应外场强度 $\beta_\chi$。用 $u$ 记这些场的和。由此得到的 $\Omega$ 横向核记为 $K^+$，以零延拓到 $\Omega$ 外。$K_t$ 为全格齐次场下的横向核，$K^{\rm fr}$ 为原来 $R$ 格块、各点均有场 $t$ 时的自由核。

对 $x\in\Omega$，
$$
 \begin{aligned}
    &K^+(x,y)\le K_t(x,y),\qquad K^+(x,y)\le K^{\rm fr}(x,y),\\
    &0\le\sum_y t[K_t(x,y)-K^+(x,y)]\le K^+(x,u).
 \end{aligned}                                                       \tag{3}
$$
首行分别在全格和自由块把壁场升到无穷，横色核不增，硬极限把内部隔开。次行按 Ward，左边为 $M(t)-m^+(x)+K^+(x,u)$，全格加壁钉只升高第一轴磁化，故成立。这个比较只用带壁的同一核，无需带场横色核的普通增边单调性。

## 混合二阶矩

有如下两个相对体积可略的误差，
$$
 \begin{aligned}
  t^2\sum_{x\in\Omega,y\in\mathbb Z^3}
          [K_t(x,y)-K^+(x,y)]|x-y|^2
      &=o(R^3\rho(t)),\\
  t\sum_{x\in\Omega,b}\beta_\chi K^+(x,i_b)|x-z_b|^2
      &=o(R^3\rho(t)).
 \end{aligned}                                                       \tag{4}
$$
先对第二式按 $|x-i_b|_\infty+1$ 分成二进档 $d$。固定 $d$ 时，分成至多 $C(R/d)^2$ 份，每份的壁端都在一座半径 $d/64$ 的盒内。$d$ 大于一绝对常数时，每份的内场标签都在该小盒中心距离 $d/2$ 以外。撤去两组之外的全部标签，使保留的横色核只增。按照[两端接线与六面估计](../../../ising-to-o-n/work/os/vector/twist.md#把三维环带压到一个标准柱体)，这份中 $t\beta_\chi K^+(x,i_b)$ 的和至多 $C\mathcal T_{d/64}$。有界 $d$ 时用局部有界即可。乘回 $O(d^2)$ 再求和，得到第二式左端至多 $C R^2 S_R$。在 $d$ 的最上固定几个档，可以用半径 $R/64$ 的片覆盖；以下同样处理。

在第一式中，令 $d_x$ 为 $x$ 到壁的最大范数距离。先看 $|x-y|_\infty\le d_x$ 的项，用 (3) 次行且 $d_x\le |x-z_b|$，得到第二式的固定倍。其余项舍掉 $K^+$，按 $z=y-x$ 求和。对给定 $z$，满足 $d_x<|z|_\infty$ 的点数至多 $C R^2|z|$，故代价至多
$$
       C R^2 t^2 \sum_z |z|^3 K_t(0,z)
                     \le C' R^2 \rho(t)(1+1/m) .
$$
末步按[整层的双侧几何谱](mist.md#白噪声的系数)逐项计算。由 (2) 得到 (4)。这一步只要求 $Rm\to\infty$。

另由[块壁二阶和 (3)](../../../ising-to-o-n/work/dimer-color/diagram/cube.md#一个分块常数场)的壳求和，撤去内部纵场后，
$$
         \sum_{b,c}\beta_\chi^2 K^+(i_b,i_c)|z_b-z_c|^2
                  \le C R^2 S_R=o(R^3\rho(t)).
                                                                    \tag{5}
$$
这里墙面各处同时钉住，先在每对标签中去掉其余场才作分片。涉及所有不大于 $R$ 的二进尺度，费用按 (2) 可略。

## 从相同的内核给上下界

块中所有普通边取常向量 $v$，$|v|\le C_F a$。这是仿射函数 $\phi(x)=v\cdot x$ 的梯度，块内振幅为 $O(Ra)=O(1)$。考虑两种端角代价。

* 在自由块，梯度移到内场。按[端角弦长下界](../../../ising-to-o-n/work/embedding/phase.md)和 $1-\cos u\ge u^2/2-C|u|^3$，实角代价的下界为
  $$
       (1-o(1))\frac{t^2}4
             \sum_{x,y\in\Omega} K^+(x,y)[v\cdot(x-y)]^2 .
  $$
  此处只留内部端点，用 (3) 将 $K^{\rm fr}$ 换成较小的 $K^+$ 后才展开余弦。三次误差由 (3) 首行和上节的三阶位移矩至多为 $C|v|^3 R^3\rho(t)(1+1/m)=o(|v|^2 R^3\rho(t))$。本处及下项的相对误差记法均使用 (4) 给出的二次主项。
* 在钉壁块，梯度同时移到内场和各壁标签，势分别取 $\phi(x)$ 与 $\phi(z_b)$。按[多标签纯虚增压](../../../ising-to-o-n/work/lee/screen.md#任意源的不等式)和有界振幅下 $\cosh u-1\le u^2/2+C|u|^3$，内部两端按同一公式给出上界，前因子改为 $1+o(1)$。混合项与两壁项分别由 (4)、(5) 至多为 $o(R^3\rho(t))|v|^2$。两端均在壁上的普通边另按 $\beta_\chi(\cosh v_i-1)$ 逐条付，总计 $O(R^2 |v|^2)$。

由 (4) 首式，内部共同主项在误差 $o(R^3\rho(t))|v|^2$ 内等于
$$
       \frac{t^2}4\sum_{x\in\Omega,z\in\mathbb Z^3}
                            K_t(0,z)(v\cdot z)^2
                =\frac{|\Omega|}2\rho(t)|v|^2 .
$$
误差一致于常向量的方向。这给出同一个实际刚度，且两个比较图都是自由体积内的合法删边、增场操作。

## 缓变的普通边与磁场

将格点分成边长 $R$ 的不交半开块 $Q$，中心为 $x_Q$。令 $A^0$ 在始点属于 $Q$ 的普通边上等于相应常向量 $v_Q=a F(x_Q/L)$。先对这份表求和。实角代价下界用[实角增边性](../../../ising-to-o-n/work/lee/phase/rayleigh.md#任意偏移的比较)删去跨块普通边，在各块上把场降到块内最小值 $t_Q^-$。纯虚增压上界用[纯虚增边性](../../../ising-to-o-n/work/lee/potential.md#纯虚偏移的单调性)，将场升至块内最大值 $t_Q^+$，再把全部块壁钉正。跨块边两端都是壁点，每非零块至多追加 $O(R^2|v_Q|^2)$。这些操作可在足够大的整块自由盒中做，固定 $h,L$ 后取体积极限。

刚度随场不减且 $\rho(t)/t^2$ 随场不增，故 $\rho(t_Q^+),\rho(t_Q^-)$ 分别与 $\rho(h b(x_Q/L))$ 的比为 $1+O(R/L)$。这也说明 $\rho(h b(y))/\rho(h)$ 一致有界且一致 Lipschitz。按 $R/L\to0$ 的 Riemann 和及
$D\le V/2\le P$，得到 (1) 对 $A^0$ 成立，允许将其整体乘有界实倍数。

记误差 $U=A-A^0$。$U$ 在各块中振幅至多 $C_F aR/L$，内部一阶差分至多 $C_F a/L$。取 $\lambda=\sqrt{R/L}$。有
$$
        P(U/\lambda)\le C L^3 a^2
             \left(\frac{R}{\lambda L}\right)^2
                       \big[\rho(h)+S_R/R\big]
                    =o(\rho(h)L^3 a^2).
$$
具体地，对每个二幂 $l\le R$，在与大块嵌套的 $l$ 块上作始点常数近似，首项为 $R$ 块平均，后面取相邻两级之差，总和为 $U/\lambda$。每份系数至多 $v_l=C_F a l/(\lambda L)$，无需估跨大块的差分。按[逐级 Hölder](../../../ising-to-o-n/work/dimer-color/diagram/cube.md#逐级常数近似)取与 $\sqrt{l/R}$ 成比例的权 $\omega_l$，则 $l v_l/\omega_l\le C$。在 $l$ 块中应用上一节的钉壁上界，只需用 $K^+\le K_{b_+h}$ 控制内部标签，用 $Cl^2 S_l$ 控制两壁及混合项，无需 $lm$ 很大。各级代价之和至多
$$
       C\sum_l (L/l)^3(v_l^2/\omega_l)
                                    [l^3\rho(h)+l^2 S_l],
$$
这就给出所需上界。因此在
$$
          P(A)\le (1-\lambda)P(A^0/(1-\lambda))
                                      +\lambda P(U/\lambda)
$$
中可去掉误差。由[平方根稳定性 (4)](polarization.md#平行波与低频)，$|\sqrt{D(A)}-\sqrt{D(A^0)}|\le\sqrt{V(U)/2}$，也可忽略。再用三者的夹逼，证得 (1)。

例如取 $a=(\rho(h)L^3)^{-1/2}$ 时，(2) 中的其余条件自动给 $aR\to0$。于是沿 $\rho(h b(\cdot))/\rho(h)\to v$ 的子列，净流按全部有限维矩趋于三分量、强度为 $v(y)$ 的白噪声。这样的子列在局部一致拓扑总可选取。复参数收敛可先用 (1) 于实参数，再由取模与正规族得到。若 $a^2 L^3\rho(h)\to\infty$，(1) 本身只给两根坐标轴上的主项，不作复对数无零延拓。
