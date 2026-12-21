# 由磁窗四阶亏损决定试验次数

**研究稿，待复核。** 三维最近邻临界自由 XY，假设 W。使用[两端读数的相对换根](concentration.md)和[固定次数的真实根试验](../thin/trial.md)中的记号。下面使试验次数随四阶亏损的精度增长。只在很短的指标区间内计算一个试验，因而不需要对[任意尺度的逐层下界](../hole/split.md)做定量化。应用见[超对数幂的容量修正](cost.md)。

## 参数与结论

固定光滑非负函数 $\psi$，在 $[-6,6]^3$ 上至少为一，支于 $[-8,8]^3$。以全格自由态归一，置
$$
 M_s=\frac{\sum_x\psi(x/s)z_x}
             {\langle|\sum_x\psi(x/s)z_x|^2\rangle^{1/2}},
 \qquad \Delta_s=1-\tfrac12\langle|M_s|^4\rangle .
$$
W 给 $\Delta_s\to0$，参见[磁场的 Wick 判据](../../os/gaussian.md)。令 $L$ 为大整数，
$$
 T_L=\min\left\{\log L,\,
      -\log\max_{\sqrt L/2\le j\le L/8,\ j\in\mathbb N}\Delta_{2^j}\right\},
 \qquad m=\lfloor T_L^{1/100}\rfloor .
$$
以 $-\log0=+\infty$ 约定零亏损。$T_L,m\to\infty$，不预设速度。

设 $n\asymp 2^L$，固定比较常数。取 $a=ne_1$，$b=-ne_1$，$B=g(2n)\ge\kappa A_n$。用 $\{x_1=0\}$ 作镜面，对一份真空折叠在 $a$ 处按触面份额偏置、再按单纯形权选迹及接合，记为 $\mathbb P_*$。取 $m$ 个二进半径 $r_i$，要求
$$
 \begin{gathered}
       2^{\sqrt L}\le r_1,\qquad r_m\le 2^{L/32},\qquad
       r_{i+1}/r_i\ge \exp(m^{20}),\qquad
                          r_m/r_1\le 2^{m^{24}},\\
       g(r_i)\ge\kappa A_{r_i},\qquad
       X_s/X_{r_i}\le C_0(s/r_i)^\rho\quad(1\le s\le r_i),\qquad
                    g(2r_i)\le 2^{-13/10}g(r_i).                  \tag{1}
 \end{gathered}
