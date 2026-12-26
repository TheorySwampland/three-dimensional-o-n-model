# 一枚中介窗给全部同号团的统一下界

**条件定理，研究推导待复核。** 在[同号主幂](exponent.md)的三维零场自由 XY、$\beta_\chi$、W、H 下，固定 $j\ge1$。取 $\eta>0$ 充分小且固定，写 $w_h=\max\{1,\lfloor\eta h\rfloor\}$，$\vartheta_h$ 为关于第一坐标 $h$ 反射位置，$U_t$ 为 $Q_t$ 的复磁平均，
$$
   B_j(t,h)=\frac{E[U_t^j\vartheta_h\bar U_{w_h}^j]}
                    {(a_t a_h)^j},\qquad
   B_j^*(b)=\lim_{t\to\infty} B_j(t,\lfloor bt\rfloor).
$$
宽度始终取整数。对 $h/t,b$ 充分大，任意 $\epsilon>0$ 有
$$
 \boxed{\begin{aligned}
       A_j^*(b)&\asymp B_j^*(b)\asymp b^{-p_j},\\
       A_j(h,t)&\gtrsim B_j(t,h)\gtrsim_\epsilon
                                      (t/h)^{p_j+\epsilon}.
 \end{aligned}}                                                     \tag{1}
$$
常数可依赖 $j,\eta$。因而在伸缩场中无须本荷严格凸，也无须更强的共形前提，即有双向常数。原格上则只余 $A_j(h,t)\lesssim_\epsilon(t/h)^{p_j-\epsilon}$ 的方向。

## 原格一侧的乘积下界

下列两式只用 W。对固定足够大的 $L$、$h\ge Ls,\ s\ge Lt$ 有
$$
 \boxed{\qquad
          A_j(h,t)\gtrsim B_j(t,h)
             \gtrsim B_j(t,s) B_j(s,h).
        \qquad}                                                     \tag{2}
