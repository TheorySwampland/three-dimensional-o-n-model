# 两个低磁化点的整份联合密度

**研究推导，待复核。** 取有限铁磁单位球面图，$N\ge2$，所有场沿 $Y$ 轴非负，允许若干同向硬钉。取两个不同未钉点 $i,j$，各自的入射边强和及场强有固定上界。其它位置的场强不受限。$X$ 是垂直于 $Y$ 的单位轴。记
$$
     m_i=\langle Y_i\rangle,\qquad
     T=\langle X_iX_j\rangle,\qquad P=\operatorname{Cov}(Y_i,Y_j),
               \qquad \epsilon=m_i+m_j+\sqrt T .
$$
令 $p_{ij}(a,b),p_i(a),p_j(b)$ 为完整自旋关于均匀球面先验的联合与单点密度，$a,b\in S^{N-1}$。下标 $\perp$ 表示投影到 $Y^\perp$。对任意固定非负整数 $r$，
$$
 \boxed{\quad
   p_{ij}(a,b)-p_i(a)p_j(b)
       =N^2(P a_Y b_Y+ T a_\perp\cdot b_\perp)
                              +O_{C^r}(T\epsilon) .
      \quad}                                                        \tag{1}
$$
常数只用 $r,N$ 和两个端点的局部上界。若只读 $Y_i=t,Y_j=u$，以 $\omega_N$ 为单个均匀单位球面坐标的先验，用 $q$ 表示对应的密度，则在闭方形 $[-1,1]^2$ 上
$$
 \boxed{\qquad
       \partial_t\partial_u\log q_{ij}(t,u)
                            =N^2P+O(T\epsilon) .
       \qquad}                                                      \tag{2}
$$
所以在两点磁化和 $T$ 都趋零时，负响应若占横向二点的固定比例，就要求全部坐标值上的密度比具有同样的负号。这也涉及把两枚自旋分别固定为同向或反向单位向量的四份配分。

## 两种荷方向

先只取有限场。置 $z_i=Y_i+\mathrm i X_i$，$z_j^+=z_j,\ z_j^-=\bar z_j$，记
$$
        F_\pm(s,t)=\langle e^{s z_i+t z_j^\pm}\rangle,\qquad
                        M_{kl}^\pm=\langle z_i^k (z_j^\pm)^l\rangle .
$$
所有系数非负。于 $s,t\ge0$ 有
$$
 \begin{aligned}
     &0\le-\partial_{st}\log F_+(s,t)\le T-P,\qquad
      0\le \partial_{st}\log F_-(s,t)\le T+P,\\
     &M^+_{kl}\le M_{k0}M_{0l}\le M^-_{kl} .
 \end{aligned}                                                       \tag{3}
