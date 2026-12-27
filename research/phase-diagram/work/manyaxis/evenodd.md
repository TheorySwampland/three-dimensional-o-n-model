# 到二阶的单点报告可以一次抽到九分之二次幂，去掉二阶后可到四次根

**研究推导，待复核。** 用[高阶球谐的单点矩](uppermode.md#高阶反号)、[独立抽样的链式](successive.md#独立报告的熵)。仍为有限零场图，$N\ge3$，局部有界。给每个位置一个独立随机化的报告 $Y_i$，条件核只读 $s_i$，其在球面均匀概率 $\sigma$ 下的律为 $\gamma_i$。各报告可以不同。要求对每个有界实测试 $f$，
$$
            s\mapsto E[f(Y_i)\mid s_i=s]-\gamma_i f
                \quad\text{没有次数小于 }d\text{ 的球谐}.
                                                                    \tag{1}
$$
这里 $2\le d<N$。$d=2$ 允许每点原样报告任意轴绝对值、平面长度或整个无向轴。$d=3$ 时还要求不读二阶谐波，例如用 $\pm1$ 的二元报告，均值为有界三次球谐。报告额外噪声无需来自球面图。

## 结论

$u_i\in[0,1/2]$ 支于有限集 $S$，$U=\sum u_i$，$\rho_d(u)$ 取[逐元 $d$ 次幂](uppermode.md#结论)。取共同先验 $\mu$，任意改权 $\nu\le e^D\mu$，记 $\mathcal D=D(\nu\Vert\mu)$。独立于输入在各点按 $u_i$ 抽取 $A$。则
$$
 \boxed{\quad
       E_A D(\nu_{Y_A}\Vert\mu_{Y_A})
         \le C\,\rho_d(u)\big[(1+U)^d+(1+D)^{d-1}\big]\mathcal D .
         \quad}                                                    \tag{2}
$$
这里分布的下标含给定的各点报告核。最大相关的平方也可用同一上界因子，取 $D=1$ 即够。三维零磁化点、$n=|S|$，$u_i=U/n$，$D=n^{o(1)}$ 时，$d=2$ 可在 $U\le n^{2/9-\epsilon}$ 得幂收缩，$d=3$ 可在 $U\le n^{1/4-\epsilon}$ 得幂收缩。固定数目的均匀不放回抽取取[独立方案薄化](successive.md#三维原表)亦成立。

## 在已给部分报告后

给定 $A_0$ 的报告值，$k=|A_0|$，在参考律、改权律下的条件自旋分布分别记 $\lambda,\eta$。假设 $\eta\le e^B\lambda$，$B\ge0$。写 $D_1=D(\eta\Vert\lambda)$。则
$$
    \sum_{i\notin A_0} u_i D(\eta_{Y_i}\Vert\lambda_{Y_i})
       \le C \rho_d(u)\big[(1+k)^d+(1+B)^{d-1}\big]D_1 .            \tag{3}
$$
已报点的外邻位置可直接用数据处理及 $\max_i u_i\le\rho_d(u)$，费用为 $C k\rho_d(u)D_1$。其它位置的单点热浴核不变，且 $\lambda$ 相对原图在未报点上的密度至多 $e^{C k}$，先固定所报点的完整自旋再混合即可。

对每个剩余的非邻点取中心化报告测试 $h_i$，即 $\gamma_i h_i=0$，$\gamma_i h_i^2\le1$。由 (1) 和 Jensen，其输入均值在球面上只有至少 $d$ 阶的球谐，二阶范数至多一。记 $F_i$ 为此输入均值再作原热浴后的读数。$Z=\sum c_i F_i$，$V=\sum |c_ic_j|G_{ij}^d$。由[高矩 (2)](uppermode.md#高阶反号)，$p\ge2$ 时
$$
       \|Z\|_{L^p(\lambda)}\le C (k+p)^{d/2}\sqrt V.
$$
确实 $Z$ 只读未报点，按原图的 $k+p$ 阶矩和密度上界即可。现有
$$
               |(\eta-\lambda)Z|^2
           \le C V\big[(1+k)^d+(1+B)^{d-1}\big]D_1 .               \tag{4}
$$
写 $r=d\eta/d\lambda$，在 $r\le e$ 上用 $(r-1)^2\le C (r\log r-r+1)$ 后直接 Cauchy。其余按 $l<\log r\le l+1$ 分层，$l\ge1$ 为整数。记该层 $\eta$ 质量为 $a_l$，则 $\sum l a_l\le C D_1$。对非空层在其 $\eta$ 条件律下，$|Z|$ 的均值至多 $C(k+l+1+\log(1/a_l))^{d/2}\sqrt V$，用密度上界 $e^{l+1}/a_l$ 及 Hölder 即可。因此各层相加的费用平方至多
$$
        C V D_1 \sum_{1\le l\le B}
                    \frac{a_l}{l}(k+l+1+\log(1/a_l))^d .
$$
式中 $k+l+1$ 部分由 $\sum a_l\le1$ 符合 (4)。其余部分用 $a\log^d(1/a)\le C_d\sqrt a$ 及 $\sum \sqrt{a_l}/l\le C$。这就证明 (4)。

以 $p_i,q_i$ 记 $\eta,\lambda$ 在 $i$ 点重抽一次后给出的报告密度，相对于 $\gamma_i$。$q_i$ 也就是参考报告的原有边缘密度，且 $p_i,q_i$ 均与一一致可比。取 $c_i=u_i\|p_i-q_i\|_2$，$h_i$ 为相应归一差，则 $(\eta-\lambda)Z=\sum_i u_i\|p_i-q_i\|_2^2$，故 (4) 及 $\rho_d$ 给出这一和的上界。再用[逐色热浴的熵式](single.md#先平滑每一个单点)、数据处理及
$$
          D(\eta_{Y_i}\Vert q_i\gamma_i)\le
           2D(\eta_{Y_i}\Vert p_i\gamma_i)+C\|p_i-q_i\|_2^2
$$
即可得 (3)。先对有界测试证明，再按 $\gamma_i$ 的二阶均方逼近，故报告不需有限字母表。

## 条件密度上界过大的记录

固定 $A_0$，该批报告密度比记为 $r_0=d\nu_{Y_{A_0}}/d\mu_{Y_{A_0}}$。对 $\nu$ 几乎处处的报告，(3) 可以取 $B=D-\log r_0$，且 $D_1\le B$。在 $\log r_0\ge-1$ 上用 $B\le D+1$ 和 $E_\nu D_1\le\mathcal D$。在 $\log r_0<-1$ 上分成 $l\le-\log r_0<l+1$ 的各层，$l\ge1$。当 $l\le 1+D$ 时同样用链式。其余层上 $D_1\le D+l+1\le 2l+1$，每层 $\nu$ 质量至多 $C e^{-l}\mathcal D$，因为 $r_0\log r_0-r_0+1$ 在 $r_0<e^{-1}$ 有正下界。故
$$
               E_\nu[(1+B)^{d-1}D_1]
                              \le C(1+D)^{d-1}\mathcal D .
$$

最后在抽样概率 $t u_i$ 下按 $t$ 求报告相对熵的导数。正如[独立报告链式](successive.md#独立报告的熵)，每个未报点付条件报告相对熵乘 $u_i/(1-t u_i)$。代 (3) 和上一式，注意 $E(1+|A_0|)^d\le C_d(1+tU)^d$，从零到一积分即得 (2)。密度取 $1+\epsilon f$，对有界中心化 $f$ 在零展开后再作均方逼近，得到最大相关的结论。
