# 缓变正场下两类磁窗和净流的共同二次压强

**研究推导，待复核。** 三维临界最近邻自由 XY，假设标准柱曲率一致有界。用[刚度长度上的局部压强](breeze.md)去掉[磁流白噪声](haze.md)中的真实横色指数长度条件，同时允许缓变背景及趋于无穷的二次主项。

## 记号和结论

取任意齐次场强 $h>0$，可随尺度改变，$M(h)$ 为齐次第一轴磁化，$\chi(h)=M(h)/h$，$\rho(h)$ 为实际正场刚度。以下记 $\chi=\chi(h)$、$\rho=\rho(h)$。给定 Lipschitz 函数 $0<b_-\le b\le b_+<\infty$。记
$$
          h_x=h\,b(x/L),\qquad m_x=E_{h_\cdot}\cos\theta_x .
$$
$m_x$ 是原非齐次场的实际磁化。固定紧支光滑标量窗 $f,g$ 和实向量窗 $F$，写 $f_x=f(x/L)$，$g_x=g(x/L)$。在原作用中把普通边差改为 $\theta_{x+e_i}-\theta_x-\mathrm i A_i(x)$，另加
$$
      d\sum_x\big[f_x(\cos\theta_x-m_x)+g_x\sin\theta_x\big],
         \qquad A_i(x)= a F_i((x+e_i/2)/L).
$$
$\mathcal Z$ 为新配分除以原配分。每份 $L,h$ 先作自由耗尽。设
$$
          L\rho\to\infty,\qquad a/\rho\to0,\qquad d/h\to0,
                     \qquad a,d\ge0,\quad a+d>0.
