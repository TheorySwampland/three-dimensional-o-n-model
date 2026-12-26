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

## 从二臂中先读有标记的那一臂

在 $\mathbb P_2$ 上按总占时 $X_v/m_2$ 偏置，再以两条臂各自的占时比例选一条先读，记为 $P$。置
$$
        b=q-T(P),\qquad F'=C_1(b),\qquad K'=C_2(b),\qquad
           e_* = \frac{d_3(v)}{F^5 d_2(v)},\qquad
           \tau=m_2/m_1 .
$$
这份先读的概率律记为 $\nu$。若 $e_*\le1$ 则
$$
  \boxed{\begin{aligned}
       e_*&\ge \frac9{256}\tau^3\,\frac{C_2^3}{F^8},\\
       \mathbb E_\nu \frac{\sqrt{K'}}{F'}
          &\le \frac43\sqrt{\frac{e_*}{\tau}}\,\frac{F^3}{\sqrt{C_2}}
                 \le\frac43\sqrt{\frac{e_*}{\tau}}\, F,\\
       \mathbb E_\nu \frac1{F'}&=\frac4\tau\frac F{C_2},
       \qquad
       \mathbb E_\nu (F')^3\le\frac49 e_* F^5 .
  \end{aligned}}                                                    \tag{5}
$$
特别，若有标记五次比较亏一幂，则 $C_2$ 必须比 $F^{8/3}$ 还小一个幂。先读有标记臂以后，二荷平方根除以一荷的比值也须比原来的一荷小一个幂。原来该比值至少为 $F$。若 $v=\delta_j$，按一枚时间标记把 $P$ 切开，$\nu$ 正是三角形 $ij,jk,ki$ 共表按质量归一后，先读前两条指定边的分布。

确实记 $d\mu$ 为未归一 $i\to k$ 角桥。保留各条臂编号，由同表密度及臂的对称性，
$$
         d_n(v)=n^2\int X_v(P) C_{n-1}(q-T(P))\,d\mu(P),
                \qquad
         d\nu(P)=\frac{4 X_v(P)F'}{d_2(v)}\,d\mu(P) .
$$
在该单桥上，$F'>0$ 几乎处处，因停留后所有原正半径仍正。于是
$$
               \mathbb E_\nu\frac{K'}{F'}=\frac{4d_3(v)}{9d_2(v)},
            \qquad
               \mathbb E_\nu\frac1{F'}=\frac{4d_1(v)}{d_2(v)}.
$$
用 Cauchy 处理两项的平方根乘积得 (5) 第二行。用 $K'\ge(F')^4$ 得末行，再用 $x\mapsto x^{-3}$ 的凸性得首行。以上推导没有使用额外的删后单调性。

相应地，只需在上述三角形上对某个固定 $0<\delta<1$ 证明
$$
              \nu\{\sqrt{K'}/F'\ge R^{-\delta}F\}
                                              \ge R^{-\delta}
$$
就有 $e_*\gtrsim R^{-4\delta}$。若对任意固定 $\delta>0$ 及充分大的 $R$ 成立，就满足[三臂条件 (1)](ratio.md#加入一条平行臂)。现有推导没有得到这种低尾排除。

## 在标记点闭合后再扣量

还可以从另一方向读下降量。令
$$
     d\omega(P)=\frac1{d_1(v)}
                \sum_j v_j\,[F-F(b)]\,d\mu^q_{jj}(P),
                      \qquad b=q-T(P).
$$
这是按一荷下降偏置的根闭迹概率。其下仍以 $F',K'$ 记删后读数，则
$$
   \boxed{\qquad
       \mathbb E_\omega
           \left|\frac{1-K'/C_2}{1-F'/F}-1\right|^2
                  \le \eta\tau .
         \qquad}                                                    \tag{6}
$$
只在分母正处定义。由 (1) 证明中的逐份平方差，约去一份 $F-F'$ 后对闭迹积分即可，右侧为 $d_3(v)/(C_2^2 d_1(v))$。同样，由 $C_3\ge F C_2^2$ 得
$$
     \mathbb E_\omega
                  \frac{1-C_3(b)/C_3}{1-F'/F}
                    \le \frac{F d_3(v)}{C_3 d_1(v)}\le\eta\tau .
$$
这里根闭迹是从 $j$ 回到 $j$ 的整条路，(5) 是从 $i$ 经过 $j$ 到 $k$ 的开路。不能直接把两份删后比值相等来使用。
