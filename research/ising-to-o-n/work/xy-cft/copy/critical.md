# 一条磁热轨道在临界权下允许幂次增长

**条件定理，研究推导待复核。** 三维零场自由 XY 于 $\beta_\chi$，只取[全格距非零磁极限 W](../normalization.md)及下述一枚热腿的标量条件。沿用[正向热终点](../weakform/outward.md)、[一条磁轨道](../modulus/one.md)的记号，
$$
    H=\mathsf M^2/4,\qquad Q=\widehat R^2,\qquad g_t=e^{-tH}\gamma,
       \quad g=g_1,\qquad d=\Delta-1/2\in(0,1/4).
$$
无须给出角向算子域、压强或任何瞬时曲率界。

## 标量判据

令
$$
 \begin{gathered}
    F_{ix}(s)=e^{-ie^{-s}Q/x}e^{-ix(e^s-1)H}e^{iQ/x},\\
    D_s[g]=\frac1{4\pi}\int_{\mathbb R}
              \frac{\|(F_{ix}(s)-F_{-ix}(s))g\|^2}{x^2}\,dx,
      \qquad p_*=\frac{1-d}{2d}>\frac32 .
 \end{gathered}
$$
若
$$
 \boxed{\qquad
        \liminf_{\eta\downarrow0}
             \eta^{p_*}\int_0^\infty e^{-(1-2d+\eta)s}D_s[g]\,ds=0 ,
         \qquad}                                                     \tag{1}
$$
则全阶磁共形。特别，
$$
          \int_0^T e^{-(1-2d)s}D_s[g]\,ds=o(T^{p_*})
$$
足够，包括至多线性的增长。这个推论只需用非负积分换序，再将时间乘 $\eta$ 作变元。若不共形，(1) 左侧严格正，允许为无穷。本页没有证明实际 XY 的标量界。

