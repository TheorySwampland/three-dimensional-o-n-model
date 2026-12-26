# 面积尺度上两组零点的共同极限

研究推导，待复核。三维最近邻，固定有限 $N\ge2$，任意偶周期边长 $L\ge4$。沿用[表面压强](surface.md) $D_L(h),\Sigma_\beta(h)$ 和[角根](tail.md) $v_{a,L}$。取 $V=L^3,\ A=L^2$。$D_L$ 的底层配分 $\exp D_L(h)$ 是 $h$ 的整函数，以 $\tau_{a,L}$ 记其正虚根的模长，按重数升序排列。

## 两组根

存在 $[0,\infty)$ 上局部有限的正测度 $\Gamma_\beta$，满足
$$
 \boxed{\begin{aligned}
    \frac1A\sum_a\delta_{\tau_{a,L}}
                       &\ \longrightarrow\ \Gamma_\beta,\\
    \frac1A\sum_a\delta_{r v_{a,L}}
                       &\ \longrightarrow\ \Gamma_\beta
             &&(0<r\le r_*,\ V r\to R\in(0,\infty)),\\
    \Sigma_\beta(h)&=\int_0^\infty
                  \log(1+h^2/t^2)\,d\Gamma_\beta(t).
 \end{aligned}}                                                       \tag{1}
$$
收敛为局部弱收敛，也允许 $\beta_L\to\beta>0$。第二行中 $r_*$ 是物理齐次场首根，$r$ 可取任何满足所列条件的幅度。特别在有序点可取 $r=r_*$。在 $a/A$ 趋于正数的情形，极限分位数的每个连续点因而给出两组有序根的同一极限，不预设极限测度有处处正的密度。

有
$$
 \boxed{\begin{aligned}
  \beta\in\mathcal D_N
      &\iff \int_0^1 t^{-2}\,d\Gamma_\beta(t)=\infty
       \iff 0\in\operatorname{supp}\Gamma_\beta,\\
  \lim_{t\downarrow0}\frac{\Gamma_\beta([0,t])}{\sqrt t}
      &=\frac8\pi\sqrt{\rho m},\\
  \lim_{t\to\infty}\frac{\Gamma_\beta([0,t])}{t^{2/3}}
      &=\frac{3\sqrt3}{\pi}(\beta/2)^{1/3}.
 \end{aligned}}                                                       \tag{2}
$$
其中 $m=m_*(\beta)$，$\rho$ 为体刚度。在给定 $r$ 如 (1) 时，对所有 $a/A\to\infty$ 还有
$$
           \boxed{\qquad
              \tau_{a,L}\sim r v_{a,L}\sim
               (\pi/(3\sqrt3))^{3/2}\sqrt{2/\beta}\,(a/A)^{3/2}.
                 \qquad}                                             \tag{3}
$$
这补充了[小于面积的三个范围](tail.md#三个区间)。这里的 $\Gamma_\beta$ 是对两缝总面积的一半归一化。其近零质量与高阶矩分别识别有序性和磁化率发散，但还没有随温度比较这些量。

## 变换极限

对互补源，非负展开中只保留两种总荷数相同的项。故配分为偶整函数，指数型至多 $V$。全部零点在虚轴，由[两荷源无零性](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)先补严格正的源系数再送到零，Hurwitz 时用正实轴非零。于是
$$
                         D_L(h)=\sum_a\log(1+h^2/\tau_{a,L}^2).
$$
对角根写
$$
       G_L(h)=\log\frac{F_r(-1-2h^2/r^2)}{F_r(-1)}
                   =\sum_a\log(1+h^2/(r v_{a,L})^2).
$$
先对固定 $h>0$ 证明 $G_L(h)/A\to\Sigma_\beta(h)$。用[负小源及避零](angles.md#两枚小的负荷源)的计算，主荷为 $h'=(h+\sqrt{h^2+r^2})/2$，另一荷为 $-r^2/(4h')$。按[任意强度下的整函数界](tail.md#角压强的两个尺度)，对数上界只比 $D_L(h')$ 多 $O(1)$，除 $(V r)^2/4$ 有界外只需 $Vh'\to\infty$。下界先改取主荷 $\eta h$，$0<\eta<1$，小负荷为 $-z/(V^2\eta h)$。沿下极限子列使相对无反荷时的配分比于 $z$ 的复紧集上收敛，选 $\eta R<R'<R$ 使其在 $z=(R')^2/4$ 的极限非零。新场 $R'/V$ 更小，新角参数渐近为 $\eta h V/R'<h/r$。于是由[逐根单调](inertia.md#各个角根及总荷的比较)，原比的下极限按面积取对数后至少为 $\Sigma_\beta(\eta h)$。送 $\eta\uparrow1$ 即证固定强度的变换极限。

两种情形同用[两端截断](angles.md#密度的反演)。此时 $\Sigma_\beta(t)=O(\sqrt t)$ 在零处成立，且无穷端为 $O(t^{2/3})$，由[表面压强 (1)](surface.md#结论)。故局部弱极限在原点无原子，全部对数积分收敛。对 $h>0$ 微分即得 Stieltjes 变换，唯一决定测度。这证明 (1)。

## 两种端点和高序号

对 (1) 在 $h\downarrow0$ 时除以 $h^2$ 再单调收敛，由[两阈值读法](surface.md#结论)得 (2) 第一行左边的等价，且发散时原点在支撑中。反之 $\beta\notin\mathcal D_N$ 时，[复向量场无零区](../disorder/stable.md)使 $\tau_{1,L}$ 一致离开零，故极限支撑也离开零。

一般地，若对某个尺度列 $Y$，除以正数 $H$ 后的对数变换在所有 $h=Yx,\ x>0$ 上趋于 $C x^\alpha$，$0<\alpha<2$，则将根坐标除以 $Y$，测度除以 $H$ 后，极限在 $[0,x]$ 的质量为
$$
                          \frac{C\sin(\pi\alpha/2)}\pi\, x^\alpha .
$$
仍是两端截断及 Stieltjes 唯一性，直接积分 $\int_0^\infty u^{\alpha-1}/(1+u^2)\,du=\pi/(2\sin(\pi\alpha/2))$ 即核对常数。这一说法也允许 $C=0$。将它用于 $\Sigma_\beta$ 的两个极限就得 (2) 余下两行。

对有限盒的任一 $Y\to\infty$，取 $H=A Y^{2/3}$。[单边的高强度估计](surface.md#大源的局部首项)直接给第一组根的变换极限。对第二组根，用前节的同一估计，主荷与 $Yx$ 的比趋一，下界取 $\eta Yx$ 再送 $\eta\uparrow1$，所得变换极限相同。选 $Y=(a/A)^{3/2}$，在极限质量一处两侧夹逼即得 (3)。
