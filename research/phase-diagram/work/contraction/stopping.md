# 按振幅似然停场的角二点平方增益

研究推导，待复核。三维最近邻单位球面铁磁，固定 $N\ge3$，取 $m_*=0$ 的偶周期零场极限，$\beta\in\mathcal D_N$。写 $G$ 为点积二点，$X_R=\sum_{Q_R}G$，$u=X_R/R$。固定一张内平面 $ZY$，给定全格的平面外坐标 $V$。记
$$
     K_V(i,j)=\mathbb E[Z_iZ_j\mid V],\qquad
     K(i,j)=G(i-j)/N,\quad
     \alpha=\sqrt{X_R/R^3},\qquad
     \Delta=R^3\alpha^{16/5}=R^{-1/5}u^{8/5}.
$$

## 结论

任取固定 $c>0$，$B$ 为边长至多 $cR$ 的格盒，$f\ge0$ 支在 $B$ 且 $\|f\|_\infty\le C_0/\sqrt{R^3 X_R}$。对每个格点 $j$，有
$$
 \boxed{\quad
       \mathbb E K_V(j,f)^2\le C\alpha^{4/3}\min(1,\Delta^{5/24})
              \le C R^{-11/8}u .
        \quad}                                                      \tag{1}
$$
第二个不等号即 $\alpha^{4/3}\Delta^{5/24}=R^{-11/8}u$。即使 $j$ 距 $B$ 很远，常数也只依赖 $N,\beta,c,C_0$。特别在 $X_R=o(R^{9/8})$ 的尺度上，比[一次矩和四次矩插值](projection.md#未读平面的矩)的 $C\alpha^{4/3}$ 小一个趋零因子。无需对别的尺度预设同一幂次。给定 $V$ 的任意部分或其含独立噪声的记录时，结论由条件 Jensen 保留。

## 真实场与条件场

先取任意固定常数 $C_1\ge1$，$I$ 是两座半径 $\lceil C_1 R\rceil$ 的格盒的并，允许相交。用 $b_i=\mathbf1_I(i)/\sqrt{R^3 X_R}$，写 $k_i=K(i,b)$，$n=|I|$。由[轴值和盒和的比较](interval.md#零场输入与选管径)，
$$
         \max_i k_i\le C\alpha,\qquad
             \sum_i k_i^{16/5}\le C\Delta,\qquad K(b,b)\le C .
                                                                    \tag{2}
$$
对两座盒分别估计。在单盒附近用 $X_{C R}\le C'X_R$，距其中心 $d\ge 4C_1 R+4$ 时对该盒的贡献用 $C\alpha R/d$。$16/5>3$ 保证尾和收敛。

加实场 $t Z_b$，$t\ge0$，令 $P_t$ 为此时 $V$ 的律。对每一张表，令 $m_i^V(t)$ 是给定该表后的 $Z_i$ 均值。记
$$
   U_i(t)=m_i^V(t)/t,\quad U(t)=\sum b_i U_i(t),\quad
             v(t)=\mathbb E_{P_t}U(t).
$$
零点用连续延拓，$U_i(0)=K_V(i,b)$。$U_i$ 逐张表非负不增，$v$ 也非负不增。用[同号荷比较 (3)](../disorder/probe.md#混合二阶导数的平方根)，条件圆周上的同一结论也可直接用角图横向二点随齐向场不增和旋转行和。特别
$$
             0\le v(t)\le C,\qquad
       0\le \mathbb E_{P_t}m_i^V(t)\le t k_i.
$$
置 $t_*=\Delta^{-5/16}$。以下先假定 $\Delta\le1$。在 $0<t\le t_*$ 各点实际场都不超过一，因 $u\gtrsim1$。

保留[同场平均](../disorder/average.md#在当前场强下平均)中的条件方差项，有
$$
 \boxed{\begin{aligned}
   \mathbb E_{P_t}[-U'(t)]&\le C t^{1/5}\Delta,\\
   \operatorname{Var}_{P_t}(t U(t))&\le C t^{6/5}\Delta .
 \end{aligned}}                                                     \tag{3}
$$
确实在每张角图上 $-t^2 U'$ 就是 $t U-t(t U)'$，平均后至多
$C t^{-1}\sum_i (t k_i)^{16/5}$。另一方面
$$
     -t^2 v'(t)=\mathbb E_{P_t}[-t^2 U'(t)]-
                          t\operatorname{Var}_{P_t}(t U(t))\ge0.
$$
无限图上按[固定支撑的论证](../disorder/probe.md#固定支撑的无限图)使用这两步。固定整张平面外表后的角律是条件圆周的自由极限，真实场是有限支撑重权，故各张表的射线量及导数均由圆周自由盒得到。右端角图谐波用单调收敛，再用真实场下的单点半径比较和同号腿上界。这里不需有限周期图在任意远点上的一致可和性。

每个 $i$ 另有
$$
    \mathbb E_{P_0} U_i(0)^4\le C\alpha^2,\qquad
    \mathbb E_{P_t} U_i(t)^4\le C\alpha^2/t^2.
                                                                    \tag{4}
$$
第一式为[双角比较后的第四矩](projection.md#未读平面的矩)，用 (2)。第二式在给定的圆周图用双角比较 $m_i^V(t)^4\le\langle (Z_i+\mathrm iY_i)^2\rangle_{t,V}$，其中点自旋含半径。取当前场的真实平均，右侧由同号两腿上界至多 $(t k_i)^2$。注意 (4) 的两式是不同振幅律下的读数。

## 在密度首次变小时停下

令 $L_t=dP_t/dP_0$，逐张表取条件指数积分除以全图指数积分的连续版本，则
$$
     \partial_t\sqrt{L_t}=\tfrac12\sqrt{L_t}\,t(U(t)-v(t)).
$$
设 $\sigma=\inf\{t\ge0:L_t\le1/2\}$，空集取无穷。由 (3) 及 Minkowski，
$$
   P_0(\sigma\le s)\le C\left\|\int_0^s|\partial_t\sqrt{L_t}|dt
                                      \right\|_{L^2(P_0)}^2
                            \le C s^{16/5}\Delta .
                                                                    \tag{5}
$$
在 $s<\sigma$ 上，任何非负当前量的 $P_0$ 积分至多为其 $P_s$ 积分的两倍。

在 $[0,1]$ 和每个 $[s,s']$，$s=1,2,4,\ldots<t_*$，$s'=\min(2s,t_*)$，记录 $U_i$ 在停下之前的下降量。对后一类区间写
$$
        D_i=U_i(s\wedge\sigma)-U_i(s'\wedge\sigma),\qquad
        B_i=\mathbf1_{\{s<\sigma\le s'\}}U_i(\sigma).
$$
$B_i$ 把本段首次停止时的剩余读数也记在本段。令 $\mathcal A$ 表示 $P_0$ 平均后再在 $I$ 上按点平均。由 (3) 有
$$
    \mathcal A D_i\le C\alpha\Delta s^{6/5}.
$$
确实 $n b_i\asymp1/\alpha$ 对 $i\in I$ 成立，场强积分内只保留 $t<\sigma$ 的表，再切到 $P_t$ 即可。对停止项写 $p=P_0(s<\sigma\le s')$，用 (3)、(5) 得
$$
   \mathcal A B_i
       \le C\alpha\left(p+\sqrt{p}\,s^{-2/5}\sqrt\Delta\right)
       \le C\alpha\Delta s^{16/5}.
$$
这里先用 $U(\sigma)\le U(s)$，再对 $U(s)-v(s)$ 的平方在 $s<\sigma$ 上切到 $P_s$。另一方面两项之和至多为 $\mathbf1_{s<\sigma}U_i(s)$，故按 (4)
$$
       \mathcal A (B_i+D_i)^4\le C\alpha^2/s^2 .
$$
在 $[0,1]$ 取相同定义，下降项用从零起的 (3)。对 $\sigma\le1$ 上的剩余读数，直接对 $U(0)$ 在小概率集上用二阶矩。由条件 Jensen 及零场单窗第四矩有 $\mathbb E U(0)^2\le C$，故
$$
       \mathcal A(B_i+D_i)\le C\alpha\sqrt\Delta,
             \qquad \mathcal A(B_i+D_i)^4\le C\alpha^2 .
$$
其中 $[0,1]$ 上的 $B_i$ 按 $0<\sigma\le1$ 计。

## 合并

用 $\|F\|_2\le \|F\|_1^{1/3}\|F\|_4^{2/3}$，得到
$$
     \|B_i+D_i\|_{L^2(\mathcal A)}
                         \le C\alpha^{2/3}\Delta^{1/3}s^{11/15}
                                 \qquad(s\ge1).
$$
二进求和由末项控制。第一段的上界 $C\alpha^{2/3}\Delta^{1/6}$ 更小。最后在 $t_*<\sigma$ 上再计一次 $U_i(t_*)$，其一次矩至多 $C\alpha$，四次矩至多 $C\alpha^2/t_*^2$。各段读数与末项之和就是 $U_i(0)$，所以
$$
       \|U_i(0)\|_{L^2(\mathcal A)}
             \le C\alpha^{2/3}\left(
                \Delta^{1/6}+\Delta^{1/3}t_*^{11/15}+t_*^{-1/3}
                              \right)
             \le C'\alpha^{2/3}\Delta^{5/48}.
                                                                    \tag{6}
$$
$\Delta\ge1$ 时直接在 (4) 的零场第四矩与一次矩间插值。

最后令 $I$ 的第一座格盒以零点为心，第二座以 $B$ 内一个格点减去 $j$ 为心。取 $C_1=c+2$，使每个 $i\in Q_R$ 上平移后的 $B+i-j$ 都包含于 $I$。平移不变性及非负性使 $\mathbb E K_V(j,f)^2$ 至多为 $C_0^2$ 乘 $\mathbb E K_V(i,b)^2$。在 $Q_R$ 内平均，按 (6) 即得 (1)。

## 三、四分量

当 $N=3,4$ 时，(1) 进一步加强为
$$
       \boxed{\qquad
       \mathbb E K_V(j,f)^2\le C\alpha^{4/3}\min(1,\Delta^{5/9})
                     \le C R^{-13/9}u^{14/9}.
             \qquad}                                               \tag{7}
$$
只需考虑 $\Delta\le1$。这里可以直接在零场的振幅律下做二进分段，终点延长到 $t_{**}=\Delta^{-5/6}$。在整个范围内 $t\|b\|_\infty\le1$，因 $t_{**}\lesssim R^{1/6}$。

事实上[两块比较](../disorder/charge.md#两个平面比较)给零场的整张平面半径表正关联。有限图上每张表的条件角图配分比 $L_t$ 随每个半径增加，条件圆周的单位谐波 $C_k(r,i)$ 与带半径的均值 $m_i^V(t)$ 同样增加。这些读数在真实无场振幅律下先取条件圆周的自由盒极限即可，半径正关联对局部函数按偶周期极限传递。故 $\mathbb E_{P_0} U_i(t)^4\le \mathbb E_{P_t}U_i(t)^4$。对 $-U'$ 无须断言单调，只在[角图微分上界](../disorder/average.md#微分后的路径传播)中对每项 $C_3(r,i)^{4/5} C_4(r,i)^{1/5}$ 用同一比较，再照 (3) 以当前场的同号腿估计。因此
$$
           \mathbb E_{P_0}[-U'(t)]\le C t^{1/5}\Delta .
$$
在 $s\ge1$ 的二进段只有下降项 $D_i$，不作停止，故 $\mathcal A D_i\le C\alpha\Delta s^{6/5}$，$\mathcal A D_i^4\le C\alpha^2/s^2$。其二阶范数至多是 $C\alpha^{2/3}\Delta^{1/3}s^{1/15}$。$[0,1]$ 段也有 $s=1$ 对应的界。加上末值，再作同样平移，得到 (7)。

## 全部外平面记录的协方差涨落

另有一个任意 $N\ge3$ 的后果。设 $b$ 为上述两盒内任意非负表，逐点至多 $C_0/\sqrt{R^3 X_R}$。则当 $\Delta\le1$ 时
$$
       \operatorname{Var}_{P_0}\, K_V(b,b)
           \le C\Delta\log(2/\Delta).                             \tag{8}
$$
给两张这样的表时可直接用极化得到二者之间的条件二点的方差上界。未要求取到最大值的盒或其它尺度的幂次控制。

只用 $0<t\le1$。此时 $L_t\ge c$，因条件配分比的分子至少为一，分母由全图零场单窗次高斯上界和 (2) 一致控制。由 (3) 有
$$
     \mathbb E_{P_0}[U(0)-U(1)]\le C\Delta,\qquad
         \mathbb E_{P_0}|U(1)-v(1)|^2\le C\Delta .
$$
下降量非负，且至多为 $U(0)=\mathbb E[Z_b^2\mid V]$，故由条件 Jensen 有一致的指数尾。截断到 $C\log(2/\Delta)$ 后即可用一次矩控制下降量的二次矩。这就给 (8)。对给定部分振幅资料的版本，使用条件方差分解。
