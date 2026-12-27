# 任意固定倍率上的高荷磁响应下界

**研究推导，待复核。** 三维最近邻零场球面，$N=3,4$。在[偶周期磁化率端点](../../continuity/endpoint.md)先取原温度周期热力学极限 $\pi$，假设 W。取任意固定整数 $p\ge1$，写
$$
       z_i=s_i^1+\mathrm i s_i^2,\qquad G(i,j)=\pi[z_i\bar z_j],\qquad
       g_r=G(0,r e_1),\quad X_r=\sum_{i\in Q_r}G(0,i).
$$
取固定 $3/2<\rho<2$。下文只用内端有普通磁幂界及磁 Wick 平方和趋零，在 $b_\ell\le C_0(r/\ell)^\rho b_r$ 的宽二荷纪录上均有这些性质。$b_r^2=\pi[z_0^2\bar z_{r e_1}^2]$。

## 结论

固定常数 $C_0$。取二进尺度 $r\to\infty$，设
$$
   G(i,j)\le C_0 g_r \left(\frac r{1+|i-j|_\infty}\right)^\rho
      \quad (i,j\in Q_{2r}),\qquad X_s\le C_0 s^3 g_s.                \tag{1}
$$
还假设在任意固定倍数的 $r$ 盒中有[固定阶磁 Wick 平方和](../fock/cumulant.md#结论)趋零。这两项内端条件对宽二荷纪录见[普通增长](../twoplane/regular.md#结论)及所引磁 Wick 界，可统一放大 $C_0$。

对固定的充分小 $\delta>0$，用 $I_l=l e_1+Q_{\lfloor\delta l\rfloor}$，取
$$
 \mathcal H_l=\{h\ge0:\ \operatorname{supp}h\subset I_l,\
                  G(0,h)=1,\ \|h\|_\infty\le C_1/(l^3 g_l)\},
 \qquad m_p(l)=\min_{h\in\mathcal H_l}
                   \frac1{p!}\pi[z_0^p\bar z_h^p].
$$
这里 $\bar z_h=\sum h_i\bar z_i$。可将 $C_1$ 固定得充分大。存在常数 $M,c>0$，对**每个**固定 $L\ge M$，只要 $M r\le s\le L r$ 且满足上述条件，就有
$$
                 \boxed{\qquad
                \liminf_r\frac{m_p(s)}{m_p(r)}\ \ge c .
                    \qquad}                                         \tag{2}
$$
$c$ 不依赖 $L$。格距门槛仍可依赖 $L$。这把[跨尺度幂下界 (2)](../reconnect/polynomial.md#结论)中 $(g_s/g_r)^{p(p-1)/2}$ 的损失改为同一正数。这里只在先固定倍率的次序中使用，未给无界倍率的共同门槛。

## 适合报告的两份权

由 (1) 及[轴值和比较 (6)](../../large-charge/tensorhardy.md#轴值和与盒内和)，对 $l=r,s$，$g_{\lfloor l/4\rfloor}\lesssim g_l$。故
$$
    G(0,i)\asymp g_l\quad(i\in I_l),\qquad
    G(i,j)\asymp g_s\quad(i\in I_r,\ j\in I_s).                      \tag{3}
$$
这里先选 $\delta$ 充分小再选 $M$ 充分大，用[轴点邻域的格差界](../reconnect/product.md#任意两尺度的二荷下界)即可。常数与 $L$ 无关。另有 $g_s/g_r\gtrsim_L1$，由轴向对数凸和内端一次倍增得到。

取 $P^0$ 为 $I_r$ 上常数窗，按 $G(0,P^0)=1$ 归一，$W^0\in\mathcal H_s$ 取到 $m_p(s)$。两窗分别在自身支撑上调权，保持两份根势为一。对每个 $1\le j\le p,\ 0\le l\le j$，记
$$
         B_{j,l}=\pi[z_0^j\bar z_P^{j-l}\bar z_W^l].
$$
按照[同时选权 (5)](../reconnect/polynomial.md#同时选择两份权)的证明极小化
$$
    \sum_{j,l}\log B_{j,l}
       -C\sum_i G(0,i)(P_i^0\log P_i+W_i^0\log W_i),
$$
零权项略去。取 $C>2\sum_j j(j+1)/2$。每个 $B_{j,l}$ 的两份 Euler 导数和分别为 $j-l,l$，逐项非负，故所得两窗满足
$$
 \begin{gathered}
     P\le2P^0,\quad W\le 2 W^0,\qquad
      P_i\,\partial_{P_i}\log B_{j,l}\lesssim r^{-3},\qquad
      W_i\,\partial_{W_i}\log B_{j,l}\lesssim_{C_1} s^{-3}.           \tag{4}
 \end{gathered}
$$
第一个导数界不依赖 $C_1$。

对这些权有粗比较
$$
             \sum_{l=0}^p\binom pl B_{p,l}\lesssim_{L,C_1} B_{p,p}.
                                                                      \tag{5}
$$
确实[两枚指定腿的比较 (6)–(9)](../reconnect/polynomial.md#两枚指定腿的联合密度)只用 (4)、两尺度的盒和界和跨窗普通二点下界。这里后者直接由 (3) 给出。因此
$$
       B_{p,l+1}/B_{p,l}\gtrsim_{C_1}
                     (g_s/g_r) B_{p,l}/B_{p,l-1}.
$$
加上[初始比值](../reconnect/polynomial.md#初始比值) $B_{p,1}/B_{p,0}\ge1/p$，即得 (5)。本页只有此步用到 $N=3,4$ 的两个平面的逐项积正性。$p=1$ 直接由两窗的归一化得到。下文不会把 (5) 的 $L$ 依赖乘到 (2) 的常数中。

## 从外窗扣去一份正内窗

用[横向报告](reach.md#记号与结论)在尺度 $r$ 的记号，$K=G/g_r,\ n=r^3$，令
$$
       P'=g_r P,\qquad W'=g_r W,\qquad
       h=P'+W',\qquad D=I_r,\qquad c_i=n P_i'.
$$
$K(0,P')=K(0,W')=1$。由 (3) 可知 $K(i,W')\asymp1$ 于 $D$，而 $K(i,P')\lesssim1$ 用内端行和。把 $Q_j(h)$ 展成各 $B_{j,l}$ 的非负组合，(4) 得
$$
              c_i a_{j,i}(h)
                   =\frac{n P'_i}{j}\partial_{P'_i}\log Q_j(h)
                        \lesssim1 .
$$
故[横向报告 (1)](reach.md#记号与结论)所需参数可独立于 $L,C_1$ 选取。

对小正数 $\gamma$ 置 $A=\gamma c^2 K/n$，$T=(I+A)^{-1}(I+A/2)$，即该页 (2)。设
$$
    B=(I-T)W'=(I+A)^{-1} A W'/2,\qquad
    F=T^{-1}B=(I+A/2)^{-1} A W'/2 .
$$
两份窗支在 $D$，且
$$
             B_i\asymp F_i\asymp\gamma\, c_i^2/n,\qquad
                    K(0,B)\asymp\gamma .                           \tag{6}
$$
确实 $A W'$ 在 $D$ 上逐点与 $\gamma c_i^2/n$ 可比，而
$\sup_{i\in D}\sum_{j\in D} K_{ij} c_j^2/n\lesssim1$。对逆算子的 Neumann 级数，第一项以后的绝对值和至多 $C\gamma^2 c_i^2/n$。第二式用 (3) 以及 $\sum c_i^2/n\asymp1$，后者由 $\sum P'_i\asymp1$ 和 $c_i\lesssim1$ 得到。于是 $F\le C P'$，并且 $B/(g_r K(0,B))\in\mathcal H_r$，只须把 $C_1$ 固定得充分大。可先把 $F\le C P'$ 的常数对所有小 $\gamma$ 统一，再按横向报告定理所需取一个固定 $\gamma>0$，无循环选参。

用 $f_1=W', f_2=F$。固定 $L,C_1$ 时两者的 $n$ 倍平方和有界。横向报告 (3) 给出 $(W'-B,B)$ 的全部混合项非负至 $o(Q_p(h))$。由于 $W'=TW'+TF$，
$$
           Q_p(W')\ge Q_p(B)-o(Q_p(h))
                         = Q_p(B)-o(Q_p(W')) ,
$$
最后一步用 (5)。由 $W\le2W^0$、(6) 及根势归一，
$$
       2^p p!\,g_r^{p/2} m_p(s)
           \ \ge\ (1-o(1))\,p!\, g_r^{p/2} K(0,B)^p\, m_p(r).
$$
这证明 (2)。报告自始只读内壳一个实横轴，外窗方差的大常数只影响先固定 $L$ 时的收敛。

## 连续好档

若有一段二进半径，内端趋于无穷，其中每一档都以同一常数满足宽二荷纪录，且相应 $\mathcal H_l$ 均按上述固定参数定义，则对任意 $\epsilon>0$，一段的首尾 $r\le s$ 满足
$$
                     m_p(s)\gtrsim_\epsilon (r/s)^\epsilon m_p(r)
                           \qquad(s\ge Mr).                         \tag{7}
$$
取固定充分大二进倍率 $B_0$，使 $B_0^{-\epsilon}<c/2$。以 $B_0$ 倍切段，末段不足 $M$ 倍时与前段合并。所有段倍率在 $[M,MB_0]$ 内，若总倍率小于 $B_0$ 就只用一段。任意违反统一的 $c/2$ 下界的晚段都与 (2) 矛盾。连乘得 (7)。没有假设所有充分晚的半径都处在这种连续好段中。