$$
令 $S=L^3(a^2\rho+d^2\chi)$，$u(y)=h b(y)$。则
$$
  \boxed{\quad
      \log\mathcal Z
        =\frac{L^3}2\int_{\mathbb R^3}
           \big\{a^2\rho(u)|F|^2+
                    d^2[M'(u) f^2+\chi(u)g^2]\big\}\,dy +o(S).
       \quad}                                                        \tag{1}
$$
这里 $f,g$ 可为固定有限组实窗的复线性组合，误差对系数在任意固定复紧集一致。对 $F$ 只取实系数，除白噪声结论外不主张对它有无零复延拓。分支从 $f=g=0$ 的实净流增压连续选取。允许 $S\to0$、$S$ 有界或 $S\to\infty$。特别对大剂量，整个磁参数族的压强都与实净流偏置在主阶分开。

若改为普通边**实角** $A$，同时 $f,g$ 取实，则 (1) 的首项 $a^2\rho(u)|F|^2$ 换成其相反数。若
$$
             a=(L^3\rho)^{-1/2},\qquad d=(L^3\chi)^{-1/2},
$$
则 (1) 指数化后可取 $F$ 的任意固定复系数紧集，$|F|^2$ 按双线性形式 $F\cdot F$ 延拓。实际强度为 $\rho(u)/\rho,M'(u)/\chi,\chi(u)/\chi$，在取到这三个剖面聚点时给出互相独立的三类白噪声生成函数。仍不要求原格角和整数流已有共同概率实现。

## 不动普通边时的磁压强

用到
$$
          0\le M'(t)\le\chi(t),\qquad
             \rho^3\le C hM(h),\qquad
              \frac{\rho}{h^2\chi}\le C/\rho^2 .                  \tag{2}
$$
第一条见[正场响应](../../../ising-to-o-n/work/lee/response.md)，第二条按[横向位移尾 (5)](../../../ising-to-o-n/work/xy-cft/screen/equation.md#内点与横向尾)及总和 $h^2\sum K_h=h M(h)$ 分档求二阶矩即可，第三条是改写。特别 $L^3 hM(h)\to\infty$。另 $\rho(t),M(t),\chi(t)$ 分别与 $\rho,M,\chi$ 同阶，一致于 $t/h$ 的紧正区间。

先只考虑第一轴强度的平滑变化。对给定的 $h$，设 $v$ 为一份有固定正上下界、Lipschitz 常数有界的剖面，在场 $h v(x/L)$ 下记各点均值为 $m_x^v$。对任一固定有界盒 $B$，
$$
          \sum_{x/L\in B}|m_x^v-M(hv(x/L))|=o(L^3 M(h)) .           \tag{3}
$$
选择 $R$ 使 $R\rho\to\infty$，$R/L\to0$。分成 $R$ 格块，在稍大的同心三倍盒内把场改为该盒的最小值 $t_-$ 或最大值 $t_+$。对下界，外场撤到零，均值低于齐次 $M(t_-)$ 的差在原块求和至多 $C/t_-$。对上界，在盒外再加任意正场，均值超过齐次 $M(t_+)$ 的差在原块求和至多 $C/t_+$。确实，记内、外两组场为 $u,w$，内组在三倍盒中恒为 $t_\pm$，则[横色行和差](../../../ising-to-o-n/work/xy-cft/screen/equation.md#内点与横向尾)有
$$
       t_\pm\sum_{x\in Q}\big[m_x(u+w)-m_x(u)\big]
                  \le T(t_\pm\mathbf1_Q,w)\le C .
$$
末步由一侧分片和柱界，外组可先在有限支撑计算。由 $M(t)/t$ 不增，块内两份齐次值的差至多 $C(R/L)M(h)$。所以上式按格点平均后相对于 $M(h)$ 的误差至多为 $C[R/L+1/(R^3 hM(h))]$，由 (2) 得到 (3)。

令 $p(t)$ 为每点齐次磁增压。在原场上加 $z h(f,g)$，此处 $f,g$ 先取实，$z$ 在固定小复盘内。以 $L^3 hM(h)$ 归一后，对数磁配分比在盘中与
$$
       \frac{1}{h M(h)}\int
          \left[
            p\left(h\sqrt{(b+zf)^2+z^2g^2}\right)-p(h b)
          \right]dy                                                \tag{4}
$$
之差趋于零，包括在较小盘上的全部固定阶导数。这一步未中心化。

先取实 $z$。将磁向量场移角至第一轴，模长 $h v$，角表紧支且振幅有界，邻差 $O(1/L)$。移角的代价由全格补到最大强度 $C h$ 的方差上界控制。具体地，角表记为 $\phi$，用 Ward 及齐次正场可和横色核，
$$
             V_{C h}(\nabla\phi)
        =\frac{(Ch)^2}2
             \sum_{x,y} K_{C h}(x-y)(\phi_x-\phi_y)^2
               \le C' L\rho .
$$
只需对有一端在 $O(L^3)$ 个支撑点中的点对用 Lipschitz 常数及二阶位移矩。由 (2) 这是 $o(L^3 hM(h))$。随后从 $b$ 线性插到 $v$，对磁化积分，用 (3) 得 (4)。Riemann 和误差由 $M(t)\le C M(h)$ 控制。

对复 $z$，左侧用[局部场无零点和有限区域估计](../../../ising-to-o-n/work/continuity/weak-profile.md)。在固定小盘内取模以后，各点实际实向量场的模与 $h b$ 只在支撑上相差 $O(h)$。将所有方向对齐，沿强度插值，用齐次 $M(C h)$ 上盖，给归一化对数的实部统一上界。故原点为零的分支在较小复盘一致有界。右侧的 $p$ 同样可在正半平面解析延拓，其增量除以 $h M(h)$ 在同一小盘一致有界。可先在有限盒用 Lee–Yang 和上面的实部估计，再用实轴极限及正常族传递。于是对实 $z$ 的差收敛给解析收敛。取二阶导数，利用 $p'=M$ 得到 (1) 的两项磁系数。取 $z=d/h$，一次项由实际 $m_x$ 精确消去，三阶以上余项至多 $C L^3 h M(h)(d/h)^3=o(L^3 d^2\chi)$。这一步没有把中心化误差作为可忽略的一阶项。
## 实净流与磁窗同时存在

在磁参数中先取 $f$ 为实、$g=\mathrm i g_0$，$g_0$ 实。令
$$
  H^\pm_x=h_x+d f_x\mp d(g_0)_x,\qquad
  r_x=\sqrt{H_x^+H_x^-},\qquad
  \psi_x=\tfrac12\log(H_x^+/H_x^-) .
$$
两个 $H^\pm$ 均正。磁作用除了中心化常数就是
$(H_x^+e^{\mathrm i\theta_x}+H_x^- e^{-\mathrm i\theta_x})/2$。把角变量换成 $\theta_x-\mathrm i\psi_x$，于是对数配分比精确等于无净流的对数磁配分比加
$$
                             P_r(A-\nabla\psi) .
$$
换元可在整数 Fourier 展开按内部守恒作出。$r_x/h_x=1+O(d/h)$，因此任一固定实倍 $t$ 下，
$$
       P_r(t A)=\tfrac12 L^3 a^2 t^2\int\rho(u)|F|^2
                                      +o(L^3 a^2\rho).             \tag{5}
$$
由增场夹逼可先将 $r$ 换成 $h_x$ 的 $1\pm\delta$ 倍，再用[局部压强](breeze.md#下界的拼接)及刚度比界，最后送 $\delta\downarrow0$。$a=0$ 时整项为零。

对于 $\psi$，每个固定实 $t$ 下，
$$
       P_r(t\nabla\psi)
               \le C_t L\rho(d/h)^2
                =O_t\big((L\rho)^{-2} L^3 d^2\chi\big).            \tag{6}
$$
先补到齐次 $C h$，再用[多端纯虚增压](../../../ising-to-o-n/work/lee/screen.md#任意源的不等式)，有界振幅下 $\cosh(t(\psi_x-\psi_y))-1\le C_t(\psi_x-\psi_y)^2$。按 $\|\nabla\psi\|_\infty\le C d/(hL)$ 和紧支，照 (4) 前后的二阶位移矩求和即得。对固定 $0<\delta<1$，上界用
$$
    P_r(A-\nabla\psi)
        \le (1-\delta)P_r(A/(1-\delta))
                                   +\delta P_r(-\nabla\psi/\delta) .
$$
下界用
$$
    P_r((1-\delta)A)
        \le (1-\delta)P_r(A-\nabla\psi)
                            +\delta P_r((1-\delta)\nabla\psi/\delta) .
$$
先送尺度再令 $\delta\downarrow0$，(5)、(6) 给出主项和 $o(S)$ 余量。这证明 (1) 在所选磁参数实片成立，包括小信号 $S\to0$ 的情形。

## 磁源的复延拓

在普通边取实净流偏移 $A$ 时，磁标签 $H^\pm=h_x+d f_x\pm\mathrm i d g_x$ 可取具有正实部的复数，配分非零。确实[荷变量的 Lee–Yang 多项式](../../../ising-to-o-n/work/lee/phase/angle.md#相对转角的零点)的两方向边算子系数分别多出 $e^{A_e}, e^{-A_e}$，仍均非负，保持同一右半平面稳定性。单点无边时的多项式不改，沿有限截断、有限体积的逼近取 Hurwitz 极限即可。这里分支先在磁参数原点用 $P_{h_\cdot}(A)$ 的实值。固定 $L,h$ 后只动有限个普通边和磁标签，其配分比为原自由态有界局部期望，在参数紧集一致收敛，实参数原点非零。

说明所需正规族估计。取磁参数任意固定复紧集，令
$$
       r_x=\sqrt{|H_x^+ H_x^-|},\qquad
       \psi_x=\tfrac12\log(|H_x^+|/|H_x^-|).
$$
逐项取 Fourier 展开绝对值，在无偏移原模型上得到
$$
   \log|\mathcal Z|
     \le \log E_{h_\cdot}
         \exp\sum_x\big[(r_x-h_x)\cos\theta_x-d\,m_x\Re f_x\big]
                              +P_r(A-\nabla\psi) .
$$
有 $r_x=h_x+d\Re f_x+O(d^2/h)$。第一项上界 $C L^3 d^2\chi$ 来自无偏移磁压强的圆盘二阶估计，线性误差也只有这个量级。该估计只用支撑与振幅，对随 $L$ 变化的有界系数同样成立。末项由 (5)、(6) 至多为 $C S$。因此 $\log\mathcal Z/S$ 在各复紧集实部有固定上界，原点值有界。圆盘实部估计给更小紧集上的模界。在足够大的复多圆盘用 $f$ 实、$g$ 纯虚的唯一性，得到 (1) 一致于磁参数紧集。若 $F$ 随实系数在紧集内变化，可再取系数子列，(5) 中的夹逼及[局部压强](breeze.md)的误差对此一致。

## 普通边实角和白噪声

普通边改为实角，且 $f,g$ 实时，把磁表移成第一轴，强度 $r_x=|(h_x+d f_x,d g_x)|$，角度 $\phi_x$。磁配分比之外，另有 $-D_r(A+\nabla\phi)$。由[平方根比较](polarization.md#平行波与低频)，$D_r(A+\nabla\phi)$ 与 $D_r(A)$ 的平方根差至多为 $\sqrt{V_r(\nabla\phi)/2}$。按 (6) 的同一估计，其平方为 $o(S)$。对 $D_r(A)$ 用两侧齐次倍数及 (1) 中的局部二次主项，即得所述的实角公式。

在白噪声单位下 $S=2$，(2) 保证本页开头的小量条件。若 $F$ 也取复系数，逐项 Fourier 绝对值的普通边部分只把 $A$ 换成 $\Re A$。故 $\mathcal Z$ 本身在任意固定复紧集上一致有界，此处不再取复对数。先在实 $F$ 识别，再用正规族及唯一性即可。三个剖面都能取局部一致收敛子列。刚度与磁化除以场有固定的场比连续控制，$M'(t)/\chi$ 在 $t/h$ 的紧正区间一致等度连续由 (4) 所用齐次圆盘估计再求导即得。
