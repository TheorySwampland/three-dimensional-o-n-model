# 分离无场余项与实场余项的倍增

研究推导，待复核。三维最近邻单位球面，固定有限 $N\ge2$，逆温在有序集内的紧区间。沿一根格轴给 $X,Y$ 平面化学势 $\mu$，同面场 $hX$。用[同面联合体压强](ramp.md)记号 $\mathcal P(\mu,h)$、$g(\mu)=\mathcal P(\mu,0)$、$P(h)=\mathcal P(0,h)$。写 $m=m_*(\beta)$，$\rho$ 为体刚度，$\lambda=m/\rho$，并定义
$$
  D(\mu,h)=\mathcal P(\mu,h)-P(h)-\tfrac12\rho\mu^2,\qquad
  M(\mu,h)=\partial_h\mathcal P(\mu,h),\qquad
  m_\mu=M(\mu,0+).
$$

正 $h$ 处用[联合实解析性 (5)](biased.md#体压强的导数与一阶跳跃)的普通导数。以下割线证明也直接给出凸右导数的版本。

## 结论

给定 $2<q<6$。若 $D(\mu,0)\le C|\mu|^q$，则在充分小的 $|\mu|,h$，$h\ge0$，有
$$
 \boxed{\begin{aligned}
     0\le D(\mu,h)&\le C'\mu^2
           \left(|\mu|^{q-2}+h^{3/2-3/q}\right),\\
     M(\mu,h)&\le m+C'\left(\sqrt h+|\mu|^{q/3}\right).
 \end{aligned}}                                                     \tag{1}
$$
第二行允许取 $h=0+$。特别地，[无场余项上界](expense.md#结论)无条件允许 $N\ge3$ 取任意 $2<q<3$，XY 取任意 $2<q<13/4$。若能把 $N\ge3$ 的无场余项界到 $O(|\mu|^3)$，则联合余项也会有 $O(\mu^2\sqrt h+|\mu|^3)$ 的上界。

对 **XY**，任意固定 $K<\infty$、$\epsilon>0$，在 $|\mu|\le K\sqrt h$ 得
$$
 \boxed{\begin{aligned}
    \mathcal P(\mu,h)
       &=m h+\frac{\rho\mu^2}2+\frac{(\lambda h)^{3/2}}{12\pi}
                                             +O_{K,\epsilon}(h^{41/26-\epsilon}),\\
    M(\mu,h)
       &=m+\frac{\lambda^{3/2}}{8\pi}\sqrt h
                                             +O_{K,\epsilon}(h^{7/13-\epsilon}),\\
    0\le m_\mu-m&\le C_\epsilon |\mu|^{13/12-\epsilon}.
 \end{aligned}}                                                     \tag{2}
$$
前两行不要求 $\mu/\sqrt h$ 以正幂趋零。第三行是在零实场的偏移背景读右导数。对 $N\ge3$，[局部 Taylor 系数](power.md)预测同阶时另有 $(N-2)(\lambda h+\mu^2)^{3/2}/(12\pi)$，本页未证那项。

## 先在无场和加倍后的场之间插入割线

对每份平面外记录，给定实场后的圆周图满足[纯虚偏移的倍增](../../../ising-to-o-n/work/continuity/cumulant.md#共同无向图)。对该记录按实场无偏移的原分布平均，用 Jensen 后送体极限，得
$$
                    4D(\mu,h)\le D(2\mu,h).
                                                                    \tag{3}
$$
$D(\mu,0)\ge0$ 由[无场刚度下界](../../../ising-to-o-n/work/continuity/pressure-reverse.md#定理)。XY 把场当作零偏移的边，[场强增加](../../../ising-to-o-n/work/lee/potential.md#纯虚偏移的单调性)使 $D$ 关于 $h$ 不减，所以 $M(\mu,h)\ge M(0,h)\ge m$。$N\ge3$ 用[刚度修正](../thermal/correction.md#结论)，充分小正场上 $\rho(h)>\rho$，由[同面下界 (1)](ramp.md#结论)仍有 $D\ge0$。此处不对一般分量数假定场强单调性。

置
$$
    B(\mu,h)=\mathcal P(\mu,h)-m h-\rho\mu^2/2
                 =D(\mu,h)+B(0,h),\qquad
           0\le B(0,h)\le C h^{3/2}.
$$
最后一式用同一[正场修正](../thermal/correction.md#结论)。固定 $a=2q/3$，$t=|\mu|>0$。由 (3) 和[实场凸性](../../../ising-to-o-n/work/continuity/density-energy.md#二与齐次磁场的联合凸性)，
$$
 \begin{aligned}
  4 B(t,t^a)
       &\le 3B(0,t^a)+B(2t,t^a)\\
       &\le 3B(0,t^a)+(1-2^{-a})B(2t,0)
                             +2^{-a}B(2t,(2t)^a).
 \end{aligned}
$$
前两项都是 $O(t^q)$。除以 $4t^q$，右端最后一项为
$$
          2^{q/3-2}\frac{B(2t,(2t)^a)}{(2t)^q}.
$$
系数严格小于一。倍增到固定小区间即得 $B(t,t^a)\le C t^q$，用实场凸性再与 $B(t,0)$ 插值得到
$$
             0\le h\le t^a\quad\Longrightarrow\quad
                      B(t,h)\le C t^q.                              \tag{4}
$$

若 $h>t^a$，取 $s=2^n t$ 为首次满足 $s^a\ge h$ 的点。由 (3)、(4)，
$$
            D(t,h)\le(t/s)^2 D(s,h)
                         \le C t^2 s^{q-2}\le C' t^2 h^{3/2-3/q}.
$$
这就证明了 (1) 的第一行。它也给 $B(t,h)\le C(t^q+h^{3/2})$。在 $h$ 处取长度 $t^a+h$ 的向右割线，用 $B(t,h)\ge0$，所得上界为 $C(t^{q/3}+\sqrt h)$，即 (1) 第二行。

## XY 的首场阶与磁化

令 $q$ 自下趋近 $13/4$，则 $3/2-3/q$ 趋近 $15/26$。$|\mu|\le K\sqrt h$ 时，(1) 给 $0\le D\le C_{K,\epsilon}h^{41/26-\epsilon}$。用[零偏移正场压强](../thermal/correction.md#结论)的 $O_\epsilon(h^{13/8-\epsilon})$ 余项即得 (2) 第一行。

在 $[h,2h]$ 有 $P''\le C h^{-1/2}$，见[同场纵向系数](../thermal/correction.md#结论)。取长度 $b=h^{1+1/26}$ 的右割线，则
$$
  0\le M(\mu,h)-M(0,h)
          \le C b h^{-1/2}+D(\mu,h+b)/b
          \le C_{K,\epsilon} h^{7/13-\epsilon}.
$$
用 $M(0,h)$ 的已知展开即得第二行。第三行是 (1) 在 $h=0+$ 的应用。此处全部常数限在有序紧区间，不据此外推到尚未排除的有限右端。