$$
第一式用平面反射 Cauchy 及 $N_j(h,w_h)\lesssim a_h^j$。第二式用[同壳定向数](../surface/multiply.md#一张中间壳)中的二次型，保留两端的实际磁腿，因而不使用该文的正场替换。

先给定两个各含 $j$ 枚正标签的点表 $P,Q$，分别在 $Q_t$ 与 $2h e_1+Q_{w_h}$。中介表 $T$ 的 $j$ 枚点在 $2s e_1+Q_{w_s}$ 内独立均匀，$S$ 为独立同律副本。用 $C$ 表全格复荷矩，$m_P=E_T C(P-T)$，$m_Q=E_T C(Q-T)$。对中介盒内任意 $j$ 点表 $V$，有
$$
        C(P-V)\lesssim m_P,\qquad C(Q-V)\lesssim m_Q .
$$
第一项由[同号团对任意远模板 (2)](../winding/template.md#不用正场检验的任意同号内团与远磁模板比较)，保留中介盒内 $j$ 枚点两两相隔至少 $c s$ 的部分即可。这条模板比较还给分离点表上的反向。第二项把原点平移到中介盒中心，用[同侧单腿换平均 (1)](../twoleg/width.md#一根内腿)逐根置换，镜距参数为 $h-s$，可因 $\eta$ 足够小而统一使用。因此
$$
           E_T[C(P-T)C(Q-T)]\gtrsim m_P m_Q .
$$
确实取充分小的固定 $c>0$，则不分离的概率小到由第二项上界即能舍掉至多 $m_Q/2$。若要覆盖小 $s$，可先增大 $L$。

用[定向数 Gram 式 (1)](../pole/gram.md#有限图内积)，标签数 $j$ 时同式，直接代入 $N_{P-Q}$、$E_T N_{P+Q-2T}$ 后取 Cauchy，有
$$
   (E_T[C(P-T)C(Q-T)])^2
       \le C(P-Q)\ E_{T,S}\big[C(T-S)\, C(P+Q-T-S)\big].
$$
[按实际伙伴分组](../stress/ring.md#保留真实配对)给出
$$
        C(P+Q-T-S)
         \le\sum_{V\sqcup V'=T\sqcup S,\ |V|=j}
                         C(P-V) C(Q-V')\lesssim m_P m_Q .
$$
复 Wick 和普通二点行和给 $E_{T,S} C(T-S)\lesssim a_s^{2j}$。于是 $C(P-Q)\gtrsim m_Pm_Q/a_s^{2j}$。现在 $P,Q$ 各从相应盒独立取位。平均后的 $m_P$ 恰为 $(a_t a_s)^jB_j(t,s)$。平均后的 $m_Q$ 与 $(a_s a_h)^j B_j(s,h)$ 可比，因中介位置和 $Q_s$ 都在 $Q_{3s}$ 中，体积同阶，按[单腿到正比例子集](../twoleg/width.md#一根内腿)逐根比较即可。得 (2)。

## 单端指数

写 $q=256$，固定充分大的整数 $l$。$q^l$ 大于 (2) 的所需倍率。$B_j^*(b)$ 的极限及固定倍率正下界由 W 和[分离普通点的下界](../twoleg/width.md#两团的后果)得到。将 (2) 在固定倍率上取极限，可选 $c>0$ 使
$$
  c B_j^*(q^{n+m})
       \ge c B_j^*(q^n)\, c B_j^*(q^m),\qquad n,m\ge l.
$$
故有有限 $\beta$ 使
$$
   \lim_{n\to\infty}\frac{-\log_q B_j^*(q^n)}n=\beta,\qquad
          B_j^*(q^n)\le c^{-1}q^{-n\beta},\qquad \beta\ge p_j .
                                                                    \tag{3}
$$
可直接固定长度 $m\ge l$ 重复相乘，最后留 $[l,l+m)$ 内的余段，再对 $m$ 取优。下界 $\beta\ge p_j$ 用 (2) 和[主幂极限](exponent.md#伸缩场同号磁团的全部主幂)。由[远模板比较](../winding/template.md)，$h,h'$ 相差固定倍率时 $B_j(t,h)\asymp B_j(t,h')$，只要 $h,h'$ 相对于 $t$ 足够大。故 (3) 的上界及主幂传至实倍率。

## 两端独立伸缩

用 W 把复磁场规范到二点 $|x-y|^{-2\Delta}$。令 $F$ 为单位立方体 $Q_1$ 上的复磁平均的 $j$ 次幂。取固定大整数 $d$，把两端中心固定在 $0,2d e_1$，写
$$
                 H_{n,m}=E[(D_{q^{-n}}F)\,
                                      \vartheta_d D_{q^{-m}}\bar F],
                    \qquad n,m\ge0 ,
$$
$D_s$ 的场单位为 $s^\Delta$。则
$$
                 H_{n,n}=A_j^*(d q^n)^2 .
$$
固定 $m$，由[远模板比较](../winding/template.md)及 (3)，有 $0\le H_{n,m}\le C_m q^{-n\beta}$。这里负腿窗的相对宽度固定为 $q^{-m}/d$，常数可依赖 $m$。对 $m,n$ 可互换。

由[离散伸缩展开 (1)](../separated/spectrum.md#直接插值行列式)，对 $n$ 的展开有共同有限根和共同次数，误差 $O(\delta^n)$ 不随 $m$ 变化，$0<\delta<q^{-2\beta}$。事实上先把 $Q_1$ 缩进单位球，按同一倍率调整 $d$，由整体伸缩不变性不影响等式，取 $d$ 足够大使外端仍在半径 $256$ 以外。各自由端的 $L^p$ 范数由伸缩不变和全矩固定，任取 $2<p<\infty$。固定 $m$ 的上界排除模长大于 $q^{-\beta}$ 的项，也排除模长恰好等于它时的正次数。确实将最坏的一阶除净模长与多项式次数，再对各不同相位作 Cesàro 平均即可。另一端同理。于是按[多端递推 (7)](../smoothing/hankel.md#多个彼此分离的小端)给出的逐端消根证明，在每端只保留这些根，得
$$
                      H_{n,m}\lesssim q^{-\beta(n+m)} .
$$
这里外端随另一指标可变，固定端上界 $C_m$ 只用来消去根。统一性来自消根后 $O(\delta^n)$ 的余项上界和另一个指标上的同一估计。用对角即得 $\beta\le p_j$，而且 $A_j^*(b)\lesssim b^{-p_j}$，其中由平面收缩从 $q$ 的离散幂补至实倍率。

还需 $B_j^*(q^n)$ 的常数下界。这是同一单端展开的直接后果。该序列可取固定负窗，半径为镜距的 $\eta$ 倍，固定起始倍率后只缩小正窗。若模为 $q^{-p_j}$ 的项全为零，指数会严格增加。因此
$$
          q^{n p_j} B_j^*(q^n)
                    =\sum_{i=1}^m c_i \zeta_i^n+o(1)
$$
其中 $\zeta_i$ 两两不同、模为一，至少一枚 $c_i\ne0$。由固定的 Vandermonde 矩阵，任意足够晚的连续 $m$ 项至少有一项绝对值有固定正下界。由固定倍率可比性得全序列下界，再补到实倍率，完成 (1) 第一行。

## 回到未送极限的格距

给定 $\epsilon>0$，取充分大的固定 $M=q^l$，使 $c B_j^*(M)>2 M^{-p_j-\epsilon}$，$c$ 在 (2) 取定。于是对 $t\ge t_0$ 有 $c B_j(t,Mt)> M^{-p_j-\epsilon}$。用 (2) 沿整数倍率 $M$ 重复，最后留 $[M,M^2)$ 的一个倍率。余段有统一正下界，初始 $t<t_0$ 的有限段也只损失常数。因 $A_j\gtrsim B_j$，这给出 (1) 第二行。

若另有[整格正场压强检验](../wall.md)，[同号两团穿过中间盒 (1)–(2)](../surface/multiply.md#对所有内端使用同一个倍率)及[两次软替换 (4)](../wire.md#各换一端)给出反向上界所需的一致对数指数。具体而言，固定倍率 $M$ 上 $W_j(t,Mt)\lesssim B_j(t,Mt)$，对 (4) 中的普通点用模板比较和宽度比较即可。按 (1) 第一行后逐固定大倍率串联，得 $\lambda_j\ge p_j$。此结尾仅解释另一方向仍需弥补之处，用正场检验本身不能作为证明该检验的新输入。
