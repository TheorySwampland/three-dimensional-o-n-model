# 在全部二荷纪录上保留正场、柱曲率与环检验

**研究推导，待复核。** 三维最近邻铁磁 XY，$\beta_\chi$，零场全格自由穷竭。取 $s=2^n$、$a_s^2=g_s$、$b_s$、$H_s=(s^3a_s)^{-1}$ 及 $Y_s$ 如[齐次压强](pressure.md)。对 $0<\sigma<1$ 写
$$
     y_n=\log_2Y_{2^n},\qquad
     D_n^\sigma=\max_{0\le i\le n}
                     [\sigma(n-i)-y_n+y_i],\qquad
     \mathcal E_\sigma=\{n:D_n^\sigma=0\}.
$$
允许创纪录时与已有最大值相等。$\mathcal T_R$ 是标准柱曲率，$F_R$ 是[自由环的正场混合压强](../winding/replace.md)，$A_R=Q_{6R}\setminus Q_{2R}$。

## 结论

对任意固定 $D<\infty$，只要求 $D_n^\sigma\le D$。**不再舍去任何纪录。** 对任意 $0<c<C<\infty$，所有正整数 $c s\le R\le C s$，正紧区间 $I\subset(0,\infty)$，$t\in I$，$h=t H_R$，有
$$
 \boxed{\begin{aligned}
   1+\mathcal T_R&\lesssim 1,\qquad
       M(h)\asymp h M'(h)\asymp a_R,\qquad
       U(h)\asymp h U'(h)\asymp b_R ,\\
   P(h)&\asymp R^{-3},\qquad m_T(h)\asymp R^{-1},\\
     \sum_z\langle\sin2\theta_0\sin2\theta_z\rangle_h
                  &\asymp R^3 b_R^2 .
 \end{aligned}}                                                    \tag{1}
$$
常数可依赖 $D,\sigma,c,C,I$。还有
$$
   \lim_{T\to\infty}
       \limsup_{\substack{n\to\infty\\D_n^\sigma\le D}}
             \ \sup_{c s\le R\le C s}
                  F_R(T H_R\mathbf1_{A_R})=0.                       \tag{2}
