# 严格易面的活动场连续模及零被动场的一致版本

研究推导，待复核。三维三、四分量，取[两块作用](cut.md)，$\gamma\ge\kappa>0$ 在正紧段，$u,h\ge0$ 在固定紧段。加活动正场 $tX$，记体压强的场导数 $M=M(t)$，撤场右导数 $m=\mathcal M$，写
$$
        H=M-m,\qquad \delta=\gamma-\kappa+u,\qquad
        l(t)=\begin{cases}
             \log(2+\log(1/t)),&N=3,\\
             1,&N=4 .
             \end{cases}
$$
对 $0<t\le1/2$，
$$
  \boxed{\begin{aligned}
    H^{7/2}M^2 &\le C l(t)\,\delta^{-1/2}t^{1/6}
                                              &&(\delta>0),\\
    H^{21/4} M^{47/4}&\le C l(t)\,t^{1/6}    &&(h=0).
  \end{aligned}}                                                     \tag{1}
$$
第二行常数包括各向同性边。特别
$$
   0\le M(t)-m\le C
      \begin{cases}
        l(t)^{2/11}\delta^{-1/11} t^{1/33}, &\delta>0,\\
        l(t)^{1/17}t^{1/102}, & h=0.
      \end{cases}                                                    \tag{2}
$$
第一行允许被动实场且不要求活动无序或向右尚有一段无序余量。第二行需撤去被动实场。若同时保持 $h/\delta$ 不小，选择方向的[一阶剖面](../approach/profile.md)就可能阻止联合一致性。

## 在原参数撤场

先取 $\delta>0$。记 $a=|P|^2$，$D_L(t)=E_{L,t}a_0-E_{L,0}a_0$。按[投影方差](cost.md)，允许原图上不截断的 $a$。在 $0\le s<t$ 用两次 Cauchy，
$$
  0\le D_L(t)-D_L(s)
      \le C\delta^{-1/2}(t^{1/3}-s^{1/3})^{1/2}
                                   \sqrt{M_L(t)-M_L(s)}.             \tag{3}
$$
非负性用两块表。固定 $s>0$，场导数有体极限。对 $D_L(s)$ 单独用 (3) 从零积至 $s$ 及 $\sqrt{M_L(s)}\le1$，先令 $L\to\infty$ 再令 $s\to0$，得
$$
        \limsup_L D_L(t)\le C\delta^{-1/2}t^{1/6}\sqrt H .
$$
保留 $H$ 时不能把有限图的 $M_L(0)$ 直接换成体右导数。

用[分散路径 (1)](fan.md)，其中零场全局量 $\limsup b^2\le m^2$ 由[零模割线 (3)](../stream/transfer.md#先在零场积分)得到。三分量取 $k=\lceil C_1\log(2/t)\rceil$ 使指数余量不超过 $t^8$。于是
$$
          H^4 M^2\le C l(t)(\delta^{-1/2}t^{1/6}\sqrt H+t^8).
$$
若 $H<t$，第一行结论已成立，否则末项被吸收。得 (1) 第一行。

## 靠近各向同性边

设 $h=0$，以各向同性 $\gamma$ 作参照，记该处活动场导数为 $M_0(s)$，零场右导数为 $m_0$。保持 $\gamma$，降低 $\kappa$ 或增加 $u$ 时活动磁化不减，故 $m\ge m_0$。这是两块径向格条件和给定表后活动角的正关联，亦可在每个正场先比较再撤场。取
$$
                   s=2t+C_2\delta\sqrt{M/H} .
$$
只需处理 $H>0$。若 $s\le1$，由[强键固定时的比较 (2)](slant.md)及足够大的 $C_2$，
$$
                M_0(s)\ge M\,e^{-C\delta^2/(s^2-t^2)}\ge M-H/2 .
$$
由[各向同性场连续模 (1)](../anisotropy/oblique.md)，
$$
           H M^{20/3}\le C[M_0(s)^{23/3}-m_0^{23/3}]
                        \le C s^{1/3}.                              \tag{4}
$$
若 $s>1$ 则直接有 $H M^{20/3}\le s^{1/3}$。当 $2t$ 为主项时，$H^{21/4}M^{47/4}\le H M^{20/3}$，已足够。另一项为主时
$$
                 H^{7/6} M^{13/2}\le C\delta^{1/3}.
$$
取 $3/2$ 次幂，乘以 (1) 第一行即得第二行。最后用 $H\le M$ 即为 (2)。全程没有假定 $\mathcal D_N$ 连通。
