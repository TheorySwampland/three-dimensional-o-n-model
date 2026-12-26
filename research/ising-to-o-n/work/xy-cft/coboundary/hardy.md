# 一个固定图参数上的截锥谱序

**研究推导，待复核。** 用[截锥的共同谱坐标](order.md)和[两图正差](../equality/mean.md#两层正差)。只在 $F=F_{d=1}$ 上取图预解式参数 $s=1$。记
$$
    R_F=(1+\delta_F)^{-1},\qquad
    R_F^1=(1+\delta_F^1)^{-1},\qquad
    D(r)=M([0,r])-M_1([0,r]),\qquad r\ge0 .
$$
$D$ 在负半轴延零。对任意一次复向量 $\xi$，取部分 Fourier 变换
$$
      \widetilde\xi(s,y,m)=
          \frac1{2\pi}\int_{p>0}p^{-1/2}e^{isp-iky}\xi(p,k,m)\,dp\,dk .
$$
下文 $s$ 只作 Fourier 坐标。则
$$
 \boxed{\quad
   \langle\xi,(\iota^*R_F\iota-R_F^1)\xi\rangle
     =\int_{\mathbb R}dy\int_0^\infty dr\
         \langle\widetilde\xi(r+y^2,y,\cdot),
                       D(r)\widetilde\xi(r+y^2,y,\cdot)\rangle_{\mathcal K},
          \qquad D(r)\ge0 .
  \quad}                                                              \tag{1}
$$
特别地，$M_1$ 是投影值，故
$$
       \mathbf1_{[0,r]}(Z)\ \iota\ \mathbf1_{[0,r]}(Z_1)
                        =\iota\ \mathbf1_{[0,r]}(Z_1).                 \tag{2}
$$
这是每个谱区间的包含，强于[质量导数的形式上界](parabola.md#全词差的协变性)。

## 楔形的半轴 Fourier 变换

在一次空间中，楔形推进 $V_t=e^{itK}$ 代入 $e^{-t}p$。对 $h\in L^2(dp/p)$，有
$$
 \left\langle h,\frac1{1+e^{-2\pi K}}h\right\rangle
     =\int_0^\infty\left|\frac1{\sqrt{2\pi}}
                \int_0^\infty e^{isp}p^{-1/2} h(p)\,dp\right|^2 ds .   \tag{3}
$$
以 $w=\log p$ 作 Fourier 变换，核为 $e^{-i\tau w}$。左边乘子为 $(1+e^{2\pi\tau})^{-1}$。右边可在 $s$ 上用对数坐标及权 $s^{1/2}$ 作同一变换；作用在幂 $p^{i\tau}$ 上，积分中的系数为
$$
      (2\pi)^{-1/2}\Gamma(1/2+i\tau)e^{i\pi/4-\pi\tau/2}
$$
乘 $s^{-1/2-i\tau}$。系数模平方正是左边的乘子。严格地，将 $e^{isp}$ 先改为 $e^{(i-\epsilon)sp}$，系数变为 $(2\pi)^{-1/2}\Gamma(1/2+i\tau)(\epsilon-i)^{-1/2-i\tau}$。在对数坐标为可积核的卷积再作反射，且该系数一致有界。取 $\epsilon\downarrow0$ 用 Plancherel 和紧支测试逐点极限，再由稠密性得到 (3)。

## 将两个阈值相减

用 $R_W=(1+\delta_W)^{-1}$。由[半侧模平移 (1)](order.md#半侧模平移)，
$$
             R_F=e^{-iQ}R_W e^{iQ}.
$$
$Z$ 与 $R_W$、$P_v$、$Y$ 均强对易。将 $Z$ 作有限谱分割，以非负阶梯函数 $Z_n$ 逼近，$Q$ 相应替换为 $P_v(Y^2+Z_n)$，酉指数强收敛。若 $I_j$ 上的阶梯值为 $z_j$，则在 $\mathbf1_{I_j}(Z)$ 的像内只须作相位 $e^{ip(y^2+z_j)}$，这里 $y$ 是 $Y=-i\partial_k$ 的 Fourier 坐标。压缩回一次空间后，该片的权正是 $M(I_j)$。确实，先把谱投影移到一端，余下诸算子全都约化一次空间，由[式 (5)](order.md#只留下质量方向的压缩测度)即可。

因此由 (3) 对应的平方范数，压缩读数为下式的极限
$$
     \sum_j\int_{\mathbb R}dy\int_{s>y^2+z_j}
         \langle\widetilde\xi(s,y,\cdot),
                M(I_j)\widetilde\xi(s,y,\cdot)\rangle_{\mathcal K}\,ds .
$$
从下方取二进阶梯逼近并截顶，逐点经阈值的等号例外只涉及测度的原子；由 $\mathcal K$ 可分，它们包含在一个可数集中。故支配收敛给带 $M([0,s-y^2])$ 的积分。一次空间将 $M$ 换作 $M_1$，相减并换元即得 (1) 的恒等式。

## 正性逐谱点成立

左边非负来自嵌套实图。对每个 $g\in\mathcal K$，取 $\xi$ 的部分 Fourier 变换形如 $h(s)\psi(y)g(m)$。$\psi$ 可任取，$h$ 是正半轴函数的 Fourier 变换。对任意中心 $s_0$，这类 $|h|^2$ 可逼近该中心的点质量，具体地在 $p$ 上取
$$
                 n^{-1/2}e^{-is_0p}\chi(p/n)
$$
作变换，$\chi$ 为正半轴上光滑紧支的单位向量。另令 $|\psi|^2$ 集中到 $y=0$。故 $\langle g,D(r)g\rangle$ 在连续点非负，由累积分布的右连续性得到每个 $r\ge0$ 上非负。代入 $M_1([0,r])$ 的像上单位向量，$M([0,r])$ 的期望必须等于一。用 (5) 及全空间的正交投影即得 (2)。
