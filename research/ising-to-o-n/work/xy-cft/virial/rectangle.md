# 两条桥的任意内时间矩形与近接的局部覆盖

**研究推导，待复核。** 采用[短弦内段](return.md)的三维 $\beta_\chi$ 自由 XY、两条独立普通桥 $A,B$ 和乘积测度 $P$，只要求
$$
                         Y_R=R^{o(1)}.
$$
两桥各取 $f\to f$，其中 $f=\mathbf1_{Q_R}/(R^3\sqrt{a_R})$，$a_R=X_R/R^3$。时间指从首端开始的整数步号，同一位置的反复到达仍是不同时间。给定时间段 $I,J$，置
$$
 \begin{aligned}
     S_{I,J}(v,h)&=\{(i,j)\in I\times J:
                            |A_i-B_j-v|_\infty\le h\},\\
     N_{I,J}(v)&=|\{A_i:(i,j)\in S_{I,J}(v,0)\}|.
 \end{aligned}
$$
这里 $N$ 只计不同点。对一段时间 $U$，$A_U$ 表其空间访问集。

## 任意平移的空间结论

给定 $0<\delta<1,\ M,b>0$，有 $\zeta>0$ 和有限整数 $n$，除 $O(R^{-M})$ 的质量外，以下对**所有** $|v|_\infty\le R$ 和所有内时间段 $I,J$ 同时成立，
$$
   N_{I,J}(v)\le b\log R\quad\Longrightarrow\quad
    \{A_i:(i,j)\in S_{I,J}(v,R^\zeta)\}
        \ \text{可用}\ n\ \text{个半径}\ R^\delta\ \text{的球覆盖。}
                                                                    \tag{1}
$$
换用 $B_j$ 也成立，允许将 $n$ 放大固定倍数。这里 $I,J,v$ 可看完两桥再选。

