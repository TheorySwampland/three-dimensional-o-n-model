# 平行臂在多处标记上的相消要求

**研究推导，待复核。** 取[不同条数平行臂的占时矩阵](../onset/harmonic.md)的有限零场铁磁 XY 图，$0\le q\le1$。保留固定端 $i,k$，$C_n=\widehat{z_i^n\bar z_k^n}>0$，$F=C_1$。记 $\mathbb P_n=n!\Pi_n/C_n$，$T$ 是 $n$ 臂在每处的总实际时间。对任意非负格点权 $v$ 设
$$
             X_v=v\cdot T,\qquad d_n(v)=C_n\mathbb E_n X_v.
$$
用 $v=\delta_j$ 就是单标的 $D_n$。本页把[二臂至三臂的判据](ratio.md#加入一条平行臂)未能直接排除的情形扩到有额外筛选的各次标记。

## 整份删后表及任意阻尼

取满足 $d_2(v)>0$ 的权，记
$$
      \eta=\frac{d_3(v)}{F C_2 d_2(v)}\le \frac{d_3(v)}{F^5d_2(v)},
                    \qquad m_n=\mathbb E_n X_v.
$$
由[差的正半定性 (2)](../onset/harmonic.md#带标记的差)，$|m_2-m_1|\le\sqrt{\eta m_1m_2}$。因此 $\eta\le1$ 时 $m_1,m_2$ 上下可比。下面允许按多个位置选用不同的阻尼。

对任意 $0\le a\le A v$，用[根闭迹衰减 (6)](../traceaxis/active.md#时间衰减)以速率表 $a$ 从 $q$ 走一单位时间，记新表为 $b$。则
$$
 \boxed{\begin{aligned}
     &\mathbb E\left|\frac{C_2(b)}{C_2}-\frac{F(b)}{F}\right|
          \le \sqrt{\eta}\,A\sqrt{m_1m_2},\\
     &\left|\mathbb E_2(1-e^{-X_a})-\mathbb E_1(1-e^{-X_a})\right|
          \le\sqrt{\eta}\,A\sqrt{m_1m_2}.
 \end{aligned}}                                                     \tag{1}
$$
第一行允许在同一份删后表上任添模至多一的有号筛选。确实对每个 $b\le q$，由所引差矩阵取 $1,3$ 两行，
$$
           |F C_2(b)-C_2 F(b)|^2
                    \le [F-F(b)] [C_3-C_3(b)] .
$$
取均值后用 Cauchy，再把两份平均下降写成相应未归一臂上的 $1-e^{-X_a}$，分别以 $A d_1(v), A d_3(v)$ 上控。除以 $F C_2$ 即得。第二行由三角不等式。

因此在 $\eta\le1$ 时，对 $0\le a_l\le A_l v$、任意固定 $s\ge1$ 有
$$
  \left|(\mathbb E_2-\mathbb E_1)
        \prod_{l=1}^s(1-e^{-X_{a_l}})\right|
           \le 2^{s-1}\Big(\sum_l A_l\Big)\sqrt{\eta m_1m_2}.       \tag{2}
$$
这只是把乘积展开后按非空子集用 (1)。特别地令 $v\cdot q\le1$。在两份概率上分别按 $X_v/m_n$ 偏置，记作 $\mathbb P_n^*$。对任意固定个 $0\le u_l\le v$，
$$
 \boxed{\quad
      \left|(\mathbb E_2^*-\mathbb E_1^*)
           \prod_{l=1}^s X_{u_l}\right|\lesssim_s
                                \eta^{1/(2s+2)} .
         \quad}                                                      \tag{3}
$$
确实把 $u_0=v$ 添在最前面，在 (2) 中用 $a_l=t u_l$，除以 $t^{s+1}$。每个 $X_{u_l}\in[0,1]$，故近似误差在各份期望中至多 $C_s t m_n$。取 $t=\eta^{1/(2s+2)}$，再用 $m_1/m_2=1+O(\sqrt\eta)$。$\eta=0$ 可直接令 $t$ 趋零。由多项式逼近，有限多个上述读数在两份偏置分布下的连续测试之差也随 $\eta\downarrow0$ 而消失。

## 单标时两臂同时到场的代价

设 $q_j>0$，这里只取 $v=\delta_j/q_j$，$\eta\le1$。令 $N_j$ 为二臂中实际到访 $j$ 的条数，$p_a=\mathbb P_2(N_j=a)$，$p=\mathbb P_1(T_j>0)$。有
$$
     \boxed{\qquad
        |p_1-p|+p_2\lesssim p\sqrt\eta,\qquad
          \frac{\widehat{z_j^4\bar z_i^2\bar z_k^2}}{q_j^2 C_2}
                                       =p_2 .
             \qquad}                                                 \tag{4}
$$
由[钉点耗时 (4)](../reconnect/pin.md#真实时间在钉点的分配)，到访 $l$ 臂时 $T_j/q_j$ 条件律是 $\mathrm{Beta}(l,1)$，未到访时为零。因此 $m_1=p/2,\ m_2=p_1/2+2p_2/3$。用 (1) 在 $a=v$ 读一次，有
$$
        |(p_1-p)/e+(1-2( e-2)/e)p_2|\lesssim p\sqrt\eta ,
$$
其中 $e=\exp(1)$。$1-2(e-2)/e-4/(3e)=(8/3-e)/e\ne0$，故结合均值差可解出第一式。最后一项用[钉点全访 (2)、(3)](../reconnect/pin.md#不读根点的配对)，在 $j$ 钉住方向并把 $i,k$ 四枚实际外腿取同号。每条桥用复二点单位，指定配对两条全访的质量为该钉点矩的一半，除以 $C_2/2$ 即得。特别若二臂的共同到访在其到访总量中有正比例，(4) 已给所需的有标记五次比较。仍可能二臂只由一条到访，且总占时律与单臂近似相同。
