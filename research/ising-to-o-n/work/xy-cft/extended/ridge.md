# 只留实际读到的祖先块的薄壁

**研究推导，待复核。** 本页把[稀疏格面](grating.md)的半宽、祖先深度和矩阶一并扩大。保留[两份实际链 (1)](lot.md)的 $a\ge4,d,L=\log(e/d),\lambda,1<p<\infty$。取 $p_0=\min(p,2)$，$p'=p/(p-1)$。窗口需覆盖 $|j|\le C L$ 内实际用到的层。通道是[严格内支的固定更新](../analytic/gain.md#设置和结论)，步倍率 $b$ 已固定充分大。

## 参数及精度

在一枚母字母内，通道只读 $J\subset J_b$ 的子字母。可用任一固定的上盖，令
$$
       D=\log_b |J|\le3,\qquad
             q=3-h_1>2 ,
$$
其中 $b^{-q}$ 是改变一个子字母时母概率的总变差上盖，如[标记的末步](faint.md#一次局部改变的指数余量)。总可用 $D=3$ 代算以下各式。实际严格内支留出固定空白时，可取 $D<3$。

要求 $q>D/p$，并取
$$
      0<\theta<\frac{q-D/p}{q-D/p+3/p_0},\qquad 0<\omega<1 .
$$
固定 $c_0>0$。有固定 $B_0>0,c_*>0,\zeta>0$，若
$$
      N\to\infty,\quad N\le C L,\qquad
      (2+N)^{B_0}\le H=b^k\le e^{c_* N},
      \quad r=\lfloor H^\theta\rfloor,\quad w=\lfloor r^\omega\rfloor ,
$$
则下式成立。$\lambda$ 可在固定小区间内取。给定第零层非负测试 $f$，支于 $B_N$，有
$$
            E_{\mu_0} f^{p'}\le1,\qquad
                            E_{\mu_0} f\le e^{-c_0 N}.
$$
以第 $-k$ 层的字母 $A$ 取 $\Phi(A)=E[f\mid A]$，按共同通道给出。将这一层分成边长 $r$ 的格盒，任意固定平移。只标出其中与实际祖先相碰的格盒，称为活动盒。祖先可以用 $J$ 一层层递推全部列出。对每座活动盒只保留内沿厚度 $w$ 的区域，合并称为 $S$。记 $\mu=\mu_{-k}$。则
$$
   \boxed{\qquad
     |E_{\mu_0}[g_{0,B_N} f]-E_\mu[g_S\,\Phi]|
                                      \le C d H^{-\zeta}.
          \qquad}                                                   \tag{1}
$$
半宽峰上取[指数门槛](escape.md#不损半宽因子的读法)的任一非负符号部分，$p=2$ 或在所给参数内的其它实矩都允许。这里无需 $d$ 与 $N$ 之间的反向上盖。$f$ 由正底自动有 $\|f\|_\infty\le e^{C(1+N)^3}$。两条律各自使用时 $f,\Phi$ 的矩、一阶至多多付常数二。

## 活动盒及整块的振幅

活动盒数目 $m$ 至多
$$
                 C(1+N)^3 (H/r)^D .
$$
在 $b^{\lfloor\log_b r\rfloor}$ 那一层，一个实际祖先子树支在一座边长不超过 $r$ 的盒里，故只碰固定数目的网格盒。向上数子树即可。反过来，改变一整只活动盒内的所有字母，只碰到固定数目的边长 $b^{\lceil\log_b r\rceil}$ 的祖先。每一棵这样的子树在该处只给一枚字母。由此改变引发的末端总变差至多 $C(r/H)^q$，只须逐枚改变这些母字母到各自终端的分布，每次沿唯一的通路传递。给定 $A$ 后各终端字母互相独立且有共同正底。因此对任一这样的改动，
$$
              |\Phi(A')-\Phi(A)|\le C(r/H)^q\Phi(A) .              \tag{2}
$$
此处未把整块逐个细位改动再对 $r^3$ 个位置相加。

## 局部标签费用

选固定 $\epsilon>0$ 充分小，再取 $h=\lceil H^\delta\rceil$，其中 $0<\delta<\theta\omega/2$ 足够小。选 $B_0$ 足够大使 $h\gg N^3$，也足以把下文所有固定次 $1+N$ 吸收进 $H^\epsilon$。设 $D_k=d e^{\lambda k}$。对各活动盒的内部 $U_i$、相邻保留环 $S_i$，各只用本盒宽度 $w/2$ 的环，沿[小盒比较 (4)](grating.md#小盒及本地比较)。以下说明该处的改动。分界改取 $d=e^{-c_3 h}$，$c_3>0$ 足够小。两种情形中全资料 $\Lambda$ 只取所有活动盒的并，故 $E_\mu[g_\Lambda\Phi]=E_{\mu_0}[g_{0,B_N}f]$。每个内部仍为一只完整环包围。

若 $d\ge e^{-c_3 h}$，则
$$
 \begin{gathered}
       D_i=\|\mathcal L_P(U_i\mid S_i)-\mathcal L_Q(U_i\mid S_i)\|_{\rm TV},
       \\
   |E_\mu[(g_\Lambda-g_S)\Phi]|
          \le C(r/H)^q \sum_i E_\mu[D_i\Phi]+O(d e^{-c_4 h}),\\
                   \|D_i\|_{p,\mu}\le C D_k r^{3/p_0} h^a .
 \end{gathered}                                                       \tag{3}
$$
这里 $P,Q$ 在第 $-k$ 层。第二行是[给定各环再换积核](grating.md#距离不小于一份指数尾)，误差只付固定次 $HN$ 及 $\exp(C(1+N)^3)$ 乘 $e^{-cw}$，满足所列小量。第三行先按[该页 (3)](grating.md#小盒及本地比较)在 $|g_{S_i}|\le1/2$ 上用两份局部标签的条件绝对均值控制，余部用一。同一证明对任意 $p>1$ 有效。局部标签改用[整批补读 (1)](../equator/sparse.md#结论)，补读半宽 $h$，向上约 $\log_b(r/h)$ 步，各半宽 $C_b h$ 的局部调用至多 $C D_k h^a$。$p>2$ 时用[平方和版本](parcel.md#保留原盒权时的步差)。取 $c_3$ 足够小使单批不归一误差的 $p$ 次根至多 $d$，按体积计费即可。$H$ 可以是 $N$ 的指数，并未要求对任意半宽有带 $d$ 的切口近似。

若 $d<e^{-c_3 h}$，则 $H=O(L^{1/\delta})$，$k=O(\log(2+L))$。可用[实际切口](lot.md)以及[带原矩主项的补读 (1)](parcel.md#一份分解)。有
$$
 \begin{gathered}
   |E_\mu[(g_\Lambda-g_S)\Phi]|
               \le C(r/H)^q \sum_i E_\mu[W_i\Phi]+O(d e^{-c_4 h}),\\
       W_i\ \text{只读 }S_iU_i,\qquad
              W_i\ge0,\qquad \|W_i\|_{p,\mu}\le C D_k r^{3/p_0}h^a .
 \end{gathered}                                                       \tag{4}
$$
具体按[小量区的增量](grating.md#距离比指数尾还小)，有
$\delta_i^0=g_{S_iU_i}-g_{S_i}$ 和删除本块的函数 $\Phi_i$。该处 (5) 的右端改为 $C d\,\mathrm{poly}(HN)e^{-c_4h}$。确实实际切口中 $d^\epsilon$ 也已有 $h$ 的指数尾。在 $P$ 下截断 $\delta_i^0/d$ 的绝对值至 $e^{c_5 h}$，去尾用任意 $p>1$ 即够。把 $\mu$ 换成 $P$ 时，$E_\mu|g_\Lambda\delta_i^0|$ 及标签转换方差均至多 $C d^{p_0}\mathrm{poly}(HN)$，这是模有界及各自的 $p$ 阶上盖。因而 $E_\mu[\delta_i^0\Phi_i]$ 的全部费用仍在 (4) 末项内。此时 (4) 中的和只须使用 $|\delta_i^0|$。

为把 $\|g_{S_iU_i}\|_p,\|g_{S_i}\|_p$ 的上盖由 $C D_k r^a$ 换为所列开根次数，先对一整盒半宽 $C r$ 用上述带原矩主项的补读，取半宽 $h$。把主项分别给定 $S_iU_i$ 和 $S_i$ 取条件平均，令 $W_i$ 为两份绝对值的和。这是真正只读相应局部资料的函数。余项的一阶至多 $C d\,\mathrm{poly}(HN)e^{-c_6 h}$，可直接乘测试的模上盖。已在 (4) 的指数余项内，常数 $c_4$ 可减小。两种情形的步骤只用 $O(k+\log(2+L))$ 层。

## 同一真格上的合计

按[多只局部盒 (1)](crowd.md#结论)在两侧分别求和，$B=\Phi$，各取该侧自己的真格。取 $H$ 上限中的 $c_*$ 充分小，$H$ 下限中的 $B_0$ 充分大，保留后续任意小的固定幂。由 (3) 或 (4) 得
$$
 \begin{aligned}
     |E_\mu[(g_\Lambda-g_S)\Phi]|
     &\le C d H^{\lambda/\log b+2\epsilon+\delta a}
                         (r/H)^{q-D/p}r^{3/p_0}+C d e^{-c_4 h}.
 \end{aligned}
$$
先使 $\epsilon,\delta,\lambda$ 足够小，保留
$(1-\theta)(q-D/p)-3\theta/p_0>0$ 的严格余量。于是某个固定 $\zeta>0$ 给出 (1)。所有改动都在同一规则下的实际资料上，未使用基点的物理荷或两端实际表的偏移距离。