$$
$\kappa,\rho,C_0>0$ 固定。$X_s=\sum_{|x|_\infty\le s}G(x)$，$A_s=X_s/s^3$。$0\le f\le1$ 是[切开根后的对称旧读数](../hole/insertion.md#记号和极限次序)，读区半径 $H\le r_1^{1/64}$。将两根臂分别截到首次距根 $\lceil r_m^8\rceil$，在 $a+\{x:r_i/2\le |x|_\infty\le3r_i\}$ 中的两臂前缀接合份额之和记为 $D_i^*$。先固定几何取自由盒穷竭。

存在与 $L,m$ 无关的 $\theta,\xi,c,\nu>0$，使 $L$ 充分大时
$$
 \boxed{\qquad
   \mathbb E_*[f\,;\ \#\{i:D_i^*\ge\theta X_{r_i}\}<\xi m]
       \le e^{-c T_L^\nu}\mathbb E_*f + e^{-(\log L)^2}.
 \qquad}                                                          \tag{2}
$$
指数 $\nu$ 可取小于 $1/100$。本页只处理这一组试验，不将 (1) 的倍率上限用于两个相继试验之间。还可将 $T_L$ 换为任意趋于无穷的较小量，在试验次数和结论中同时替换。若去掉倍率上限而再拉大下限，见[分隔版本](split.md)。

## 磁矩的误差

令 $p=\mathbb E_* f$，只需考虑 $p\ge e^{-(\log L)^2}$。在第 $i$ 层分别于 $a-2r_i e_1+Q_{h r_i}$ 和 $a-r_i e_1+Q_{h r_i}$ 两盒独立均匀抽点 $x_i,y_i$，$h$ 固定充分小。沿用[逐层配对](transfer.md)的 $u_i,v_i,w_i$ 与表中的 $t_i$，$\sigma$ 从正号起。以 $I$ 表非空层集合，$U$ 为根及近侧全部标签，$P=U-U'$。横线表示各探针的独立平均。令 $F_f(U)$ 是原试验的带旧读数未归一质量。首先有
$$
 \left|
     \frac{\overline{F_f(U)}}{pB\prod_{i\in I} A_{r_i}^2}
      -\prod_{i\in I}\frac{\overline{t_i^2}}{A_{r_i}^2}
 \right|\le e^{-m^{15}} .                                           \tag{3}
$$

具体地，$r_m\le n^{1/30}$，$r_1\ge \exp((\log n)^{1/4})$。对于任意至多 $m^4$ 枚近侧探针、各旧前缀净荷不为零的情形，[相对换根 (1)](concentration.md)给
$$
          |F_f(U)-p\,C(P)|\le p e^{-m^{40}}\mathcal L(P),            \tag{4}
$$
其中 $\mathcal L(P)$ 为所引文中的 $L(P)$，保留同盒近对因子。事实上 $C(P)/\mathcal L(P)\le (C m)^{C m^4}$，直接数全部 Wick 配对即可。$(\log r_1)^{-\gamma}\le C L^{-\gamma/2}$，且 $\log L\ge m^{100}$，所以相对项达到了 (4) 的精度。加性项除以 $p$ 后也够用，因 $(\log r_1)^\gamma\ge c L^{\gamma/2}$。这里 $\gamma$ 来自换根估计。

对表中每层一对的情形，$C(P)$ 的上界由[逐层首项 (1)](transfer.md)，误差在 (3) 的单位下至多 $C^m m e^{-m^{20}}$。下界按[单边平方化](../hole/insertion.md#由-wick-分解计算的量)，在近侧另加远端 $-\sigma_{\rm end} b$，以 $W(U;b)$ 表这个矩的 Wick 配对和。取反射 Cauchy–Schwarz，
$$
 C(P)\ge |C(U-\sigma_{\rm end}b)|^2/B.
$$
单侧 $W(U;b)$ 在 $B\prod_{i\in I} A_{r_i}$ 的单位下与 $B\prod_{i\in I}t_i$ 的误差至多 $C^m m e^{-m^{20}}$。上界同 (1)，下界只把[单跨口计算 (2)](transfer.md#只在多跨间隙付额外常数)中各步和末端的相对差分改取反方向。单侧归一化值也至多 $C^m$。

给出单侧 Wick 亏损的定量界。令 $r=r_1$，$s=r_m$，$k=|I|$。对近侧所有标签同时在 $Q_r$ 内均匀平移。整体翻号若有必要，则是一枚负远端和 $k+1$ 正、$k$ 负近端。所用 $M_s$ 平移到 $a$ 为中心，每一枚可能近端上的系数至少为 $c s^{-3}/\sqrt{A_s}$，而 $\langle M_s\bar z_b\rangle$ 至多为 $CB/\sqrt{A_s}$。后一估计用[二点相对移动](../../large-charge/relativegradient.md)及 $s\le n^{1/30}$。由[同号单外腿下界 (1)](../../large-charge/uniformtilt.md)，以磁窗系数求和的非负 Wick 亏损至多
$$
              C(k+1)!\left(k\sqrt{\Delta_s}+k^2\Delta_s\right)
                                              B/\sqrt{A_s}.
$$
平移后的有序标签可恢复平移量及全部原探针。其平均概率质量逐项至多 $C^m r^{-3(2k+1)}$。由 $A_s\le C A_{r_i}$，在 $B\prod A_{r_i}$ 的单位下，总误差至多
$$
            (Cm)^{Cm}(s/r)^{3(2k+1)} e^{-T_L/2}
                                     \le e^{-T_L/3}.                \tag{5}
$$
若 $I$ 留空，根的单侧式本来就没有误差。撤去共同平移等价于移动远端，可用[反射移端](../hole/insertion.md#由-wick-分解计算的量)。近端反射范数至多 $C^m\sqrt B\prod A_{r_i}$，远端移位差反射范数至多 $C\sqrt{B(r/n)}(1+\log n)$，由相对差分得出。配对和的移动按每项唯一的远端腿估计。故 (5) 在放大常数后仍给 $e^{-T_L/4}$ 的误差。这里 $m^{25}=o(T_L)$ 是限制单次试验所在指标区间长度的原因。平方化只多付 $C^m$，合并得到 (3)。

## 配对几何的误差

说明使用[跨壳计数](../hole/carrier.md)时各常数如何随 $m$ 变化。以下按照该文的 $\nu_T$ 归一，其中 $T$ 表转移层集合，和 $T_L$ 无关。每一条保留的闭迹有开始及结束两个标记，最后一条触面迹只有一个标记。其它层上插入的成对标记都在当前迹上。$\nu_\varnothing$ 是带 $f/p$ 的真实根律。

* 对 $O(m^3)$ 枚标签，所有粗配对、符号选择以及标记次序的总数均至多 $\exp(Cm^3\log m)$。每层标签只需在同一盒内同号，或另保留下述分格因子。只要各前缀净荷绝对值至少一，按 $pB\prod_i A_{r_i}^{k_i}$ 归一的上界至多 $\exp(m^5)$。这里 $k_i$ 是该层的近侧标签数。若有某前缀净荷绝对值至少二，多付 $e^{-m^{20}/2}$，包括最后跨镜面的一隙，因 $B/A_{r_m}\lesssim r_m/n$。这用[前缀计数 (4)–(5)](../hole/insertion.md#每个前缀的净荷)及 (4)。对一盒另有偶数 $q$ 枚标记且该盒原来至多一枚的情形，按两两间距至少 $l$ 另乘 $C^q(r_i/l)^{(3-\rho)q}$，因为两侧合计至多 $q$ 个近对。允许许多层同时使用这一因子。

* 在任一 $\nu_T$ 下，[额外质量](../hole/carrier.md#额外质量的矩) $M_i$（单迹最大值）、$P_i^z$（额外触面迹和）及 $J_{ij}^{zw}$（额外跨层同迹和）直到 $m^2$ 阶的各次矩均至多 $e^{m^6}$。具体地，$M_i$ 取较大的偶数阶 $q\le 2m^2+O_\rho(1)$，在相应单迹上再放 $q$ 枚，按[同时分格](inversion.md#任意壳数的高矩)取分格基数 $\lceil(Cq)^{10+10/\rho}\rceil$。要与既有的至多一枚标记分离时同样有效，因每点至多排除 $27$ 格。每层所需常数 $(Cq)^{Cq}$。$P_i^z,J_{ij}^{zw}$ 的互异轨迹项按原计数在额外的内标记处取正号、外标记处取负号，同时调整旧转移层使同盒同号，中间一隙的净荷绝对值至少二，因而多付上项的小因子。重复轨迹项按该文的 $\binom q2\max z_\lambda\,Z^{q-1}$ 界及 Young 吸收，常数至多 $(Cq)^{Cq}$。特别两种额外和的一阶矩至多 $e^{-m^{19}}$。

* 在已选迹上放一枚超出其当前区间的标记时，按[时间区间外的标记](../hole/carrier.md#时间区间外的标记和弧上的逆序)移动一次转移标记，使中间一隙有两条带奇数标记的迹，取同号，得到前缀净荷绝对值二。还原原标记只需一次 Cauchy–Schwarz 及分格矩。沿弧上的一处逆序同样只需两枚标记，令次序靠前、层号较大的一枚取负，较内的一枚取正，中间的净荷绝对值为二。第一条迹的起点始终保留根。两类一阶误差均至多 $e^{-m^{18}}$。

* 对一项被丢弃的几何类型，只取第一个上述例外为小因子 $Z$。其余至多 $2m$ 枚标记按原文用 $M_i,P_i^z,J_{ij}^{zw}$ 的乘积 $H$ 放大。未选闭迹若只有同层一对，先抵消两种符号，避免对这种项用高矩。没有例外而只有多跨口的类型，直接使用第一项。对带例外者用
$$
             \int ZH\le\left(\int Z\right)^{1/2}
                              \left(\int Z H^2\right)^{1/2}.
$$
第二个积分用至多 $O(m)$ 个因子的一次 Hölder，上面的 $m^2$ 阶范围足够，代价至多 $\exp(m^8)$。若 $Z$ 是指定两枚标记的有序积分，使用 $Z\le M_i M_j$ 控制第二个积分。全部划分、符号及次序数至多 $\exp(Cm\log m)$。因此[转移层符号和 (4)](../hole/trial.md#转移层的符号和)的总绝对误差可取 $e^{-m^{12}}$，对从 $\nu_T$ 重新插入后多出的逆序也成立。这里没有每丢弃一枚标记就把小阶开一次平方根。

## 真迹的低尾

令 $Y_{i,T}$ 是第 $i$ 层两枚标记在当前迹上的顺序差，沿用[固定次数低尾](../thin/trial.md#两种极限中的同一符号和)的 $P_m(t)$、$N_i$ 及两小盒。由 (3) 及上节，$0\le t\le1$ 时有
$$
 \begin{aligned}
 P_m(t)&=\prod_i(1-t d_i)+O(e^{-m^{10}}),\\
 P_m(t)&=\sum_T(4t)^{|T|}\int\prod_{i\notin T}(1-4tY_{i,T})\,d\nu_T
                                              +O(e^{-m^{10}}).
 \end{aligned}
$$
这里 $d_i$ 为 $[(w_i+u_i)^2-(w_i+v_i)^2-(u_i+v_i)^2]/A_{r_i}^2$ 的位置平均。由 (1) 及[单层正差](../hole/trial.md#净荷在正负一间变动)，固定 $h$ 充分小，有 $0<c_1\le d_i\le C_1$。

还须在取正部的步骤中保留**每层常数**。对固定充分大偶数 $p_0$ 使 $p_0\rho\ge6$，及任意 $p_0\le q\le 3m$ 的偶数，得到
$$
 \begin{aligned}
    \int\prod_{i\in I}N_i^q\,d\nu_\varnothing
         &\le(Cq)^{Cq|I|}+e^{-m^9},\\
    \int |Y_{j,T}|^q\prod_{i\in I}|Y_{i,T}|\,d\nu_T
         &\le (Cq)^{Cq} C^{|I|+|T|}+e^{-m^9}.
 \end{aligned}
$$
第二式的 $j,I,T$ 两两无交。确实，按[特殊层的高矩 (4)](../thin/trial.md#特殊层和多层的矩)取交替符号。在全部单跨的配对中，每个近侧有 $k$ 枚标记的层在两侧最多支付 $((k+1)!)^2$，符号选择也按该层的枚数计。空层无代价。分格只在特殊层进行，代价每个特殊层 $(Cq)^{Cq}$。全部多跨及读数误差均先用上一节的粗界再分格，故保留 $e^{-m^9}$ 足够。

沿用[取正部和大层截断](../thin/trial.md#负因子的代价与大层的截断)，令 $t=m^{-1+\gamma_0}$，$q$ 为紧随 $m^{\gamma_0}$ 的偶数，$\gamma_0>0$ 固定充分小。负部误差至多
$$
       (Cq)^{Cq}m t^q(1+Ct)^m+O(e^{-m^8}).
$$
各层 $N_i$ 超过 $m^{1/(2p_0)}$ 的概率之和至多 $(Cq)^{Cq}m^{1-q/(2p_0)}+O(e^{-m^8})$。取 $\gamma_0$ 使两者均至多 $e^{-c m^{\gamma_0}\log m}$。其余计算只用上述两行矩，得除 $O(e^{-c' m^{\gamma_0}})$ 的概率外，
$$
             \sum_i N_i^{p_0}\le C_2 m,\qquad
             \sum_i N_i^2\ge c_2 m .
$$
例如后一式由保留 $T=\varnothing$ 的正部乘积、在截断后用 $\prod(1-4tY_{i,\varnothing})\ge\exp(-8t\sum N_i^2)$ 得到。再用 Hölder，至少固定正比例的 $N_i$ 超过固定正门槛。两盒体积与 $r_i^3$ 有固定下比较，故相应整壳的根迹份额超过 $\theta X_{r_i}$。

换为两条根前缀的误差由[首次截断](../hole/trial.md#选择试验次数)至多 $C m r_m^3(r_m^8)^2 A_{\lceil r_m^8\rceil}^2/p$，由 $A_s\lesssim s^{-1.32}$ 和 $p$ 的下界至多 $e^{-c\sqrt L}$。取 $\nu=\gamma_0/100$，缩小常数后即得 (2)。
