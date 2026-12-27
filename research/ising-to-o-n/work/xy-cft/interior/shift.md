# 相对平移的面积费用和邻近密度矩

**研究推导，待复核。** 在[指数得分](entropy.md#结论)的全部条件下加强其截面代价。$A$ 侧直径至多 $R$，对面可以是整个无界半空间，当前间隙为 $d>0$，置 $K=(1+R/d)^2$。在每个连续磁聚点，或整组格移联合曲线的共同极限中，法向及切向都有
$$
 \boxed{\begin{aligned}
      d\,|\nabla\log\mu_z(f)|&\le C(\sqrt{K x}+x),
              \qquad x=\log(1/\mu_z(f)),\\
      \|d S_z\|_{p,\mu_z}&\le C(\sqrt{K p}+p),\qquad p\ge1 .
 \end{aligned}}                                                     \tag{1}
$$
这里 $0\le f\le1$ 为固定联合测试，取正期望时使用。特别地，相对平移 Fisher 信息至多 $C K/d^2$。若 $R/d$ 有界，任意固定阶可保留。小端的额外距离幂仍见[远半空间](../locality/fisher.md)。

用初始间隙 $d$，记 $h=|z|/d\le 1/4$，$\mathcal R=d\mu_z/d\mu_0$。若 $\alpha>0$ 且 $\alpha h\le c$，则
$$
  \boxed{\qquad
    \max\!\left\{\log\int\mathcal R^{1+\alpha}\,d\mu_0,\quad
              \log\int\mathcal R^{-1-\alpha}\,d\mu_z\right\}
                   \le C\alpha(1+\alpha)h^2 K .
            \qquad}                                                 \tag{2}
$$
令 $\alpha\downarrow0$ 得两向相对熵上界 $C h^2 K$。同样的结论适用于在两侧联合读数后再作任何固定处理。这些常数与测试数目、精度和转移格距无关。这里的幂矩仍针对**不同位置的两份联合律**。

## 两项耗散分开计算

采用[双向的耗散](entropy.md#双向的耗散)的 $u,v,T,L,P_t,U_s,V_s,\rho$，$p=\langle u,P_t v\rangle$。把 $\mathcal E_s$ 的两项分别记为 $E_s^u,E_s^v$。按该文 (6) 的证明分开上盖，
$$
       D_u=\int_0^t E_s^u\,ds\le p(CK+2x),\quad
       D_v=\int_0^t E_s^v\,ds\le p x,\qquad x=\log(1/p).            \tag{3}
$$
后者只用 $v\le1$，$u$ 为概率密度。对法向，使用 (7) 以前的两因子及 Cauchy，
$$
       |\partial_t p|
          \le \tfrac12\int |a_1-a_0||b_1-b_0|\,\rho(dx')T(x',dy')
          \le C \sqrt{E_s^u E_s^v} .
$$
这里 $x',y'$ 表面状态及未动的参考坐标，$a_i,b_i$ 为两点的 $U_s,V_s$ 值。再对 $s$ 用 Cauchy，得到 $t|\partial_t p|\le C\sqrt{D_uD_v}$。

对切向，选任意固定 $M\ge1$ 和相位
$$
                      \psi_s=\sqrt{U_s}\ V_s^{1/2+\mathrm i M}.
$$
因为指数的实部总为 $1/2$，按两因子作差及[谱锥 (4)](entropy.md#一张整面上的端向量)，有
$$
         |\operatorname{Im}\langle\psi_s,U\psi_s\rangle|
                           \le C(E_s^u+(1+M^2) E_s^v).
$$
$U$ 是切向格移。仍先截断 $u,v$ 到正紧区间，令截断高度为 $N$。在中间三分之一时间上，[切向的 Taylor 余项](entropy.md#切向的相位)给左侧取绝对值以前的数为
$$
           M\langle U_s,(U-I)V_s\rangle+O_{M,N}(t^{-2})
                  = M\langle u,(U-I)P_t v\rangle+O_{M,N}(t^{-2}).
$$
沿 $s$ 积分并除以 $M$，得
$$
          t|\langle u,(U-I)P_t v\rangle|
                  \le C(M^{-1}D_u+M D_v)+O_{M,N}(1/t).
$$
按[传回实际步数](entropy.md#传回真实步数)，先送格距，再送 $N$，故末项消失。$M$ 仍可任取，在 $x>0$ 用 $M=\sqrt{1+K/x}$，$x=0$ 用常数上界再令 $M\to\infty$。得到 (1) 首式。

在 $\mu_z$ 下用位移得分的每个实分量作上、下尾指标，记尾概率 $q$。若门槛为 $y/d$，则 $y\le C(\sqrt{K\log(1/q)}+\log(1/q))$。故 $q\le e^{-c\min(y^2/K,y)}$，积分即得 (1) 第二式。

## 改用任意参考概率

对固定方向的得分乘 $d$ 记为 $X$，它在当前律下均值为零。由 (1)，
$$
              \log E e^{sX}\le C K s^2 \qquad (|s|\le c).          \tag{4}
$$
确实取独立副本 $X'$，由 Jensen 可用 $E\cosh(s(X-X'))$ 上盖。二次及以上的偶项之和由
$\sum_{j\ge1}[(C s^2K)^j/j!+(C s^2)^j]$
上盖，故取 $c$ 充分小可得 (4)。

先在任意有限联合分箱上计算，整个移动过程中按原标签使用。每个保留格在途中都有正概率，由[近移比较 (3)](entropy.md#结论)可知。对任一固定分箱概率 $\lambda$，记
$$
                    A(t)=D(\lambda\Vert\mu_{tz}),\qquad 0\le t\le1.
$$
对端点的相对熵使用分箱后的律。沿线段间隙至少 $3d/4$，故由 (4) 和熵对偶，
$$
                    |A'(t)|\le C h(\sqrt{K A(t)}+A(t)).           \tag{5}
$$
确实对两种符号用 $s E_\lambda X\le A(t)+C K s^2$，取 $s$ 为 $c$ 与 $\sqrt{A(t)/K}$ 的较小者。$A(t)=0$ 时按极限。对 $\sqrt{A(t)+\epsilon}$ 应用 Grönwall，再送 $\epsilon\downarrow0$，得
$$
        \sup_t\sqrt{A(t)}\le e^{C h}\sqrt{A(1)}+C h\sqrt K .
$$
代回 (5)，有
$$
      E_\lambda\log\mathcal R=A(0)-A(1)
           \le C\left(h\sqrt{K A(1)}+h A(1)+h^2 K\right).           \tag{6}
$$
这里的 $\mathcal R$ 暂作分箱比。对端点 $\mu_z$ 与函数 $\alpha\log\mathcal R$ 用熵对偶。对所有 $\lambda$，(6) 给
$$
      \alpha E_\lambda\log\mathcal R-A(1)
                   \le C\alpha(1+\alpha)h^2 K
$$
在 $C\alpha h\le1/2$ 时成立，平方根项用 Young 不等式。取上确界即得 (2) 的第一项，端点互换相同。对全部有限分箱取上确界得到原律的幂矩，因密度比在分箱中取条件期望。

## 指数小量可以平移的宽度

以同一个 $0\le f\le1$ 读两种位置。若 $\mu_0(f)\le e^{-H}$，则对
$$
                 |z|\le c_1 d\min(1,\sqrt{H/K})
$$
有 $\mu_z(f)\le e^{-c_2 H}$，$c_1,c_2>0$ 固定。直接在 (2) 中取 $\alpha=1$，用 Cauchy 即得。特别是当 $\sqrt K=1+R/d$ 远大于 $\sqrt H$ 时，可以移动的长度为 $d\sqrt{H/K}$ 的同阶量。这个幅度只控制一段平移，不足以将整张窄隙表拆成独立两半。