下文也可直接从[弱导数轨道](../modulus/one.md#三个可以单独使用的输入) $z$ 出发，要求 $z(0)=g$，以及
$$
          \liminf_{\eta\downarrow0}\eta^{p_*}
             \int_0^\infty e^{(2d-\eta)s}H[z(s)]\,ds=0 .
$$
两种输入之间，由[热终点到轨道](../modulus/one.md#从热终点取出一条轨道)可知 (1) 给每个有限时刻的 $D_s[g]<\infty$ 及唯一的 $z$，且 $D_s[g]=\int_0^s e^r H[z(r)]\,dr$。换序只差因子 $1/(1-2d+\eta)$。

## 选参照能量及平均磁点

沿 (1) 的一列 $\eta\downarrow0$ 取[略低门槛的参照质量](near.md)，其能量记为 $A$，其中 $h=d-\eta/2,\ \lambda_\eta=2(1-h)$。由 (1) 有
$$
        B_\eta=1+A[g]=o(\eta^{-p_*}) .
                                                                    \tag{2}
$$
在相应闭子空间中有等距半群 $U_s$，令 $Z_s=S_{-s}U_s$。不同 $\eta$ 下 $Z_s g$ 是同一条轨道，因为它们都来自 $z$。取非负 $f\in C_c^\infty(0,\infty)$，$\int f=1$，令
$$
       Z_f=\int f(s)Z_s\,ds,\quad
       \langle\gamma_f,v\rangle=\langle\gamma,Z_f v\rangle,\quad
       c=\|e^{-A}\gamma_f\|,\quad w_t=c^{-1}e^{-tA}\gamma_f .
$$
$f$ 在本列上固定，末尾才使支撑缩向零。在此只需 $\langle\gamma_f,g\rangle\ne0$，其值与 $\eta$ 无关。由[参照轨道 (2)–(5)](near.md#不用能量图域条件的参照空间)，有 $0<c\le C_f$，以及
$$
 \begin{aligned}
     W_t&=Z_f w_t,\qquad J_t=Z_{f'}w_t,\qquad T_t=(t^2\partial_t+dt-Q)w_t,
           \qquad Y_t=Z_f T_t,\\
     \|W_t-w_t\|+\|J_t\|
                           &\le C_f\eta^{1/4}t^{-d/2},\\
     \sqrt{H[W_t]}+\|W'_t\|\,\sqrt t
                           &\le C_f t^{-(1+d)/2},\\
     \sqrt{H[Y_t]}&\le C_f\sqrt\eta\,t^{(1-d)/2},
               \qquad \|Y'_t\|\le C_f\sqrt\eta\,t^{-d/2}.
 \end{aligned}                                                       \tag{3}
$$
第二行对 $J_t$ 使用 $\int f'=0$。$W_t$ 在真实能量图中对 $t>0$ 可微，因为 $Z_f:E_A\to E$ 有界，参照热群在 $E_A$ 中可微。$Z_f$ 与半径乘子交换。

## 真实热方程的误差

记 $L=i[Q,H]$，$iL$ 为[相位一次项](near.md)所对应的弱导数。由[实际空间的弱导数 (1)](near.md#不用能量图域条件的参照空间)，对 $v\in V=E\cap\operatorname{Dom}\sqrt Q$ 有
$$
 \begin{aligned}
          iL(v,W_t)&=\langle v,dW_t+2t W'_t-J_t\rangle,\\
          QW_t&=t^2 W'_t+dt W_t-Y_t.
 \end{aligned}                                                       \tag{4}
$$
为核对第一式，$Z_s w_t=U_s S_{-s} w_t$，且
$S_{-s}w_t=e^{-ds}w_{e^{-2s}t}$。
按 $s$ 作弱微分，得
$$
     \partial_s\langle v,Z_s w_t\rangle
        =iL(v,Z_s w_t)-\langle v,Z_s(d w_t+2t w'_t)\rangle .
$$
允许输入随 $s$ 变化，因为 $S_{-s}w_t$ 在 $V_A$ 中光滑，半径矩由一次谱序对热腿和各温度导数控制。具体可按 $C^1$ 以有限向量值函数逼近；$U_s$ 从 $V_A$ 到实际 $L^2_{\rm loc}(V)$ 的有界性对固定输入成立，变化输入则先写为首值加一阶导数的积分，用 Minkowski 不等式得到同一控制。乘 $f$ 分部积分即得 (4)。

对 $v\in E$ 定义
$$
               \mathcal B_t(v)=H(v,W_t)+\langle v,W'_t\rangle .
$$
有估计
$$
 \boxed{\quad
     |\mathcal B_s(v)|\le C_f\left(
        \sqrt\eta\,s^{-(1+d)/2}\sqrt{H[v]}
                    +\eta^{1/4}s^{-1-d/2}\|v\|\right).
            \quad}                                                 \tag{5}
$$
先用支在有界半径的 $v$。由 (4) 第二式，$QW_t$ 在 $E$ 中。将
$iL(v,W_t)=H(v,QW_t)-H(Qv,W_t)$
与 (4) 第一式比较，再用第二式对 $t$ 的导数，整理得
$$
      t^2\partial_t\mathcal B_t(v)+dt\,\mathcal B_t(v)
                -\mathcal B_t(Qv)=H(v,Y_t)+\langle v,Y'_t-J_t\rangle .
                                                                    \tag{6}
$$
涉及 $Qv$ 的乘子在当前有界半径外可光滑截断。该恒等式只使用实际的 $H$，没有将 $A-H$ 当作有界于同一图域的形式。

固定 $s>0$，令 $v_t=e^{-(1/s-1/t)Q}v,\ t\ge s$，则 $v'_t=-t^{-2}Qv_t$。所以
$$
       \partial_t\big(t^d\mathcal B_t(v_t)\big)
            =t^{d-2}\big(H(v_t,Y_t)+\langle v_t,Y'_t-J_t\rangle\big).
$$
有 $\sqrt{H[v_t]}\le C(\sqrt{H[v]}+s^{-1/2}\|v\|)$，由[径向乘子](../action/radial.md#乘以径向相位)用高斯的 Fourier 积分得到。用 (3) 及 $d<1$ 得 $t^d\mathcal B_t(v_t)\to0$。从 $s$ 积至无穷，应用 (3)，除 $s^d$，得到 (5)，其中两项分别用 $\int_s^\infty t^{(d-3)/2}dt$ 与 $\int_s^\infty t^{d/2-2}dt$。再按半径截断图逼近放开 $v$。

## 混合内积的两个端点

取 $0<s<1$，
$$
             B(s)=c\langle g_{1-s},W_s\rangle,\qquad
             B'(s)=c\,\mathcal B_s(g_{1-s}).
$$
由 (5) 及真实磁腿的齐性，对 $0<\tau<1/2$，
$$
            \int_\tau^1|B'(s)|ds
                  \le C_f\big(\sqrt\eta+\eta^{1/4}\tau^{-d/2}\big).
                                                                    \tag{7}
$$
这里 $s=1$ 处用 $(1-s)^{-(1+d)/2}$ 可积。且 $B(1-)=c\langle\gamma,W_1\rangle=2^{-d}c^2$。因 $g_r\to\gamma$ 在 $E^*$ 中，$W_s\to W_1$ 在 $E$ 中，而 $\langle\gamma,W_1\rangle=\langle\gamma_f,w_1\rangle$。

在 $s=\tau$，以 $w_\tau$ 替代 $W_\tau$，只付 $C_f\eta^{1/4}\tau^{-d/2}$。随后由参照热谱，
$$
 \big|\langle g_{1-\tau},(1-e^{-\tau A})\gamma_f\rangle\big|
                \le C_f \sqrt{B_\eta}\,\tau^{(1-d)/2}.              \tag{8}
$$
事实上 $A[g_{1-\tau}]=(1-\tau)^{-1-d}A[g]$，而
$\|A^{-1/2}(1-e^{-\tau A})\gamma_f\|^2=C_d c^2\tau^{1-d}$
由热迹 $\langle\gamma_f,e^{-tA}\gamma_f\rangle=c^2(2/t)^d$ 得到。又
$\langle g_{1-\tau},\gamma_f\rangle=(1-\tau)^{-d}\langle g,\gamma_f\rangle$
由齐性即得。由 (2) 可取 $\tau\downarrow0$ 满足
$$
           \eta^{1/(2d)}=o(\tau),\qquad
                      B_\eta\tau^{1-d}=o(1).
$$
例如在 $\eta^{1/(2d)}$ 和 $B_\eta^{-1/(1-d)}$ 之间取几何平均。故两端误差都消失，由中点 $s=1/2$ 得
$$
    \lim_{\eta\downarrow0} 2^{-d}c^2
       =\lim_{\eta\downarrow0} c\langle g_{1/2},w_{1/2}\rangle
       =\langle g,\gamma_f\rangle                                  \tag{9}
$$
沿所取列成立。这里 $\|c w_{1/2}\|^2=2^{-d}c^2$，由 (9) 也得该右端实且非负。

## 让时间平均回到磁点

取 $f=f_\epsilon$ 非负、积分一、支在 $[\epsilon,2\epsilon]$、上界 $C/\epsilon$。由[轨道的起点比较](../modulus/one.md#精确高斯在两种伸缩中相同)的最后估计，
$$
         \langle g,\gamma_{f_\epsilon}\rangle
                     \longrightarrow \langle g,\gamma\rangle
                                  =\|g_{1/2}\|^2>0 .
$$
具体地用 $Z_s g=S_{-s}U_sg$，$\langle\gamma,Z_sg\rangle=e^{ds}\langle\gamma,U_s g\rangle$。所选的 $g$ 有局部 $L^2(V)$ 轨道，故该文的起点误差为 $O_g(\epsilon^{(1-3d)/4})$。于是每个充分小的固定 $\epsilon$ 都允许前面的非零平均标签。先对这样的 $f$ 用 (9)，再取一条对角列，得到 $c w_{1/2}\to g_{1/2}$ 按原空间范数，加上 $\delta\to0$。此处 $w,c$ 都随 $f,\eta$ 变。

最后 $\|Q w_{1/2}\|$ 有只依赖 $d$ 的上界，由[同阈值谱序的四次矩](oscillator.md#高斯向量和半径误差)得到。因此上面的收敛同时在 $R$ 图中成立，因 $g_{1/2}$ 也有有限 $Q$ 范数。$Q[w_{1/2}]=2^{d-1}(d/2-\delta)$，从而真实磁高斯取满一次半径二次矩。[半径零误差的推论](oscillator.md#高斯向量和半径误差)给全阶磁共形。本页所用的是一份磁测试的增长条件，仍未无条件取得 (1)。
