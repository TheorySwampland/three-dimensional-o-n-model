# 低谱门槛略低于磁维数的热轨道

**研究推导，待复核。** 本页接[一枚磁轨道的参照质量](../modulus/one.md)，仍写 $d=\Delta-1/2\in(0,1/4)$。令 $0<\eta<d$，记
$$
             h=d-\eta/2,\qquad \lambda_\eta=2(1-h).
$$
将该页的输入轨道条件换成
$$
       \int_0^\infty e^{2h s} H[z(s)]\,ds<\infty,\qquad
              z(0)=g=e^{-H}\gamma,\qquad H=\mathsf M^2/4 .
$$
对 $V=\operatorname{Dom}\sqrt H\cap\operatorname{Dom}R$ 仍要求局部 $L^2(V)$、原空间连续及弱导数 $\partial_s z=iL z$，$L=i[Q,H]$ 用形式，$Q=R^2$。只改参照积分的增长率，实际磁迹的维数始终为 $d$。

## 不用能量图域条件的参照空间

取[一条磁轨道的闭包](../modulus/one.md#允许初值只在一个子空间内) $\mathcal K_\eta$ 和其等距半群 $U_s$。由该处的两槽配对，给定的初值在不同 $\eta$ 下得到的轨道相同。以 $S_s$ 表物理伸缩。置
$$
  A[v]=\lambda_\eta\int_0^\infty e^{2hs} H[U_s v]\,ds,\qquad
           Z_s=S_{-s}U_s\quad(s\ge0) .
$$
$A$ 取[文中 (3) 的形式闭包](../modulus/one.md#在此子空间上闭合能量)，$E_A=\operatorname{Dom}\sqrt A,\ V_A=E_A\cap\operatorname{Dom}R$。该页 (3) 至 (7) 的论证只用积分权中的 $h<1$，故保留半径传播、相位二次式及
$$
 \begin{gathered}
    A[U_s v]\le e^{-2hs} A[v],\qquad
    A[S_s v]=e^{-2s}A[v],\\
     \partial_s\langle u,U_sv\rangle=iL_A(u,U_s v)
                \qquad (u,v\in V_A),\\
     \partial_s\langle u,U_sv\rangle=iL(u,U_s v)
                \qquad (u\in V,\ v\in V_A)
 \end{gathered}                                                     \tag{1}
$$
后一个弱导数只在分布中，$L_A=i[Q,A]$。$Z_s$ 与 $S_r$、$R$ 交换。由[参照一次项的比较](../modulus/one.md#参照能量的一次项)，$\Im L_A(Av,v)\ge h A[v]$ 在所需支撑的 $\operatorname{Dom}A^2$ 上成立。这里并不假设 $Z_s$ 在整个磁空间已存在。

固定一个实 $f\in C_c^\infty(0,\infty)$，令
$$
      Z_f v=\int_0^\infty f(s)Z_s v\,ds,\qquad
      \langle\gamma_f,v\rangle=\langle\gamma,Z_f v\rangle
                                           \qquad(v\in E_A).
$$
由于 $A[v]=\lambda_\eta\int e^{-\lambda_\eta s}H[Z_s v]ds$，有
$$
             \sqrt{H[Z_f v]}\le C_f\sqrt{A[v]},
            \qquad \|Z_f v\|\le\|f\|_1\|v\| ,                       \tag{2}
$$
常数对 $\eta<d$ 一致。取图域中的积分即可，或利用闭性。故 $\gamma_f$ 与[时间平均磁点](../modulus/one.md#磁点沿时间平均)的 $f(s)e^{ds}$ 对应。它按 $S_t$ 有权 $d$，只支在 $R=0$，且
$$
              |\langle\gamma_f,v\rangle|
                          \le C_f\|v\|^{1-d} A[v]^{d/2}.
                                                                    \tag{3}
$$
以下取 $\gamma_f\ne0$。写
$$
         c=\|e^{-A}\gamma_f\|,\qquad
         w_t=c^{-1}e^{-tA}\gamma_f .
$$
$c\le C_f$ 由 (3) 得到，不要求一致正下界。

## 半径亏损的线性界

由[参照质量的一次嵌入](../modulus/rebuild.md#同一枚标签的质量谱)，$w_t$ 是一次高斯的等距像，$\|w_t\|=t^{-d/2}$，并有同阈值的半径谱序。定义
$$
           \delta=d/2-Q[w_1],\qquad
           T_t=(t^2\partial_t+dt-Q)w_t.
$$
有
$$
 \boxed{\qquad
           0\le\delta\le C_d\eta,\qquad
           \|T_t\|+t\|T'_t\|\le C_d\sqrt\eta\,t^{1-d/2},\qquad
           \sqrt{A[T_t]}\le C_d\sqrt\eta\,t^{(1-d)/2}.
        \qquad}                                                     \tag{4}
$$
事实上对 $a<h$，由[低谱卸权](harmonic.md#结论)及 (3)，在 $\mathbf1_{[0,a]}(A+Q)$ 的像上，$e^{sQ}$ 后的迹由常数乘 $(1-s)^{(d-a)/2}$ 上盖。因加权前后该迹相同，$\mathbf1_{[0,h)}(A+Q)\gamma_f=0$。现在按[沿低谱积分 (5)](oscillator.md#沿低谱积分)，将投影 $P$ 换作 $\mathbf1_{[0,h)}(A+Q)$，其余计算不用改动，因只用投影区间上端至多为 $d$。故
$$
               \|P w_1\|\le\frac{2.21}{1+d/2}\sqrt\delta .
$$
而 $\langle w_1,(A+Q)w_1\rangle=d-\delta$，故
$$
         \delta\le d-h+h\|P w_1\|^2
                  \le\eta/2+\frac{2.21^2d}{(1+d/2)^2}\delta .
$$
系数严格小于一。这给第一项。其余用[温度导数](oscillator.md#对一枚温度导数的控制)及[半径误差的能量范数 (6)](../modulus/perturbation.md#半径误差的能量范数)在重建的一次空间中的计算，后者只依赖一次半径谱序、物理齐性和径向切开式，故常数无关 $\eta,f,c$。

## 两种伸缩在热腿上接近

对每个固定 $B>0$ 有
$$
   \boxed{\qquad
      \sup_{0\le s\le B}\|(Z_s-1)w_t\|
                            \le C_{d,B}\eta^{1/4}t^{-d/2}.
          \qquad}                                                   \tag{5}
$$
由伸缩只需 $t=1$。对 $v\in V_A$，
$$
   i L_A(v,w_t)
      =\langle v,d w_t+2t w'_t-T'_t\rangle-A(v,T_t).                \tag{6}
$$
的确，$Qw_t=t^2w'_t+dt w_t-T_t$，两侧均在 $E_A$。对其作时间导数有 $Q w'_t=t^2 w''_t+(2+d)t w'_t+d w_t-T'_t$。代入 $A(v,Qw_t)-\langle Qv,A w_t\rangle$ 即得 (6)。这里的交换子配对可先对第一槽作半径截断。第二槽及其温度导数有任意多半径矩，$Qw_t$ 的图收敛由[径向切开式](../modulus/perturbation.md#半径误差的能量范数)得到，故可撤去截断。

对 $\langle U_s w_1,S_s w_1\rangle$ 求导。已知 $S_s w_1=e^{ds}w_{e^{2s}}$，导数作为 Hilbert 向量存在，两条轨道在 $V_A$ 均强连续。因此用 (1)、(6)，导数中前两项抵消，余下两项的模由 $C_{d,B}\sqrt\eta$ 上盖，因为 $A[U_s w_1]\le d/2$。两向量范数均为一，积分及开方得 (5)。此处不从物理能量估计 $Z_s$ 的逐时刻图范数。在[临界权的比较](critical.md)中，正是该项误差限制可用的积分增长率。
