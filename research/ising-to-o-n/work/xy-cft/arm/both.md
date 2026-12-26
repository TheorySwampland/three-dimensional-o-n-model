# 增长纪录处固定切口前后的首次出盒

**研究推导，待复核。** 三维自由 XY 于 $\beta_\chi$。沿用[前缀换端](pivot.md)的记号和假设，另要求 $R$ 满足[二荷历史 (1)](return.md)。特别，
$$
   R\in2^{\mathcal D},\qquad c_0R\le |a-x|,|b-x|\le C_0 R,\qquad
   b_s/b_R\lesssim(R/s)^p\qquad(1\le s\le R,\ 1<p<3/2).
$$
两端可重合。取普通桥 $\mu_{ab}$，在 $x$ 的一枚时间标记 $v$ 处向两端读，分别到首次距 $x$ 至少 $\lceil hR\rceil$，到达前的时间记作 $S_{v,h}^+,S_{v,h}^-$，各含标记所在停留的一部分。记
$$
   \mathcal P_{ab,x}(F)=
          \frac1{g_R b_R}\int\!\!\int_{\{x_v=x\}} F\,dv\,d\mu_{ab}.
$$
则存在固定 $P,\nu>0$，对 $0<h\le c_0/100$ 和 $0<u\le1$ 有
$$
  \boxed{\qquad
        \mathcal P_{ab,x}
         \{\min(S_{v,h}^+,S_{v,h}^-)\le u\Gamma_R\}
                                 \lesssim h^{-P}u^\nu .
  \qquad}                                                          \tag{1}
$$
也可改为对 $x$ 的所有到达求和，此时每向都计完整当次停留。两式均适用于非负纵场下未归一的横向实路。若 $|a-b|\gtrsim R$，零场下的单位 $g_R b_R$ 可换成命中 $x$ 的质量，由[分离三点](../../embedding/association/harmonic-bridge.md)与[普通桥的一访](../../switch/visit/ordinary.md)。相比[有磁全列的结论](../amplitude/anchor.md)，这里不要求全列极限，保留两个外端距可比的假设。

## 端窗与任意阈值

先取 $R^{-1}\le u\le1$，端点按两枚点权至多 $C R^{-3}$ 的概率窗独立平均，仍支在上述距离范围，所得记 $\mathcal P_x$。取 $s\in2^\mathcal E$，$s\le cR$，$c>0$ 固定充分小。记 $T^\pm$ 为由 $v$ 至相应终端的累计时间表。由[两枚纪录的分数阶占据](../virial/portion.md)有
$$
           \mathcal P_x\{T^\pm(x+Q_s)\le t\Gamma_s\}
                                     \lesssim t^\kappa,\qquad 0<t\le1. \tag{2}
$$
确实，将 $x$ 和两端同时平移 $d\in Q_{\lfloor s/8\rfloor}$，每端的权放大到平移中最大的一个，仍有总质量 $O(1)$。所有平移盒都包含 $D=x+Q_{\lfloor s/8\rfloor}$，对原标记的平均即在 $D$ 中求和除以 $|D|$。一侧在 $D$ 中剩余时间至多 $t\Gamma_s$ 的标记总长至多 $\min(T(D),t\Gamma_s)$，故引式适用，见[单侧累计时间](../virial/latency.md#从单侧累计时间到首达时间)。

只需 $u$ 小。由[后缀密度](../axis/marked.md#纪录上普通二点的双边比较)，对固定充分小的 $\zeta>0$ 可使
$$
                      R u^{1/6}\le s\le R u^\zeta .
$$
于是 $\Gamma_s/\Gamma_R\ge(s/R)^3\ge u^{1/2}$。若 $h\ge100u^\zeta$，按[迟返 (2)](return.md#两个时间方向)，$T^\pm$ 在首次出盒以后的部分满足
$$
             \mathcal P_x[T^{\rm out}_{v,h}(x+Q_s)]
                    \lesssim h^{-P} \Gamma_s u^{\zeta\eta}.
$$
取 $0<\alpha<\min(1/2,\zeta\eta)$。若首达时间至多 $u\Gamma_R$，则同侧累计在 $x+Q_s$ 的时间至多 $u^\alpha\Gamma_s$，或迟返时间至少为其一半。由 (2) 及 Markov，
$$
          \mathcal P_x\{\min(S_{v,h}^+,S_{v,h}^-)\le u\Gamma_R\}
               \lesssim u^{\alpha\kappa}+h^{-P}u^{\zeta\eta-\alpha}
               \lesssim h^{-P}u^{\nu_0}
$$
对某个 $\nu_0>0$ 成立。缩小 $\nu_0$ 到不超过 $\zeta P$ 时，$h<100u^\zeta$ 的情形由总质量即得。

## 从共同前缀取回格点

取 $\lambda>0$ 充分小，$r=\lfloor R u^\lambda\rfloor$。仍取 $u\ge1/R$ 且 $u$ 充分小，故 $r\ge2$。将原首达比例缩到 $h'=\min(h,r/(2R))$ 只放大事件，且现在只读两臂前缀至距 $x$ 为 $r$，不区分两端标签。
按[前缀总变差 (5)](pivot.md#在前缀上移动两端)，可将两端各自独立地在 $Q_r$ 中平均，费用 $O((r/R)^\gamma)$。再放大为固定宽度的端窗，前因子至多 $C(R/r)^6$。由上一节得
$$
        \mathcal P_{ab,x}
         \{\min(S_{v,h}^+,S_{v,h}^-)\le u\Gamma_R\}
            \lesssim u^{\lambda\gamma}
                        +h^{-P} u^{\nu_0-\lambda(P+6)} .
$$
故 $\lambda<\nu_0/(P+6)$ 时得到所需正幂 $\nu_1$。

最后，[所有到达的二次矩](../amplitude/anchor.md#所有到达)只用单点处有界的度和耦合，以及这里也有的
$H_{ab}(x)\lesssim g_R b_R$。每次到达至多给两侧各 $u\Gamma_R$ 的短标记，故 $u<1/R$ 时将 $u=1/R$ 的界与 $C u R^3$ 取小即有 $C h^{-P}u^{\nu_1/(3+\nu_1)}$。给定步列与其余时间，设 $m$ 是 $x$ 的到达数，每次停留长度小于 $\epsilon$ 的概率至多 $C m\epsilon$，由同一有界耦合的单纯形比较。若整次停留计入仍有一侧过短，则该停留的全部标记满足 (1)。因此到达计数版本的右侧至多
$C(\epsilon+h^{-P}u^\nu/\epsilon)$，取 $\epsilon=u^{\nu/2}$ 即得。非负纵场由真实实路逐项撤场给出。