$$
若指标有限则只读统一有界的半径。沿任一这样的二进列，[压强及正场限律的内在性](bulk.md)成立，包含真二荷及正场的全局部反射谱隙。曲率上界、(2) 及[固定数目硬端替换](../winding/replace.md#结论)不需 W。

## 选取已知两项控制的起点

固定 $0<\tau<\min(\sigma,\nu)$，其中 $\nu$ 是[真二荷正下幂](../endpoint/power.md)的指数。以下用 $\mathcal E=\mathcal E_\tau$，取统一的两个小常数 $\epsilon_-,\epsilon_*$，以及[相对预算](relative.md)中的 $h_i^\pm$。取
$$
       p_i=\log_2(H_{s_i}/h_i^+)\quad(i\in\mathcal E),\qquad
       v_i=\log_2(1+\mathcal T_{s_i}),\qquad s_i=2^i .
$$
只处理充分大半径。称 $i\in\mathcal E$ 满足 $p_i\le A,\ v_i\le B$ 为起点，其中 $A,B$ 固定但可大。下面证明，对任意预给 $\eta>0$，可取 $A,B$，使从每个这样的 $i$ 到任意 $n\ge i$，
$$
  \#\{j\in\mathcal E\cap[i,n]:p_j>A\ \text{或}\ v_j>B\}
               \le\eta(n-i)+C_{\eta,A,B}.                           \tag{3}
$$
起点确实存在。由[齐次压强证明 (5)](pressure.md#在磁化的固定倍率上收取对数长度)及[固定偏移的曲率 (4)](cylinder.md#只舍去小上密度)，$A,B$ 充分大时这批起点有正下密度。也可在确定 $A,B$ 前先要求保留一枚指定的充分大纪录。下文控制在必要时可增大 $A,B$，其中先定 $A$ 再定 $B$。

### 低剂量所占的指标

[向内一次荷比损失 (3)](pressure.md#向内一次固定的二荷比损失)中的上自然密度可以换成上 Banach 密度，即任意长度趋于无穷的区间上取比例的上极限。给出所需理由，以免把从第一格开始的计数直接用于后移的区间。

若不成立，就在一列长度趋于无穷的区间上取平移经验概率，使每个固定 $\mathcal D_J$ 同时保留正比例。极限仍然平稳，因为每次平移只损两端。任何支撑表均可由趋于无穷的实际起始位置逼近，有限位置的比例趋零。原证明的两端历史上界、回到更小纪录时的两次单位比较及统一非高斯性全部来自当前位置的 $\mathcal E$ 标记。典型表的普通盒和双向增长率至少 $(3+\tau)/2$，且严格小于二。后一项亦可把[轴谱单步量](../../large-charge/chargedrop.md#两个有限尺度输入)的有界对数增量加入表。在每个充分大的 $\mathcal E$ 位置有固定正降幅，在其余位置非负。正反复返到 $\mathcal E$ 的频率都为正，且该谱量与 $2^{-2j} X_{2^j}$ 相差固定倍，故增长率严格小于二。之后的[向内多访下界](../drift/visits.md)及[复返场矛盾](../drift/power.md#要用的复返场矛盾)只使用该平稳表和每次固定偏移后的内向历史。没有用经验概率必须从第零格算起。因此按原证明得到矛盾。

取所需的荷比门槛，使[近档比较 (1)](record.md)可用。由上述加强选固定 $J$ 使任意段 $[i,n]$ 的 $\mathcal D_J$ 次数至多 $\eta(n-i)/4+C_\eta$。按[相对长度预算 (2)](relative.md#结论)，在起点假设下
$$
      \sum_{j\in\mathcal E\cap[i,n]}
               \log_2(h_j^+/h_j^-)
                  \le C_\tau(n-i)+C_{\tau,2^A,2^B}.
$$
取固定 $L>4 C_\tau/\eta$。对 $j\in\mathcal E\setminus\mathcal D_J$，若 $p_j$ 充分大，则 $\log_2(h_j^+/h_j^-)>L$，由[斜率消失 (2)](record.md#一次近档比较给二荷响应)和 $U(h_j^-)\le U(h_j^+)/2$。门槛只依赖 $J,L$ 及已固定的模型与纪录参数，至多另舍有限个指标。取 $A$ 超过这一门槛，即得 $p_j>A$ 的项至多
$$
                    \eta(n-i)/2+C_{\eta,A,B}.
$$
这一选择不依赖 $B$。长度项系数不含起点质量，是上述次序可行的关键。

### 高曲率所占的指标

令 $\mathcal G=\{j\in\mathcal E:p_j\le A\}$。这些指标在 $h_j^+$ 满足[整行指数尾 (1)–(2)](absorb.md#一次尺度的结论)，给 $g_{\beta_\chi}(c_A/s_j)\le C_A/s_j^3$。不需先有曲率上界。于是[虚角转移 (3)](cylinder.md#虚角的长柱和短柱)对全部 $j\in\mathcal G$ 可用，对任意固定充分大 $k$ 有
$$
       v_{j+k}>2k+C_A'
            \quad\Longrightarrow\quad
                    v_{j+k}-v_{j+k-3}\le-k/2 .
$$
而所有 $l\ge3$ 上 $v_l-v_{l-3}\le C$。从起点 $i$ 的 $v_i\le B$ 出发，$v_{i+2},v_{i+3},v_{i+4}\le B+C$，用[一次分片 (2)](cylinder.md#虚角的长柱和短柱)，其中 $i+2$ 已够。对三条余数列分别相加，$i+k$ 至 $n+k$ 内的全部负增量绝对值之和至多 $C(n-i+k+B+1)$。

与[退回固定偏移](cylinder.md#只舍去小上密度)相同，取充分大整数 $b$，再取充分大 $k$。令 $\mathcal J=\{j\in\mathcal G\cap[i,n]:v_j>B\}$。若 $j\in\mathcal J$ 在 $[j+k+3,j+bk]$ 有 $\mathcal J$ 中的后继，则 $v_{j+k}>2k+C_A'$，只须最后取 $B>(2b+4)k+C_A'+C$。这些 $j$ 至多为 $C(n-i+k+B+1)/k$ 个。无此后继者在每段 $bk$ 个指标中至多有 $k+3$ 个。先固定 $b$，再固定 $k$ 即可使次数中的长度系数合计小于 $\eta/2$。余下为常数项，完成 (3)。

## 末端纪录使最后一个起点不能太远

若 $n\in\mathcal E_\sigma$，对每个 $i\le n$ 有
$$
        \#(\mathcal E_\tau\cap(i,n])\ge c_{\sigma,\tau}(n-i).        \tag{4}
$$
确实 $y_n-\tau n$ 比全部 $l\le i$ 上的 $y_l-\tau l$ 至少高 $(\sigma-\tau)(n-i)$，纪录量一次增幅有固定上界。若只知 $D_n^\sigma\le D$，(4) 右侧减去 $C D$ 即可。

取 $\eta<c_{\sigma,\tau}/2$，确定 (3) 的起点条件。对每个充分大 $n$，令 $i$ 为不超过 $n$ 的最后一个起点。$(i,n]$ 中全部 $\mathcal E_\tau$ 位置均为 (3) 计算的坏位置。因此
$$
                          n-i\lesssim_\sigma 1+D_n^\sigma           \tag{5}
$$
其中可先取 $\tau=\min(\sigma,\nu)/2$。于是 $D_n^\sigma\le D$ 时，$n$ 到最后一个起点的距离一致有界。对 (4) 和 (3) 不必在这段上重新选经验极限。

## 固定倍率的结论

先看 $\mathcal E_\sigma$。在最后起点 $i$ 用[相对预算 (2)](relative.md)的证明，给 $h_n^-\gtrsim H_s$，因 $s/s_i$ 有固定上界。亦可直接用 $h_i^+\gtrsim H_{s_i}$ 及预算证明末节的 $h_i^+/h_n^-$ 上界。故 $p_n$ 一致有界。曲率可用[从起点向外 (7)](relative.md#从起点的化学势传到较大半径)，得 $v_n$ 一致有界。

再看任意 $D_n^\sigma\le D$ 和 $c s\le R\le C s$。从 $n$ 往前取一个固定偏移 $k$，可使 $2^{n-k}\le c s/8$。因 $y$ 单步增量有界，$D_{n-k}^\sigma\le D+C' k$。由 (5) 在 $n-k$ 之前取一枚起点 $i$，则 $s_i\asymp R$，$R\ge4s_i$。用分片得曲率上界。$n$ 处两个盒和的历史各有统一幂界，二荷历史常数可取 $C 2^D$，见[二荷纪录的两个性质](../winding/record.md#同一列的两个性质)。故固定倍率的两个点单位分别可比。$M(h_i^+)=\epsilon_*a_{s_i}$、$U(h_i^+)\asymp b_{s_i}$，且 $h_i^+\asymp H_{s_i}$。由场单调性、$M(h)/h$ 与 $U(h)/h^2$ 不增，得 (1) 中 $M,U,P$ 的两侧比较。由[真实质量 (5)](absorb.md#正密度的真实质量)的证明，从这枚起点可转到 $tH_R$，得 $m_T(h)\asymp R^{-1}$ 和指数行和，常数可依赖 $D,c,C,I$。

需要更小的纪录时，预先把 $k$ 取得任意大。此时 $a_{s_i}/a_R$、$b_{s_i}/b_R$ 由[轴值下降](../../continuity/prediction.md#逐点的尺度比较)可取得任意大。故[固定剂量的导数下界](pressure.md#固定剂量及各导数)在 $s_i$ 处的普通和二荷两种求和均可照用。二荷横核的近区用[有场上盖 (2)](envelope.md#结论)于 $s_i$，在其中 $M(h)\le\epsilon_0 a_{s_i}$。远区用[反射谱及共同指数 (7)](absorb.md#正密度的真实质量)，近区行和 $O(s_i^3 b_{s_i}^2)$ 及远区行和 $O_I(R^3 b_R^2)$ 给上界。下界仍是转角 Ward 及 Cauchy。故得 (1) 全部各式。

最后在 (2) 的证明中先固定 $c,C$。已有的曲率界给[混合压强的指数上盖 (5)](cylinder.md#从有界柱曲率到小混合压强)，常数不依赖下面要选的 $k$。再把起点选在 $n-k$ 以前，$R m_T(H_{s_i})\ge c_* R/s_i$，$c_*$ 只依赖起点条件。于是先固定大 $k$ 就能使所需上盖任意小。由 (5)，$H_{s_i}/H_R$ 对该固定的 $k$ 一致有界，增场即可得 (2)。

这些正是[同一零场极限上的齐次场](bulk.md)所需的局部输入。$D_n^\sigma$ 有界给[真二荷内在性 (1)](../drift/intrinsic.md)所需的历史上界和联合紧性，故该文结论适用。所有结论都保留了历史落差有界这一条件。对任意变大的落差，(5) 只给线性的档距上界。
