# 一键大幅降耦合与先删边再取平均

研究推导，待复核。这一页比较**已经归一化**的 Fourier 矩或增压。有限图上，去掉整条键造成的损失由未去掉前的该键导数控制，代价仅依赖该键强度的上界。由此得到三维假设温带对独立删边的耐受性。这里每张图先取 Gibbs 平均，然后对删边平均。它与[在边权中混入反号](sign.md)不同。

当所有比较耦合都非负，原单元的[有限组键同时削弱](../../../ising-to-o-n/work/xy-threshold/dormant/sprinkle.md#一次随机删块的确定下界)已经给出稀疏独立删点的比较。这里的核论证另外覆盖一条键反号的一侧，并在 (4) 给出任意正保留率的幂次形式。

## 一条键

有限 XY 铁磁图可含非负场，把场视为通向鬼点的键。取整数荷 $p$，写 $F=\langle\cos(p\cdot\theta)\rangle$。将指定键的强度改为 $s$ 时，记 $F_s$，其它耦合固定非负。对 $s>0$ 和 $-s\le t\le s$，$d=s-t$，有
$$
   \boxed{\quad
       0\le F_s-F_t
          \le d e^{\sqrt2 d}\frac{Z_s}{Z_t}\partial_s F_s
          \le d e^{(1+\sqrt2)d}\partial_s F_s .
      \quad}                                                        \tag{1}
$$
特别允许 $t=0$，不要求 $p$ 的大小有界。

再取逐点场 $H\ge K\ge0$，只改变一条普通键，令
$$
     P_s=\log Z_H(s)-\log Z_K(s),\qquad
     \Delta_s=\partial_s P_s=\langle C_e\rangle_{H,s}-\langle C_e\rangle_{K,s}.
$$
对 $0\le t\le s$，
$$
  \boxed{\quad
     0\le 1-e^{-(P_s-P_t)}
          \le d e^{(1+\sqrt2)d}\Delta_s,
       \qquad
     P_s-P_t\le d e^{(2+\sqrt2)d}\Delta_s .
    \quad}                                                          \tag{2}
$$
这是因为 $e^{P_s}=\langle\exp\sum_x(H_x-K_x)\cos\theta_x\rangle_{K,s}$，所测量是非负系数的余弦和。对该和用 (1) 再除以 $e^{P_s}$。另外 $\Delta_s\in[0,1]$，所以 $0\le P_s-P_t\le d$。最后用 $u\le e^u(1-e^{-u})$ 即得。

## 核的比较

用[奇重项衰减](sign.md#双角核)的符号 $x,y,a,b$，两份分别取角和差，物理键余弦为 $xy+ab,xy-ab$。计算 $Z_sZ_t(F_s-F_t)$ 时，对该键需要的反对称核是
$$
        2e^{(s+t)xy}\sinh(d ab) .
$$
其它键的共同因子为 $e^{2J\cos(\nabla\alpha)\cos(\nabla\delta)}$，两角分别插入相同的正弦 $\sin(p\cdot\alpha),\sin(p\cdot\delta)$。对 $Z_s^2\partial_s F_s$ 对应的核是 $2ab e^{2sxy}$。因此只需证明正半定核序
$$
            0\preceq e^{(s+t)xy}\sinh(d ab)
                          \preceq d e^{\sqrt2 d} ab e^{2sxy}.         \tag{3}
$$

令 $w=s+t\ge0$。对有限角集上的任一实线性泛函 $L$，左侧待估计的二次型为
$$
      Q=\sum_{j,k\ge0}\frac{w^j d^{2k+1}}{j!(2k+1)!}
       \left|\sum_{l=0}^k (-1)^l \binom kl L(ax^{j+2l})\right|^2 .
$$
固定 $m=k-l$，按不同 $m$ 对 $(j,k)$ 的平方和范数用三角不等式。因
$$
    \binom kl\sqrt{\frac{(2l)!}{(2k+1)!}}
           \le \frac{2^{-m/2}}{m!},
$$
有
$$
 \begin{aligned}
    \sqrt Q
       &\le \sqrt d\,e^{d/\sqrt2}
          \left(\sum_{j,l\ge0}
                 \frac{w^j d^{2l}}{j!(2l)!}|L(ax^{j+2l})|^2\right)^{1/2}\\
       &\le \sqrt d\,e^{d/\sqrt2}
          \left(\sum_{n\ge0}\frac{(2s)^n}{n!}|L(ax^n)|^2\right)^{1/2}.
 \end{aligned}
$$
最后一步按 $n=j+2l$ 合并，用 $w+d=2s$。这给出 (3) 及 (1)。本论证还允许未改动的边换成[反号混合边权](sign.md)，只要对应的公共双角核半正定。

## 独立删边

固定非负边强表 $K_e$ 和各键欲再加入的强度 $0\le J_e\le M$。各键独立取 $\varepsilon_e\in\{0,1\}$，保留率 $q_e$。以下用 $G$ 代表有限图余弦矩 $F$，也可以代表对两固定场的增压 $P$，此时只在普通键上操作。令
$$
        c_F=e^{(1+\sqrt2)M},\qquad c_P=e^{(2+\sqrt2)M}.
$$
则
$$
    \boxed{\quad
        G(K+J q^{c_G})\le
          \mathbb E G(K+J\varepsilon)
             \le G(K+J).
    \quad}                                                          \tag{4}
$$
幂与乘法均按坐标取。右侧来自逐边单调性。对左侧记中间项为 $L(J,q)$。条件于其它键，由 (1) 或 (2)
$$
          q_e\partial_{q_e} L\le c_G J_e\partial_{J_e} L .
$$
先设 $q_e>0$。沿 $J_e(v)=J_e q_e^{c_G} e^{c_G v}$，$q_e(v)=e^{-v}$，从 $0$ 积到 $-\log q_e$，逐键即得。再用连续性处理零保留率。

三维若 $\beta_\chi<s<t<\beta_c$，取 $M=t$，只需 $q<1$ 足够接近一以使 $t q^{c_F}\ge s$。全格以概率 $1-q$ 独立删键，留下的每条强度为 $t$，则删边后自由两点的期望逐点不小于 $G_s$，不大于 $G_t$。这是有限自由盒中取 $K_e=0$ 后用单调极限。尤其平均磁化率和平均平方泡图都发散，后者用 Jensen 和[平方泡图发散](../../../ising-to-o-n/work/os/reflection.md#结论)。这个推论不把平均发散解释为几乎处处发散。

## 适用边界

(2) 直接给出一次去掉一条普通键的增压损失上界。连续去掉很多键时，第二次的导数已经在去掉第一条以后的图上。(4) 允许独立随机删除，但其左端仍是同一个量在降低过耦合的图上的值。它没有将一条相互关联的闭游走所造成的总损耗直接控制为原图各条响应的和。
