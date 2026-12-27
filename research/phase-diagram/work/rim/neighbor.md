# 单外腿的纵向协方差和半径响应一起作邻点比较

研究推导，待复核。四分量单位球面，有限图，正键强在固定正紧段，度数有界，场 $h_k X_k$ 任意非负。记 $F=X_f$ 为非负窗，取 $P=(X,Y)$，$a_i=|P_i|^2$。用未归一读数
$$
 \begin{aligned}
     A_i=Z^2\operatorname{Cov}(F,X_i),\quad
     D_i=Z^2\operatorname{Cov}(F,a_i),\quad
     B_i=Z^2\operatorname{Cov}(F,X_i^2).
 \end{aligned}
$$
在各向同性图上 $B_i=3D_i/2$。对每一条真边 $ij$ 有
$$
  \boxed{\qquad
            D_j\le e^{C(1+h_i+h_j)}D_i,\qquad
            A_j+D_j\le e^{C(1+h_i+h_j)}(A_i+D_i).
          \qquad}                                                   \tag{1}
$$
$C$ 只读度界及键强范围。以下在一条真边上另允许改变活动面键强 $s$，不改变余块，$Z$ 和各读数取变化后的值。各处的单点场仍同向。

## 半径

给定全表 $(a_k)$ 后的 $g=E[F\mid(a_k)]$ 逐点不减，全表满足格条件。只条件 $a_j$，有
$$
    \frac{d}{da_j}E[a_i\mid a_j]\ge c\operatorname{Var}(a_i\mid a_j)
                                       \ge c e^{-C(1+h_i)} .
$$
确实对两块角配分之积的对数 $V$，$\partial_i\partial_j V$ 在真边上有固定正底。仅从第一块保留对显式系数求导的一项便至少有
$$
              \frac{s}{4\sqrt{a_i a_j}}E[\cos(\theta_i-\theta_j)\mid(a_k)]
                      \ge c ,
$$
这里可关掉其它作用，仅保留 $s\sqrt{a_i a_j}$ 的一条键，取 $s$ 在原键强的一半到原值之间。其它项非负由 Ginibre。因此 $\partial_j V-c a_i$ 对除 $a_j$ 外的表不减，用条件格序即得第一步。方差下界来自本点条件律与均匀律的比较。再用 $\operatorname{Cov}(g,a_i\mid a_j)\ge0$ 和 $E[g\mid a_j]$ 不减，得到 (1) 第一式。

## 在一条活动键上移一次标记

