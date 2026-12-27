# 不动场处的双切自由环及真实尺度的传播

**原格条件推导，待复核。** 取三维最近邻零场自由 XY 的一个伸缩不动磁聚点 $P$。用[该点处的内洞界](outer.md)、[外盒反向比较](../entropy/iterate.md)及[两套配分比](../stress/common.md#两个配分比)。结论只需排除[双切自由环的共同事件](../mask/wire.md#结论)。以共同事件为前提的证伪路径可用[正壁短室](../mask/bridge.md)和[正侧壁的外室延长](../twoleg/rectangle.md)。以下不把原格序列已经收敛到一个场作为条件。

## 固定比例的双切反向

令 $Y_n$ 表格长 $n$ 时的方差归一磁场，$p$ 表全格自由态。取足够大的固定整数 $K\ge128$，使 $K>4D$，$D$ 为[内洞界 (1)](outer.md#结论)的倍率。用最大模格盒，置
$$
       I=Q_{\lfloor n/K\rfloor},\quad
       S=\partial Q_{\lfloor n/2\rfloor},\quad
       V=\partial Q_n,\quad
       A=Q_n\setminus Q_{\lfloor n/2\rfloor-1}.
$$
记 $q,\pi,Q$ 分别为仅切 $I$、仅切 $Q_{4n}$ 及两者都切后的自由律。在涉及 $S,V,A$ 的式子中只看所需分量。检验条件为沿 $Y_n\to P$ 没有子列和关于全体内部同时旋转不变的两事件 $E_n=E_n(S),F_n=F_n(V)$，使
$$
       \liminf_n Q(E_n)(1-Q(E_n))>0,\qquad
                            Q(E_n\triangle F_n)\to0 .              \tag{*}
$$
只需在下面两份比值的共同下水平检验。

则在任一 $Y_n\to P$ 的序列上，对任意 $A$ 上的有界私有测试 $0\le f_n\le1$ 有
$$
       \boxed{\qquad
          p(f_n)\le C Q(f_n),\qquad
          p(f_n)\longrightarrow0
                      \ \Longrightarrow\ Q(f_n)\longrightarrow0 .
                    \qquad}                                       \tag{1}
$$
在 $A$ 上置 $\alpha=dp_S/dq_S,\ \gamma=dp_V/d\pi_V$。给定 $S$ 后切内盒不变更外部核，给定 $V$ 后切外盒不变更内部核。用[双切配分比 (4)](../smoothing/collar.md#两次拆边的同点相乘)，
$$
       d\pi=\chi\alpha\,dQ,\qquad dq=\chi\gamma\,dQ,\qquad
       dp=\chi\alpha\gamma\,dQ,\qquad
                 1\le\chi\le C,\quad0<\alpha,\gamma\le C.
$$
这里 $\alpha,\gamma$ 可选内部旋转不变的版本。取 $Q$ 下两比值的任一联合极限 $\alpha_*,\gamma_*$。$r=\lfloor n/K\rfloor+1$ 时 [固定倍率的尺度变换](../column/choice.md)给 $Y_r\to P$，因 $P$ 不动。$S$ 在 $Q_{\lfloor Dr\rfloor}$ 外，故 $\lim_{\epsilon\downarrow0}\limsup q(\alpha\le\epsilon)=0$，用[单列内洞 (2)](outer.md#结论)及 $p(\alpha\le\epsilon)\le\epsilon$ 即可。外盒 (1) 同样给 $\lim_{\epsilon\downarrow0}\limsup\pi(\gamma\le\epsilon)=0$。因而
$$
                   \{\alpha_*=0\}=\{\gamma_*=0\}\quad Q_*
                      \text{ 几乎处处}.
$$
例如 $Q(\alpha\le\epsilon,\gamma>\delta)\le q(\alpha\le\epsilon)/\delta$，再取连续阈值。且 $E_{Q_*}[\alpha_*\gamma_*]\ge1/C$。若共同零集有正质量，在原列取充分慢地趋于零的共同连续阈值，两份下水平事件即给 (*)。故极限乘积几乎处处正。对 $\{\alpha\gamma>\epsilon\}$ 用 $p$ 控制 $Q$，再送 $\epsilon$ 趋零，得 (1)。

## 单步截尾

固定整数 $B\ge 16 K$。对任意 $\epsilon>0$，有 $P$ 的一个邻域、有限 $M$ 和格长门槛 $r_0$，使对 $r\ge r_0$，$n=Br$，$Y_n$ 在该邻域，有以下估计。$G\ge0$ 只读 $Q_r$，且 $E^{\rm free}_{Q_{4r}} G\le1$。取
$$
        W(s_V)=E_p[G\mid s_V].
$$
则
$$
     \boxed{\qquad
          E^{\rm free}_{Q_{4n}} (W-M)_+\le\epsilon .
                     \qquad}                                       \tag{2}
$$
$W$ 对任何保留 $Q_n$ 内部的母图都是同一个函数。不要求 $G$ 有超一次矩。

确实，在 $\pi$ 中同时切 $Q_{4r}$ 及 $I$。因 $\lfloor n/K\rfloor\ge16r$，对 $Q_r$ 和 $V$ 两组真角使用[删边上盖 (9)](../../ising-ii/annulus/twist.md#任意记录与删边集合)，只用固定比例分片和全尺度柱曲率，有
$$
           E_\pi[W\mathbf1_E]=E_\pi[G\mathbf1_E]\le C Q(E)
                   \quad(E\in\sigma(s_V)).
$$
同样 $E_p W\le C$。若 (2) 失败可取趋于 $P$ 的反例列及 $M\to\infty$。则 $p(W>M)\to0$，由 (1) 得 $Q(W>M)\to0$，矛盾。这里是标准的序列取邻域，允许把磁场律空间固定为一份可数测试度量。

## 任意空间幂

给 $a>0$，取 $\epsilon=B^{-a}$，选 (2) 的邻域、门槛。设 $r\ge r_0$，$L\ge r$，在 $s_j=B^j r\le L,\ j\ge1$ 各处均有 $Y_{s_j}$ 在邻域内。令 $p'$ 为全格自由态或包含 $Q_{4L}$ 的任意完整内盒自由图。对任意非负 $Q_r$ 内读数 $G$ 及 $Q_L$ 外的 $0\le H\le1$，
$$
 \boxed{\quad
       E_{p'}[G H]\le
       C_a E^{\rm free}_{Q_{4r}}G
                    \big[P'(H)+(r/L)^a\big].
       \quad}                                                       \tag{3}
$$
其中 $P'(H)$ 表 $E_{p'} H$。只需给定每端真实角后各自还有独立私有实验。

按 $E^{\rm free}_{Q_{4r}}G=1$ 归一化。以 $G_0=G$，按层取
$$
          W_j=E_p[G_{j-1}\mid s_{\partial Q_{s_j}}],
           \qquad G_j=\epsilon^{-1}(W_j-M)_+ .
$$
每步由 (2) 得 $E^{\rm free}_{Q_{4s_j}}G_j\le1$。逐步用 $W_j\le M+\epsilon G_j$，只在余项上重复。若最后一步为 $t$，则
$$
       E_{p'}[GH]\le
           M \sum_{j=0}^{t-1}\epsilon^j E_{p'}H+
                   \epsilon^t E_{p'}[G_t H].
$$
末项中的 $E_{p'}G_t\le C$，只需在 $Q_{4s_t}$ 一次正向切盒。$\epsilon^t\le B^a(r/L)^a$，包括 $t=0$，这给 (3)。这里大截断 $M$ 的费用是一次的，未按起止半径的比反复乘入。

## 用在实际报告链

用[逐层乘积](../sampling/visit.md#结论)及[延长所计层数](../sampling/predict.md#乘积中保留每个半径所覆盖的层数)的记号。在 (*) 的排除条件下，取任意固定 $s_*>0$，收小实际访问邻域并把起始格长门槛及 $N$ 增大，就有
$$
           E\prod_{j\in J}h_j(Y^j)
        \le b^{-s_* |\bigcup_{j\in J}[j,j+t_j]|},\qquad
               0\le t_j\le C_b\log(2+n_j).                         \tag{4}
$$
整个集合只须处在同一次实际访问中。$h_j$ 及其近似仍只要求[该文 (1)](../sampling/visit.md#结论)。允许窗口的外端超过本次访问的最后物理半径。因而[按半径选权的预测 (1)–(3)](../sampling/predict.md#结论)可用任意固定 $\sigma>1,p>1$，只要在选 $b$ 以前给好这两数。这里只把局部上盖用于实际访问，不主张各不同访问上有同一解析步算子。

只须加强[互离区间的 (7)](../sampling/visit.md#互离时的实际积)。取该文的 $L=1$。第 $j$ 份见证事件 $A$ 用到的物理资料在
$$
                Q_{C_1 u R_j}\setminus Q_{2R_j},\qquad
                R_j=b^jR_0,\quad \Pr_p(A)\le C e^{-c u}
$$
其中 $u$ 为该份见证的字母半径。配给的区间左长 $w=\lfloor u^\beta\rfloor$，$\beta>0$ 取到小于[外盒反向 (1)](../entropy/iterate.md)中的幂，右长 $v=\lceil\log_b(C_2u)\rceil+2$ 再扩大到至少 $t_j$。
给每份见证配外盒半宽 $4l_j$，$l_j=\lceil C_1 u R_j\rceil$，相应自由律记作 $\pi_j$。则 $\pi_j(A)\le C\exp(-c' u^{\beta'})$，$\beta'>\beta$，因为事件只用整只内盒的角和当地私有数。将互离区间按层号递增排列，取最后一份 $j$ 以前的紧邻一份 $i$。增大 $C_2$ 即可保证 $l_i\le R_j b^{-w}$。令 $G$ 为截至 $i$ 的所有见证指标乘积，$H=\mathbf1_A$ 为本份。由互离的原格支撑，当地私有历史可分别积分。对 $p'=\pi_j$ 或全格，在 (3) 用 $r=l_i,L=R_j$，有
$$
      E_{p'}[G H]\le
          C_a E_{\pi_i}G \big[ C e^{-c'u^{\beta'}}+b^{-a w}\big].
$$
两目标半径间的格长都在访问内。确实 $R_i\le l_i<R_j$，在 $R_i,\ldots,R_j$ 的各个整档取足够小的一份共同邻域，由[固定紧段上的倍率变换](../column/choice.md)和 $P$ 不动性，即覆盖任意 $[1,b]$ 中间倍率。$j$ 之后的尺度未作要求。每次只需对 $l_i$ 到 $R_j$ 这一段用 (3)。最早一份直接用自由盒的稀有界，不需要在重启之前使用 (3)。

取 $a>s_1>s_*$ 并增大 $N$，逐项付 $b^{-s_1 w}$，这就是所需的互离区间界。随后[右长的取舍](../sampling/predict.md#乘积中保留每个半径所覆盖的层数)及二项和的证明原样给出 (4)。若另给一份初始权，只须把它在上述迭代中当作最早一份，用其足够大自由参考盒的均值。只使用该权以后的、不进入其物理支撑半径或起始访问以前的左段长度。
