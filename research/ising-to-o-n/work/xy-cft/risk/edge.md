# 在第一格层处把完整响应积分换成确定二值读数

取最近邻 $\beta_\chi$ 自由 XY。$0<r<u<v$，$A$ 为 $Q_{rL}$ 的全部真自旋，$H$ 为半径 $uL$ 到 $vL$ 的立方壳，$J$ 为其朝内的第一格层真角。令 $c_L\asymp X_L$，$X_L=\sum_{Q_L}G$。取 $Y$ 为壳上全部 $\sqrt{t/c_L}\,s_i+W_i$，各点噪声为独立二维标准高斯。$V(t)$ 为[真实报告路径的响应积分](../pressure/response.md#结论)。以下为研究推导，待复核。

## 原格比较

存在常数 $\xi,\delta,\eta>0$，对每个 $1\le t\le L^\xi$ 有一套确定的局部二值函数表 $T=T_{L,t}$，只读 $H$ 中的[交错真号](binary.md)，其输入离 $H$ 的两沿均至少 $L^\delta$ 个格步。共公开至多 $CtL^3/X_L$ 位，每一位依赖范围的直径至多 $C(X_L\log(2L)/t)^{1/3}$。令 $d(A,J\mid T)$ 为给定 $T$ 后两表的平均条件总变差，$R(Y)=\mathbb E\|\mathcal L(A\mid J)-\mathcal L(A\mid Y)\|_{\rm TV}$。有
$$
 \boxed{\begin{aligned}
      \big|R(Y)-d(A,J\mid T)\big| &\le C L^{-\eta},\\
      \left|\tfrac12\mathbb E V(t)-I(A:J\mid T)\right|
                                                    &\le C L^{-\eta}.
 \end{aligned}}                                                     \tag{1}
$$
两式在全部充分细的格距成立，不要求标度律、全列收敛或柱曲率一致有界。第二式比较未截断积分。第一式与[比值停时估计 (1)](../pressure/response.md#结论)合用，则不必先证明积分的一致可积性。

**证明。** 取[薄集删除 (2)](thin.md#固定及自选的薄集)中的 $\sigma,\xi$，缩小 $\xi$ 使其小于 $1/42$，取 $0<2\delta<\sigma$。删去 $H$ 内外两沿各 $\lceil 2L^\delta\rceil$ 层，记保留的报告为 $Y'$。由[同一先验下的风险比较 (4)](thin.md#报告第一格层处的风险)，有
$$
     |R(Y)-R(Y')|+|I(A:J\mid Y)-I(A:J\mid Y')|\le C L^{-\eta}.
$$
这里 $A-J-(H,Y,Y')$ 是 Markov 链，故 $R(Y')=d(A,J\mid Y')$。再用[确定二值表](packet.md#结论)和[条件熵保留](budget.md#结论)于缩小的壳和端点 $(A,J)$。壳的长方体分块宽高比保持一致，所需的端点间隙只有 $K\log(2L)$，故允许 $J$ 作为任意真角记录保留。二值表的整个支撑仍在原壳内。得到将上式中的 $Y'$ 换成 $T$ 时代价仍按幂消失。最后 $I(A:J\mid Y)=I(A:H\mid Y)=\tfrac12\mathbb E V(t)$，用[停时公式 (4)](../pressure/response.md#比值过程)。证毕。

## 只有交错真号的检验

在 $r<r'<r''<u$ 处以 $r'L$ 为中心取厚度 $\lceil C_0\log(2L)\rceil$ 的交错号带 $P$。另一条同厚度的号带 $Q$ 从 $J$ 起向外读。令 $A'$ 为 $Q_{r''L}$ 内全体真角，$B$ 为 $Q_{RL}$ 外的真角，$R>v$。所有这些端点可与 (1) 共用一张表，且
$$
 \boxed{\quad
   d(A,B\mid Y)-C L^{-\eta}
         \ \le\ d(P,Q\mid T)\
         \le R'(Y)+C L^{-\eta},
     \quad R'(Y)=\mathbb E\|\mathcal L(A'\mid J)
                              -\mathcal L(A'\mid Y)\|_{\rm TV}.
       \quad}                                                       \tag{2}
$$
还有相应的未截断估计
$$
         I(A:B\mid Y)-C L^{-\eta}
              \le I(P:Q\mid T)
              \le I(A':J\mid Y)+C L^{-\eta}.                         \tag{3}
$$

说明左边。给定 $T$ 后，有 $A,P$ 在 $Q$ 的内侧，$B$ 与 $T$ 的支撑均在 $Q$ 的外侧。故[符号带交比 (4)](binary.md#符号带)给
$$
     I(A:B\mid P,T)+I(P:B\mid Q,T)\le L^{-10}
$$
于充分大 $C_0$，因为给定一条带后，两个条件边缘的联合密度相对乘积在 $[e^{-\epsilon},e^\epsilon]$ 内，$\epsilon$ 即交比对数上界。$T$ 位于所用带的同一侧，保留该界。链式公式给
$$
                  I(A:B\mid T)\le I(P:Q\mid T)+L^{-10}.
$$
同样先由 $P$ 生成 $A$，再由 $Q$ 生成 $B$，条件 Pinsker 给 $d(A,B\mid T)\le d(P,Q\mid T)+C L^{-5}$。用 (2)、(3) 的[薄集删除](thin.md#固定及自选的薄集)对 $E=(A,B)$ 和各单端，将 $Y$ 换到 $Y'$ 后两种量按幂接近。再将 $Y'$ 换成 $T$ 的两种比较与 (1) 共同选择有限候选表即可。

右边用 $P$ 是 $A'$ 的函数，以及 $A'-J-(Q,T)$ 是 Markov 链。给定 $T$，从 $J$ 按所在一侧的后验生成 $Q$，两种量均不增。再用 (1) 于 $(A',J)$ 即得。以上只用一个贴层的真端点作比较，未在 $Q$ 中加入任何真角作为读数。

若磁场收敛列满足[二点幂界和连续标度律](../pressure/kernel.md)，则 (S) 等价于所有这类几何有
$$
                 \lim_{t\to\infty}\limsup_{L\to\infty}
                              d(P,Q\mid T_{L,t})=0 .                \tag{4}
$$
必要性用[贴层判别 (3)](../pressure/sparse.md#一一个贴住报告的端点)及 (2) 右边。充分性用 (2) 左边以及先作条件边缘乘积再平均只会缩小总变差。因为 $T$ 的输入与两条带全部分开，给定 $T$ 和两表任意已读前缀后，下一枚未读真号的概率仍离零、一有一致正距。因此 (4) 又等价于[二值增量 (5)](binary.md#两张二值表的精确判据)在同一顺序极限中依概率趋零。

在 (3) 中，把 $I(P:Q\mid T)$ 展成两表的双前缀互信息和。下一位条件边缘都在 $[c,1-c]$，每对的互信息与条件协方差平方相差至多固定倍数，分别用 Pinsker 和 $\chi^2$ 上界即可。故
$$
     I(P:Q\mid T)\asymp \sum_{i,j}
       \mathbb E\operatorname{Cov}(P_i,Q_j\mid T,P_{<i},Q_{<j})^2 .
$$
(3) 与 (1) 把这个和与真实响应积分的期望相接。还没有证明该和或 (4) 中的总变差趋零。