$$
单点的两种荷矩相同。证明用[同向或反向实锥速度的极点表示](match.md#一类荷源的极点)。对 $F_+(s,t)$ 和 $F_-(s,-t)$ 有实稳定多项式的紧一致逼近。固定 $t\ge0$，$\partial_t\log F_\pm$ 关于 $s$ 在上半平面的虚部分别非正、非负。分母 $F_\pm(s,t)$ 对实 $s\ge0$ 严格正，全部根只能在负实轴。故如该文 (3)，混合导数取对应符号后是非负常数与 $\rho/(1+b s)^2$ 的非负和，$b>0$。因而绝对值随 $s$ 不增。交换 $s,t$ 得同样的结论，在原点取值得 (3) 第一行。

在已对 $s,t$ 分别求任意阶导的配分上，混合对数导数的符号仍保持。事实上多项式的各偏导仍实稳定或恒零，改变 $t$ 符号后求导产生的常数不影响对数导数。可先给两点补小正 $Y$ 场，使所有 $M_{kl}^\pm$ 严格正，再在原点读出相邻格点的矩比并相乘，最后撤去小场。即得第二行。

由 (3)，差 $F_--F_+$ 逐系数非负。又由[单点荷矩 (1)](match.md#同一首阶球谐的局部换权)，$F_\pm(s,0)\le e^{sm_i}$，另一端同理。把 (3) 的第一行在正矩形积分，利用 $1-e^{-a}\le a$ 得
$$
       0\le F_-(s,t)-F_+(s,t)
                   \le 2T st\,\exp(s m_i+t m_j+2Tst).
                                                                    \tag{4}
$$

## 任意两份球谐的夹逼

在两个位置任取复零向量 $w=a+\mathrm i a'$、$w'=b+\mathrm i b'$，其中 $(a,a')$ 和 $(b,b')$ 各自是实正交单位对。则
$$
 \left|\operatorname{Cov}\big((w\cdot s_i)^k,(w'\cdot s_j)^l\big)\right|
                                \le M^-_{kl}-M^+_{kl}.              \tag{5}
$$
用球面矩的配对展开。两枚同位置的指定腿若相接，因 $w\cdot w=w'\cdot w'=0$，该项消失。其余项按恰有 $d$ 条路把两点的指定腿接起分组，于是联合矩为
$$
       \sum_{d=0}^{\min(k,l)} c_d
          (w\cdot w')^d(w\cdot e_Y)^{k-d}(w'\cdot e_Y)^{l-d},
                         \qquad c_d\ge0 .
$$
取同向两荷得 $c_0=M^+_{kl}$，取反向两荷得 $\sum 2^d c_d=M^-_{kl}$。单点矩的乘积也带 $(w\cdot e_Y)^k(w'\cdot e_Y)^l$。故由 (3) 第二行和 $|w\cdot w'|\le2$，(5) 成立。

令 $P_k$ 为归一化带状球谐，$P_k(1)=1$。分别绕 $a,b$ 平均 $a',b'$，(5) 同样控制
$\operatorname{Cov}(P_k(a\cdot s_i),P_l(b\cdot s_j))$。两次平均只用核的线性性，允许 $a,b$ 任意，不要求它们同向。

## 高次余项

若 $T=0$，由 (4)、(5) 得两点独立。以下先取 $0<T$ 充分小。由单点能量界，$m_i,m_j\le m_0<1$。对 $k,l\ge1$ 置 $n=\max(k,l)$，
$$
       A=m_i+\sqrt{Tn},\qquad B=m_j+\sqrt{Tn}.
$$
在 (4) 取 $s=k/A,\ t=l/B$。由于
$$
        2Tkl\le\sqrt{Tn}(k B+l A),
$$
指数至多 $k+l$。由逐系数非负及阶乘估计得到
$$
       M^-_{kl}-M^+_{kl}
           \le C T (kl)^{3/2} A^{k-1} B^{l-1}.                     \tag{6}
$$
当 $n\le \lceil\log(1/T)\rceil$ 时，$A,B\le(1+m_0)/2$。若 $(k,l)\ne(1,1)$，在 (6) 中至少可提出一份上界 $\sqrt n\,\epsilon$。故除 $(1,1)$ 外，此段的总和即使再乘 $n$ 的任意固定次幂也至多 $C T\epsilon$。

更高次数只用有限能量。若 $k=n$，给定 $i$ 外的全部自旋，点 $i$ 的条件密度正比于 $e^{d\cdot s_i}$，$|d|\le C$。$(w\cdot s_i)^k$ 是 $k$ 次球谐，故指数的前 $k$ 项积分消失。因 $|w\cdot s_i|\le1$，剩余至多 $C_1 C_2^k/k!$，对另一点只用读数至多一。故 $M^-_{kl}$ 及 $M^+_{kl}$ 在此段连任意固定次数的多项式权求和也是 $O(T^2)$。

由球谐加法公式，
$$
 p_{ij}(a,b)-p_i(a)p_j(b)
  =\sum_{k,l\ge1}d_k d_l
     \operatorname{Cov}(P_k(a\cdot s_i),P_l(b\cdot s_j)),
$$
$d_k$ 为 $k$ 次球谐空间维数。$d_k\le C_N(1+k)^{N-2}$。上式先在 $L^2$ 中成立，再由上述绝对收敛传到连续版本。每个双次项在球面上求固定阶导数只付 $n$ 的固定幂，可沿各坐标转动用三角多项式估计得到。因 $d_1=N$，$(1,1)$ 项恰为 (1) 的首项，其余为所需误差。$T$ 离零有固定下界时，有限能量及其导数界直接足够。

在一维坐标密度的同一展开中用 $P_k(t)P_l(u)$ 及 $\operatorname{Cov}(P_k(Y_i),P_l(Y_j))$。角度平均或球谐正交给出这组系数。区间上固定阶多项式导数仍只付次数的固定幂，故
$$
        q_{ij}(t,u)-q_i(t)q_j(u)=N^2Ptu+O_{C^2}(T\epsilon).
$$
又由单点荷矩 $\langle z_i^k\rangle\le m_i^k$，有 $q_i=1+O_{C^2}(m_i)$，$q_j$ 同理。单点及双点密度有一致正下界，取对数并微分即得 (2)。已有硬钉从有限场极限得到，因所有常数只用两个未钉端点的上界。

## 四种确定的端点

固定 $0<t,u\le1$ 和任意 $Y^\perp$ 中单位向量 $v,w$。以 $Z_{\sigma\tau}$ 表同一张图在下列两份端点条件下的配分，
$$
        s_i=\sigma t e_Y+\sqrt{1-t^2}\,v,\qquad
        s_j=\tau u e_Y+\sqrt{1-u^2}\,w,
                      \qquad \sigma,\tau\in\{+1,-1\}.
$$
将端点完全固定，其余点仍按原作用积分。则一致有
$$
 \boxed{\qquad
    \log\frac{Z_{++}Z_{--}}{Z_{+-}Z_{-+}}
                   =4 N^2 t u P+O(t u T\epsilon).
       \qquad}                                                      \tag{7}
$$
为说明误差中的 $tu$，先从 (1) 取对数。因为 $p_i=1+O_{C^2}(m_i)$，$p_j$ 同理，
$$
        \log(p_{ij}/(p_i p_j))
            =N^2(P a_Y b_Y+T a_\perp\cdot b_\perp)
                             +O_{C^2}(T\epsilon).
$$
在两端分别按 $\pm\arcsin t,\ \pm\arcsin u$ 的球面角取矩形差。单点项和横向首项在矩形差中消失。余项由二阶导数乘角矩形面积估计，因 $\arcsin t\le\pi t/2$ 而得到 (7)。

取[自然间距硬钉 (3)](mesh.md#一块一枚硬钉)中的各次强负响应，令 $i=x$，$j$ 为新加点，已有硬钉为 $B^-_j$。按该文末节的截断选择，$M\le L^{-d_0/2}$，且 $p_1\le p\le1$ 时实场根磁化为 $O(M)$，所以在 (2) 的共同事件上 $\epsilon=o(1)$，对全部这些步一致。因 $P\le-cT$，充分大时，任意端点值均要求
$$
             \log\frac{Z_{++}Z_{--}}{Z_{+-}Z_{-+}}\le-c' t u T .
$$
特别可以让 $t=u=1$，只比较四份同轴单位硬钉图。也可不读任一垂直方向，仅给定两个 $Y$ 坐标，由 (2) 得条件分布的似然比严格递减。这里积分掉了其它点的自旋，与固定全图全部垂直坐标后的铁磁符号图不同，后者的正关联尚不能排除这个条件。
