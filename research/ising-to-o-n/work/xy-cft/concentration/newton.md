# 实轴有界的报告分解与格上高阶差商

**研究推导，待复核。** 下述引理把报告分子对纯噪声的少量可积性、每阶核的粗差商，转成真实报告下所有固定高矩的差商界。不用相对密度的负矩。

## 格上插值

记 $\mathcal Q_r=[-r,r]^3\cap a\mathbb Z^3$，$0<a\le1$，$\nabla$ 表示格步差除以 $a$，允许任意正负坐标方向。函数 $h$ 在 $\mathcal Q_{1/4}$ 上有 $|h|\le b$，且对每个 $m$ 阶混合差商有
$$
                |\nabla^\nu h|\le B,\qquad |\nu|=m ,
$$
只在差分所用小盒包含于 $\mathcal Q_{1/4}$ 时要求。取 $1\le k<m$、$s\in\mathcal Q_{1/8}$ 和 $0<\rho\le1/64$，则
$$
       |\nabla^\alpha h(s)|
          \le (C m^2/\rho)^k\big(b+(C\rho)^m B\big),
                       \qquad |\alpha|=k .                          \tag{1}
$$
设差分所用小盒在 $\mathcal Q_{1/4}$ 内。可先平移起点，将所有负向差改成正向差。若 $a\ge c\rho/m^2$，直接展开即得。余下情形下，取改后的起点 $s'$ 为原点，$\ell=a\lfloor\rho/a\rfloor$，所用扩充正向盒 $[0,\ell]^3$ 均在规定区域。

在此盒上作总次数 $m-1$ 的 Newton 多项式
$$
             P(x)=\sum_{|j|<m}
                      \left(\prod_{d=1}^3 {x_d/a\choose j_d}\right)
                       a^{|j|}\nabla^j h(s').
$$
在格点 $x$ 的误差至多 $(C\rho)^m B$。可逐轴用一元前向差公式，每取一项 $j_d$ 就把下一轴允许的余项阶数降低 $j_d$，余项中用到的总阶准确为 $m$。一元 $l$ 阶余项系数和至多 $\binom{x_d/a}{l}a^l$，按总阶相加即得所称界。$P$ 在任意 $|j|\le m-1$ 的原点差商与 $h$ 完全相同。

在连续盒上每轴 Markov 不等式给一阶导数上界 $2m^2\|P\|_\infty/\ell$。任一点移到最近格点，因 $a\le c\rho/m^2$ 可把误差吸收到左边，故 $\|P\|_\infty\le2(b+(C\rho)^m B)$。再用 $k$ 次 Markov 和差分积分，即得 (1)。

## 真实报告

令 $\mu$ 为报告概率律，$|M(s)|\le1$，$s\in\mathcal Q_{1/4}$。设参数 $R\ge2$，对任意可测 $|u|\le1$ 存在分解
$$
      h(s)=\int u M(s)\,d\mu=\sum_{n\ge0} h_n(s)
$$
使在该盒上
$$
  \begin{aligned}
       |h_n(s)|&\le e^R e^{-n/R},\\
       |\nabla^\nu h_n(s)|
          &\le\big(CR(1+n+m)\big)^{C(1+n+m)},\qquad|\nu|=m\ge1 .
  \end{aligned}                                                      \tag{2}
$$
各常数与 $u$ 无关。则对 $s\in\mathcal Q_{1/8}$，差分小盒留在 $\mathcal Q_{1/4}$ 内，所有 $k=|\alpha|\ge1$、$p\ge1$ 都有
$$
     \boxed{\quad
        \|\nabla^\alpha M(s)\|_{L^p(\mu)}
                       \le\big(C R p(1+k)\big)^{C k}.
     \quad}                                                         \tag{3}
$$

**证明。** 取任一事件 $E$，$d=\mu(E)>0$，并取支于 $E$ 的 $u$。有 $\sup |h|\le d$。选
$$
                N=\lceil C R(R+\log(1/d))\rceil .
$$
对 $0\le n\le N$ 的项合并为一项 $H_N$，其模至多 $2d$。对 $n>N$ 令 $H_n=h_n$，其模至多 $d\, e^{-n/(2R)}/R$。对 $n\ge N$，取 $m=n+k+2$，(2) 给 $H_n$ 的所有 $m$ 阶差商上界 $(C R m)^{C m}$。取 $\rho=(C_1 R m)^{-C_1}$，$C_1$ 足够大，则 (1) 中的余项至多 $e^{-2m}$，可以吸收到各项上述实模上界。由 (1) 及
$$
          \sup_{n\ge1}(n+k+2)^{C k} e^{-n/(4R)}
                                \le (C' R (1+k))^{C'k},
$$
求和得到
$$
           |\nabla^\alpha h(s)|
                 \le d\,\big(C R(1+k+\log(1/d))\big)^{C k}.         \tag{4}
$$
取 $u$ 为 $\nabla^\alpha M(s)$ 在事件上的共轭相位。对任意 $t\ge0$，若绝对值超过 $\big(CR(1+k+t)\big)^{Ck}$ 的事件质量大于 $e^{-t}$，就与 (4) 矛盾。将这个尾界积分给 (3)。这里所用的高阶差分只为控制同一项的实插值，展开次数 $n$ 可以远大于 $1/a$，因为这种情形由 (1) 的直接展开分支处理。
