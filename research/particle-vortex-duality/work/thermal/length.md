# 从热单标到任意相关长度，质量的全段连续模

**条件定理，研究推导待复核。** 三维最近邻自由 XY，假设临界[标准柱曲率](../insertion/period.md)一致有界，采用[热单标尺度 (1)](block.md)的 $p_R$ 和 $T_R=R^3p_R$，不需要磁尺度假设。取[小接线幂](prefix.md) $1/2<\gamma<1$，记
$$
                   \alpha=2\gamma,\qquad y=3-\alpha\in(1,2).
$$
以 $b_R(t)=\beta_\chi-t/T_R$、$m_R(t)=R m_{\rm ax}(b_R(t))$ 计。对任意固定 $L$，全部充分大的 $R$ 和 $0\le t_0\le t_1\le L$，有
$$
    \boxed{\quad
         0\le m_R(t_1)^{y/2}-m_R(t_0)^{y/2}
                                    \le C_L\sqrt{t_1-t_0}.
           \quad}                                                   \tag{1}
$$
因实际缩放质量有界，这也给 $m_R$ 本身在**全温段**的一致平方根模。任一零质量处都有 $m_R(t+u)\le C_L u^{1/y}$。结论传至[同列质量函数](rate.md#同一升温列的真实质量)，仍未证明存在正质量剂量。

## 自由外壁和接线外壁

令 $h_b(s)$ 为[实际单标](actual.md#当温热标)，即当温中心化能量在 $Q_{4s}$ 自由盒给定 $\partial Q_s$ 的预测一阶范数。对 $\beta_\chi/2\le b\le\beta_\chi$，有
$$
              \boxed{\qquad
           h_b(l)\le C(s/l)^{2\gamma} h_b(s)
                                \qquad(2\le s\le l).
                  \qquad}                                          \tag{2}
$$
这个证明专用单键能量的全对齐上界。对一般带号有界读数的[整壳总变差](collar.md#整块与整壳的总变差)只给一次幂。

先取 $l\ge128s$。令 $G$ 为 $Q_l$ 自由图，$G'$ 在相同图上把 $\partial Q_l$ 全部接为同一自由角。置 $U=E_{(0,e_1)}-\bar E_b$。给定外壳记录时 $U$ 的条件均值至多是全对齐值。接为同一自由角对中性读数给相同的均值。由 Ginibre，
$$
       \mathbb E_G U\le\mathbb E_{Q_{4l}} U\le0\le\mathbb E_{G'} U,
       \qquad
       h_b(l)\le 2\mathbb E_{G'} U-\mathbb E_{Q_{4l}} U
                   \le 2(\mathbb E_{G'} U-\mathbb E_G U).           \tag{3}
$$
只需控制两个均值。令 $I$ 为 $Q_{4s}$ 出边，$K=\exp(-b\sum_{e\in I}E_e)$，图下标 $I$ 表删去它们。取 $Z$ 为 $\partial Q_{8s}$ 的角记录，
$$
        v(Z)=\mathbb E_G[K\mid Z]/\mathbb E_G K,\qquad
        g(Z)=\mathbb E_G[U\mid Z]/v(Z).
$$
有 $\|g\|_\infty\le C h_b(s)$。在 $G$ 和 $G_I$ 对 $\partial Q_s,Z$ 的联合边缘作[内切口比较](collar.md#小端的一阶范数转给一次内切口)，切口与内、外两层均有固定比例间隙，故前者至多为后者的常数倍。先把 $U$ 投至 $\partial Q_s$，再用删后图中两层独立，被积绝对值的第一因子正是 $h_b(s)$。两种外壁在 $Z$ 内规格相同，故
$$
        \mathbb E_G U=\mathbb E_{G_I}g,\qquad
        \mathbb E_{G'} U=c_1\,\mathbb E_{G'_I}g,\qquad
        c_1=\mathbb E_{G_I}K^{-1}/\mathbb E_{G'_I}K^{-1}.
$$
这是[留缝壁的内切口换元](pin.md#有号热读数的传递)。区别在于此处原图无纵场，外层只接成一枚自由角。因此对 $Z$ 及 $I$ 的全部端点，[自由角密度比较 (3)](../../../ising-to-o-n/work/xy-cft/stress/hole.md#自由角的接线)给
$$
         p^{G'_I}\le \exp(C(s/l)^{2\gamma})\,p^{G_I}.
$$
实际删弱图的曲率由临界上盖。于是两边缘总变差是 $O((s/l)^{2\gamma})$，且 $e^{-C(s/l)^{2\gamma}}\le c_1\le1$，右侧由 Ginibre 用于 $K^{-1}$。同 (3) 合并得 (2)。在 $s\le l<128s$ 时只用两道壳的条件 Jensen，再在 $Q_{4s}$ 外切一次，得 $h_b(l)\le C h_b(s)$。

有一项关于临界单位的直接推论。若 $p_R$ 取[最小幂包络](unit.md#最小幂包络)，指数 $D\in(0,2)$，则
$$
                  p_l/p_s\le C(s/l)^{\min(D,2\gamma)}
                                  \qquad(l\ge s).
$$
把包络极大值的位置分成不超过 $s$ 与超过 $s$ 两种，后者用 (2) 即可。特别 $D\ge2\gamma$ 时 $T_l/T_s\le C(l/s)^y$。

## 改用当温作基准

固定 $R$ 及 $t\in[0,L]$，写 $b=b_R(t)$。对全部正整数 $s$ 定义
$$
           p'_s=
             \begin{cases}
                   p_s,&s\le R,\\
                   p_R(R/s)^\alpha,&s>R ,
             \end{cases}
               \qquad T'_s=s^3p'_s .
$$
由[当温热标 (1)](actual.md#当温热标)和 (2)，$h_b(s)\le C_L p'_s$ 对所有 $s$ 成立。新表满足
$$
         c\le p'_s/p'_l\le C(l/s)^{\max(d_0,\alpha)}
                  \quad(s\le l),\qquad
         T'_l/T_R=(l/R)^y\quad(l\ge R).                             \tag{4}
$$
上指数仍严格小于二。以下说明把 $b$ 当作新的起始温度时，哪些输入仍成立。

* [近热对](block.md#局部解析估计与二阶响应)从给定起始温度的全格协方差作配对。该证明在本温度只用 (4)、$h_b$、小接线幂及减弱实边。$b$ 与零有固定间隔，故归纳用的小盘半径可统一。[与相位分块相容的近热对](blend.md)的纯流版还用起始温度的[单流预测](../shell/edge.md)、[整壳光滑矩](../shell/gram.md)，它们都由同一临界柱上盖给出。因此对任意尺度 $S\ge R$，有限个固定倍率盒内的局部改温以 $1/T'_S$ 为单位，任一固定纯流响应在零附近有统一全纯界，分母在充分小盘内一致离零。这里磁标数为零。
* [任意闭胞表的无零盘](disk.md)在此基温、胞长 $S$ 下还需要均匀实邻域 $|x|\le c_0$ 内
  $$
           b-x/T'_S\le\beta_\chi,\qquad
            0<a_0\le S m_{\rm ax}(b-x/T'_S)\le A_0 .               \tag{5}
  $$
  给定 (5)，逐胞实增量的指数误差由同一临界柱上盖及较远柱给出，所有中间边处在实邻域的上盖下。固定胞的复系数可直接在该基温用[环面热表](pressure.md#环面上的热表)及[闭胞棋盘](gevrey.md#闭格胞的权)，中心化及方差均取 $b$，无已有温差的交叉项。实环面与体压强的误差只用 (5)。所以[正质量的平方根模](root.md)在此邻域的内半段仍成立，常数只依赖上述统一界。[绕数概率](winding.md#绕数等于一的概率)用的是任一实际温度的有限截面估计，不需要 $\beta_\chi-b=O(1/T'_S)$。

## 在一枚真实相关长度处留出均匀温带

令 $M=R m_{\rm ax}(b)>0$。由[缩放质量紧性](test.md#不需磁场的质量紧性)，$M\le A_L$。取
$$
              S=\max(R,\lceil R/M\rceil),\qquad
                         1\le S m_{\rm ax}(b)\le A_L+2 .
$$
证明此选择有 (5)，$c_0>0$ 与 $R,t,M$ 无关。先临时限制 $x$ 使 $b'=b-x/T'_S\le\beta_\chi$。$R$ 充分大时都满足 $b'\ge\beta_\chi/2$。

固定[紧支方差测试](test.md)的非梯度光滑形式 $f$，以 $V_{b'}(r)$ 记齐次逆温下的整数净流方差。给定常数 $B\ge1$，取 $r=BS$，这里 $B$ 可取整数。将背景 $b$ 只在 $Q_{Dr}$ 内改为 $b'$，记局部图为 $J'$。由上一段的局部全纯界及[真实整壳截断](test.md#一份原格判据)，$D$ 为大整数时有
$$
            |V_{b'}(r)-V_b(r)|
                       \le C D^{-\gamma}+C_{B,D}|x| .               \tag{6}
$$
第二项由局部 $J'$ 与原图比较，相位插入的耦合同时变化。第一项比较 $J'$ 与齐次 $b'$。两图在 $Q_{Dr}$ 内相同，在半径 $Dr/2$ 切断外部，半径 $3r$ 的给定角壳边缘差至多 $C D^{-2\gamma}$，由[自由角删边](collar.md#整块与整壳的总变差)和小接线幂。壳内二阶相位微分的条件读数相同，且两边真律下都有一致二阶矩，故用 Cauchy 得第一项。两图在外部的强弱次序任意。

由[齐次方差双边界](test.md#一份原格判据)，存在 $c_f,C_f>0$ 使
$$
             c_f/(1+r m_{\rm ax})\le V(r)
                                      \le C_f/(1+r m_{\rm ax}).
$$
先取 $B$ 充分大，使 $V_b(BS)<c_f/8$，而 $V_b(S)\ge c_f/(A_L+3)$。对这两个 $B$ 值分别用 (6)，先定足够大的 $D$，再令 $|x|$ 足够小。于是 $V_{b'}(BS)<c_f/4$ 且 $V_{b'}(S)\ge c_f/[2(A_L+3)]$，给出 (5) 中的统一上下界。若取到 $\beta_\chi$ 的距离满足 $(\beta_\chi-b)T'_S\le c_0$，在刚才允许的实段用 $b'=\beta_\chi$ 就与其质量为零矛盾。因此临时限制自动满足，得到整个实邻域的 (5)。

## 回到原温度单位

取 $t=t_1$。若 $M=m_R(t_1)=0$，单调性直接给 (1)。否则以上构造有
$$
       T'_S/T_R\asymp_L M^{-y},\qquad
       R/S\asymp_L M,\qquad
       x=-(t_1-t_0)T'_S/T_R .
$$
若 $|x|>c_0/2$，则 $M^{y/2}\le C_L\sqrt{t_1-t_0}$，已够用。若 $|x|\le c_0/2$，在 (5) 上用[正质量平方根模](root.md)，因 $s^{y/2}$ 在 $[a_0,A_0]$ 上有界导数，
$$
  \begin{aligned}
    m_R(t_1)^{y/2}-m_R(t_0)^{y/2}
       &\le C_L (R/S)^{y/2}\sqrt{|x|}\\
       &\le C_L'\sqrt{t_1-t_0}.
  \end{aligned}
$$
这完成 (1)。全段比较只在较大的实际质量处选取一次相关长度，不要求预先知道同一格距极限列在更长尺度上收敛。