按[两张圆周的双副本](../anisotropy/replica.md#逐点展开)记 $W^\pm=(W\pm W')/2$，以下各量均为活动读数。记 $T=P_i\cdot P_j$，$E_2$ 对两份样本取均值。则
$$
 \begin{aligned}
 E_2[F^- (a_i^-)^2 X_j^-] +E_2[F^- a_i^- X_j^+]
                       &\le C E_2[F^- X_i^- T^+],\\
           4 Z^2E_2[F^- X_i^- T^+]&=\partial_s A_i .
 \end{aligned}                                                       \tag{2}
$$
不需要普通 Taylor 次数截断。给定两份无序半径对，写 $r_i=p_i+d_i\epsilon_i$，$r'_i=p_i-d_i\epsilon_i$，$0\le d_i\le p_i\le1$。固定双角展开中 $F^-$ 和所有普通作用选出的项。单角中 $c_i,s_i$ 为 $i$ 处余弦、正弦，$c_e,s_e$ 为角差 $i-j$ 的余弦、正弦。下表是 $X_i^- T^+$ 的系数。第一列是单层角因子，两层都取同一因子。
$$
 \begin{array}{c|c}
  c_i c_e & p_i d_i p_j\epsilon_i +d_i^2 d_j\epsilon_j\\
  s_i s_e & p_i d_i p_j\epsilon_i +p_i^2 d_j\epsilon_j\\
  s_i c_e &-p_i^2 p_j-p_i d_i d_j\epsilon_i\epsilon_j\\
  c_i s_e &-d_i^2 p_j-p_i d_i d_j\epsilon_i\epsilon_j .
 \end{array}
$$
把 $c_j=c_i c_e+s_i s_e,\ s_j=s_i c_e-c_i s_e$ 代入左侧各单角积分，对其平方用两项 Cauchy 上估。第一项左侧 $c_j,s_j$ 的两层系数分别为 $4p_i^2 d_i^2 d_j\epsilon_j,\ -4p_i^2d_i^2p_j$，分别由前两行、后两行对应的号支付。第二项左侧的系数分别为 $2p_i d_i p_j\epsilon_i,\ -2p_i d_i d_j\epsilon_i\epsilon_j$，也完全匹配。号奇偶不变，负号与原来的正弦数奇偶相符，故可在非负展开上逐项求和，证 (2)。

令 $a=a_i,\ m=E X_j,\ \bar a=Ea$。对本点函数 $\psi$ 记
$$
    D(\psi)=Z^2\operatorname{Cov}(F,\psi),\qquad
    Q(\psi)=\partial_{h_j}D(\psi)
       =Z^2\operatorname{Cov}(F,\psi X_j)
                       +mD(\psi)-(E\psi) A_j.
$$
在取导时冻结 $\psi$ 的所有系数。直接把四个差展开得
$$
 \begin{aligned}
 8 Z^2 E_2[F^- X_j^- (a^-)^2]
      ={}& Q((a-\bar a)^2)-2m D((a-\bar a)^2)\\
         &+2\operatorname{Var}(a) A_j+2D_i\operatorname{Cov}(X_j,a).
 \end{aligned}
$$
$Q(a^2)\ge0$，$Q(a)=4 Z^2 E_2[F^- a_i^- X_j^+]$，均由双副本正性。故首项至少为 $-2\bar a Q(a)$。又 $|D((a-\bar a)^2)|\le2 D_i$，用 $E[F\mid a]$ 不减和平方函数的 Lipschitz 界。于是 (2) 及方差正底给
$$
                A_j(s)\le e^{C(1+h_i)}(\partial_s A_i(s)+D_i(s)).
                                                                    \tag{3}
$$

## 由导数回到原边

以下在 $s=J_{ij}$ 的各向同性点上估 $\partial_s A_j$。可先将 $s$ 导数以 $2\partial_{J^X_{ij}}$ 上估，因为 $2 X_iX_j=T+\Re[(X_i+\mathrm iY_i)(X_j+\mathrm iY_j)]$，后一项的和插入仍非负。于是
$$
 \begin{aligned}
  \tfrac12\partial_s A_j
   &\le Z^2\operatorname{Cov}(F,X_i X_j^2)
           + E[X_iX_j] A_j -E X_j\, Z^2\operatorname{Cov}(F,X_i X_j)\\
   &\le \partial_{h_i} B_j + A_i + A_j .
 \end{aligned}
$$
第二步按上节的 $Q$ 公式换位使用，丢掉的两项都非正。$B_j$ 关于 $h_i$ 有非负幂级数，故
$$
      \partial_{h_i}B_j\le B_j(h_i+1)
       \le e^{C(1+h_i+h_j)} B_i(h_i+1)
       \le e^{C'(1+h_i+h_j)}(A_i+D_i).
$$
中间在加场后仍有各向同性，使用第一节。末步由[任意本点测试 (5)](pin.md#任意本点测试)作单点重权。该页 (5) 常数至多随本点场以指数增长，因为用的均为有限次密度比较和固定正概率的倒数。

记 $s_*=J_{ij}$。所有 $A,D$ 在 $s$ 上的未归一系数非负。从 (3) 积分并用 $A_j$ 的凸性，对 $0<\eta\le s_*/2$ 得
$$
 \eta A_j(s_*)\le
     e^{C(1+h_i)}(A_i(s_*)+\eta D_i(s_*))
                         +\eta^2 \partial_s A_j(s_*).
$$
在原图选 $\eta=c e^{-C'(1+h_i+h_j)}$ 足够小，以上界吸收最后一项中含 $A_j$ 的部分即得 (1)。中途 $s<s_*$ 时未用 $B_i=3D_i/2$。
