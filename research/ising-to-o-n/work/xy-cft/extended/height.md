# 在访问段上按输入的二阶矩补一次尾

**条件推导，待复核。** 仍取三维临界自由 XY 的不动磁聚点 $P$。本页至后续的条件是
$$
        \boxed{\qquad d_\chi\ne3
                    \quad\text{对每个非磁物理荷 }\chi .\qquad}      \tag{1}
$$
这里只看各荷的**最低**能量。允许非磁低层，也允许在这些荷里存在能量三的激发态。若 $d_\chi<3$ 的荷为空，可直接使用[原闭矢量消元](filter.md)。

## 在全部真实前向段上

由谱离散性，取 $0<\delta<1/100$ 使物理谱在 $(3,3+10\delta]$ 内为空，$d_\chi>3$ 的底能都高于 $3+10\delta$。仍取 $U=\mathbf1_{(0,3]}(D)\mathcal H$。按[同一组磁模板](filter.md#磁矢量的低层)选取 $F,g_i,G$。其构造只用 $U$ 及真空，允许磁谱之外另有低带。保持 (2)–(3) 的 $R_r,R^\nabla_r,d_r$ 记号。置
$$
             p_r(X)=\|E_p[X\mid S_r]\|_{L^2(q_r)},\qquad
             q_r={\rm free}_{Q_{4\lfloor r\rfloor}},
$$
矢量仍按各分量相加。则存在 $\gamma>0$、$P$ 的固定邻域、格长门槛、同一组模板及固定充分大的 $B$，使在磁律留在该邻域的任一晚期实段 $I=[l,u]$，$t\in I$，$r=e^t,T=u-t$ 时有
$$
  \boxed{\begin{aligned}
     m_{Br}(R_r X)&\le B^{-3-6\delta}m_r(X)
                               +C_B e^{-\gamma T}p_r(X),\\
     m_{Br}(R^\nabla_r Y)&\le B^{-4-6\delta}m_r(Y)
                               +C_B d_r(Y)+C_B e^{-\gamma T}p_r(Y).
    \end{aligned}}                                                   \tag{2}
$$
$X,Y$ 支在 $Q_r$，$E_pY_i=0$。可以在 $T$ 有限时先使用；若整条正半轴留在其中，则可固定 $r,X,Y$ 后送 $u\to\infty$。

证明取 $0<\gamma<\lambda/4$，$\lambda$ 为[看不见低荷 (1)–(2)](restriction.md#结论)的常数。按[一步估计](filter.md#一步估计)的次序先选内表、$B$、逼近精度及外表。若结论不成立，取邻域缩小、格长门槛增大、误差常数趋于无穷的反例列。按 $m_r=1$ 归一，零范数输入的外部预测及外配对本来都为零。一次转移和两投影本身有粗的一致界，所以 $T\to\infty$，$p_r\le C e^{\gamma T}$，矢量情形还有 $d_r\to0$。投影后读数的 $p_r$ 仍有同一上盖。确实所减的固定光滑内制备及其归一差分在自由盒下二阶矩共同有界，系数由外行范数控制。

对投影后每一分量应用[低荷消失](restriction.md#结论)。先给定 $S_r$ 的预测再截幅只为读取其径向向量，闭性检验仍用原来的整份读数。于是所有底能小于三的非磁荷在整个径向向量中缺席。其余非磁荷的底能严格高于 $3+10\delta$，而且各荷约化平移、升降及转动。故[厚壁插入 (6)](filter.md#厚壁插入和外端梯度)以后关于非磁层与磁层的论证都成立。按[一步估计](filter.md#一步估计)同时得到两种反射上盖，从而目标 $m_{Br}$ 的上极限至多为相应 $B^{-j-6\delta}/4$，$j=3,4$，与反例矛盾。$\gamma$ 的选取只要求使用当前点的有限枚低荷，不要求统一于所有 $P$。

## 每个峰使用的高度

在一列 $I=[l,u]$ 上 $l\to\infty$、磁律一致趋于 $P$。记 $h_I(t)=\min(t-l,u-t)$，
$$
 M(t)=\min(t^\xi,h_I(t)),\qquad
 \sigma(t)=e^{-t^{\xi/2}}+e^{-\nu h_I(t)},\qquad
 a(t)=H_\nu(t)+\sigma(t).
$$
$\xi$ 使用[格长速度](../copy/speed.md)的固定小指数。取 $h_I(t)\to\infty$ 的时刻，$R=e^t$，用 $a(t)$ 作[完整散度峰 (1)](peak.md#结论)的除数。断言在 (1) 下仍有
$$
                    z\in\mathcal H .
                                                                    \tag{3}
$$
$\nu$ 需充分小。$c=1$ 作除数时也成立。

取小常数 $\eta>0$，用相对网距 $h'=\exp(-\eta M(t))$、裁剪倍数 $(1+\log(1/h'))^A$，在 $R$ 单位取[实际应力网](../copy/stress.md#网和原格模板)的散度 $\widetilde{\mathcal V}_R$。$\log(1/\zeta_R)\gg t^\xi$，故所用网距在允许范围。由[网距比较 (3)](../copy/stress.md#逐尺度的自由壁界)及[固定阶格差矩](../copy/stress.md#格差与单镜的基本估计)，有某个 $c>0$ 使
$$
 \begin{aligned}
      m_R(\widetilde{\mathcal V}_R-\mathcal V_R)&\le C e^{-c\eta M(t)},\\
          \|\widetilde{\mathcal V}_R\|_{L^2(q_R)}
                     &\le C e^{5\eta M(t)}.
 \end{aligned}                                                       \tag{4}
$$
取 $5\eta<\gamma$，再取 $\nu<c\eta/4$ 且 $\nu<\gamma$。在充分晚段有 $a(t)\ge e^{-\nu M(t)}$，因为 $e^{-t^{\xi/2}}\ge e^{-\nu t^\xi}$。故 (4) 首式除以 $a$ 后仍趋零，次式除以 $a$ 后满足[二阶增长限制](restriction.md#结论)。这给 $x(\mathcal V_R/a)$ 在所有 $d_\chi<3,\chi\ne1$ 上投影为零。它在 $L_0$ 处恰为 $L_0^{-4}(P_i z)_i$，由 $\sum K_i P_i\ge6D$ 及 (1) 得 (3)。注意并未对原来的细网给二阶增长限制。

用 $c=1$ 的版本，不动性及[检测](../modulus/detect.md)还给 $A_{e^t}\to0$，故 $a(t)=o(1)$。若 $r_P=0$，在 (1) 下已有[全段静止](quiet.md#局部结果)。确实在趋于 $P$、离端点趋于无穷的任意列上，
$$
                 A_{e^t}=o\big(H_\nu(t)+\sigma(t)\big).
$$
否则用 (3) 及非零峰矛盾。因而可固定邻域和门槛，在离端点至少 $H_*$ 的内部取 $A_{e^t}\le (H_\nu(t)+\sigma(t))/4$；若无此门槛，逐个缩小邻域取出反例列即可。取 $H_\nu$ 的上确界时，离端点不足 $H_*$ 的两头用有界性估至 $C e^{\nu H_*}\sigma(t)$，内部用 $e^{-\nu|s-t|}\sigma(s)\le\sigma(t)$，便得同样的 $H_\nu(t)\le C\sigma(t)$ 及各磁矩的总变差界。