令 $T=\lceil R^{M+5}\rceil$，先去掉任一路超出 $Q_T$ 的情形，代价 $O(R^2/T)$，由[六面镜像](../drift/image.md#不损失的方向)及 $\|f\|_1^2\lesssim R^2$。对任意非负步列函数 $L(C)$，单桥有
$$
 \int\sum_{I:A_{\partial I}\subset Q_T} L(A|_I)\,d\mu_{ff}
         \ \lesssim\ a_R\sum_{u,w\in Q_T}\int L(C)\,d\mu_{uw}(C) .
                                                                    \tag{2}
$$
$A_{\partial I}$ 指两个端点，允许段长为零。先在有限盒上截掉末尾，读至截口时当前点 $w$ 剩余半径 $p_w$。全部后缀的质量至多为 $p_w G(w,f)\lesssim p_w\sqrt{a_R}$，而直接在此终止付 $p_w$。把保留的完整桥反读，再截另一侧，同[任意内段](interval.md#两端都在接触处切开)。逐项求和已包含两次切口的所有可能位置。也可先对每个固定内步列求和，在自由极限按 Fatou 及固定步列权的收敛得到 (2)。

取 $\tilde f=\mathbf1_{Q_T}/(T^3\sqrt{a_T})$。因两桥独立，对两段应用 (2)，两条指定内段的总标记测度至多为 $\mu_{\tilde f\tilde f}^{\otimes2}$ 乘
$$
                  C(a_R T^6a_T)^2\lesssim T^{12}.
$$
对后者应用[同图多处近接的平移推论 (2)](../axis/pack.md#同时平移)，在其参数中取
$$
               \delta'=\delta/(2(M+5)),\qquad M'=16,\qquad b'=b .
$$
$T^{\delta'}<R^\delta$ 对大 $R$ 成立，近接半径仍可取 $R^\zeta$，某个 $0<\zeta<\delta$。坏事件的指标不超过两条桥上所有坏矩形的数目，总费用 $O(T^{-4})$。取最大的分离点表作为球心即可证 (1)。与[两端三荷的四球结论](interval.md)相比，允许任意小的固定 $\delta$，代价是球数不再固定为四。

## 小平移的步号结论

给定 $0<\eta<1,\ b>0$，存在 $\kappa>0$ 及有限 $n$，除 $O(R^{-\kappa})$ 的质量外，对所有 $|v|\le R^\kappa,\ I,J$，若 $N_{I,J}(v)\le b\log R$，则
$$
         \boxed{\qquad
          S_{I,J}(v,R^\kappa)\subset
                     \bigcup_{\ell=1}^n U_\ell\times V_\ell ,
            \qquad}                                                  \tag{3}
$$
其中 $U_\ell\subset I,\ V_\ell\subset J$ 是整数时间段，满足
$$
  |U_\ell|+|V_\ell|\le R^\eta,\qquad
   \operatorname{diam} A_{U_\ell}
               +\operatorname{diam} B_{V_\ell}\le R^{\eta/4}.
$$
这里步号结论的 $n$ 可依赖 $\eta,b$。

事实上取[短弦内段 (1)](return.md#同时排除的事件)的指数 $\eta/6$，得短弦允许指数 $\kappa_0>0$。在 (1) 取小于 $\kappa_0/2$ 的 $\delta$ 和 $M=2$，最后令 $\kappa<\min(\delta,\zeta,\kappa_0)/2$。对每座覆盖球内的近接位置，将 $i$ 和 $j$ 分别从该球上最早至最晚的近接时刻作成两个整段。
两段各自的弦长至多 $2R^\delta+2R^\kappa$，且至少有一处距另一桥 $2R^\kappa$ 以内。故两段各自直径至多 $R^{\eta/6}$。两条路可限在 $Q_{R^5}$，删去的质量为 $O(R^{-3})$。再由[固定支撑后的重数尾 (2)](../drift/multiplicity.md#指定边的二步递推)，每点到达次数至多 $C\log R$，可使例外质量也为 $O(R^{-3})$。具体地，给定支撑时对一点的至多六条入射边使用指数矩，再向所有点取并界。故各段至多有 $C R^{\eta/2}\log R$ 个时刻，得 (3)。

## 有许多相遇的矩形

再缩小 $\kappa$，可在同一批好步列上得到以下估计。对任意 $I,J$，令 $H_{I,J}$ 是 $S_{I,J}(0,R^\kappa/2)$ 中两两步号距离至少 $2R^\eta$ 的标号对最大数，步号距离也取最大范数。则
$$
   \boxed{\qquad
      H_{I,J}\lesssim
                  1+\frac{\min_{|v|\le R^\kappa/2}
                            N_{I,J}(v)}{\log R}.
       \qquad}                                                       \tag{4}
$$
这里右侧仍只计不同点。证明时先选 $\eta'<\min(\kappa_0/4,\eta/4)$，还要求 (3) 在 $\eta'$ 时成立，设此时的球数为 $n'$。把 $\kappa$ 缩小到小于 $\eta'$ 及第二次 (3) 允许的指数。沿用上节的短弦和重数界，另取短弦结论的直径指数 $\eta'/6$。

取实现 $H_{I,J}$ 的标号对表。任两对的第一步号相距均大于 $2R^{\eta'}$。若非如此，最近邻步长给两处 $A$ 位置也相距至多 $2R^{\eta'}$，对应 $B$ 位置相距至多 $2R^{\eta'}+R^\kappa$。由上节第一次所用的短弦和重数界，第二步号也相距至多 $R^\eta$，矛盾。

按第一步号递增把该表每 $n'+1$ 枚作一组，余数不足者略去。各组首末第一步号形成互距大于 $2R^{\eta'}$ 的时间段 $I_l$。固定 $|v|\le R^\kappa/2$。每个 $I_l\times J$ 均有超过 $b\log R$ 个不同的精确相遇点，否则在 $\eta'$ 应用 (3)，每座小矩形至多容一枚，而该组的 $n'+1$ 枚全都受其覆盖。
不同组计入的 $A$ 位置必不同，因为同点处若有两次到达且与 $B$ 距离至多 $R^\kappa$，用第二个短弦尺度和重数界便知第一步号相距至多 $R^{\eta'}$。这最后一步要求 $\kappa$ 还小于第二个短弦指数。故
$$
          N_{I,J}(v)\ge
                 b\log R\,\lfloor H_{I,J}/(n'+1)\rfloor ,
$$
得 (4)。

这把所有附近位移的**时间分散程度**变成每个单独位移的交点数下界。它没有给出这种分散程度的正幂下界。当两路在一座很小的时间矩形内实现许多不同的位移时，(4) 仍允许所有精确相遇集中。
