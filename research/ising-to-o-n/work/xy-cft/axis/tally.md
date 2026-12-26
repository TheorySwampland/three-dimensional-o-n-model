# 离盒递推与短连接段的显式损失

**研究推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$。取[对数阶占据矩](../virial/length.md)的 $A,B,P,f$、$Y_s$ 记号，
$$
        N=2+\log R,\quad E=N+Y_{\lceil R^D\rceil},\quad
        Z=\log E+(1+\log N)^2,\quad H=\exp\sqrt{N Z}.
$$
取充分大的固定 $D$，例如 $10^5$。只假定所取尺度上 $Z=o(\log R)$，故 $H=R^{o(1)}$。本页常数 $C$ 均不依赖 $R$，可逐式增大。允许常数倍扩大及在 $Q_{2R}$ 内平移端窗。取[稀疏点表](weighted.md)的 $x,r,L,n$，管道常数记作 $B_1$，$1\le r\le R^2$，$1\le n\le R^4$。有
$$
 \boxed{\qquad
      F_L(t)\le H^C B_1^2 t^{-3/2} n^{2/3}/r
                                  \qquad(r\le t\le R^8).
        \qquad}                                                      \tag{1}
$$
$$
 \boxed{\qquad
        \sum_{y\in L}\sum_{z\in x+Q_{R^8}}U_{xyz}
               \le H^C B_1^2 n^{2/3}/r .
       \qquad}                                                       \tag{2}
$$
因而除 $O(H^{-1})$ 质量，任意两个相遇 $x=A_i=B_j,\ y=A_{i'}=B_{j'}$ 满足
$$
  \boxed{\qquad
       \min(|i-i'|,|j-j'|)\ \ge\ H^{-C}|x-y|_\infty^{3/2}.
    \qquad}                                                         \tag{3}
$$

## 每次递推只付 $\exp(C Z)$

写 $A_0=B_1^2 n^{2/3}/r$，$16r\le s\le c_0t$。先沿用[六面各取一柱](weighted.md#对六面各取一根柱)的有界分批及相同的柱 $D_s$。有
$$
       \sum_{y\in L}\big[K(x-y)-K^{D_s}(x,y)\big]
                        \le e^{C Z} A_0 s^{-3/2},
       \qquad
       \sum_{y\in L} K(x-y)\le e^{C Z} A_0 r^{-3/2}.                 \tag{4}
$$
首式按[单轴平滑 (3)–(5)](../drift/fiber.md#自由柱的二荷差)。根闭迹出柱至多付 $C\sqrt E\,s^{-3/2}$，由[二阶球谐](../../continuity/real-wick.md#反射图和二阶球谐)和 $K(v)\lesssim E(1+|v|)^{-3}$；展开集的次数在事件上用[对数阶 Hölder](../virial/length.md#管道矩的尺度选择)，付 $e^{C Z} B_1^{1/3} n^{2/3}$ 乘该事件质量加任意小的 $R^{-100}$。原像数至多 $B_1$。沿轴以 $O(\log R)$ 次多项式逼近到 $R^{-100}$ 后只损失对数的固定幂，短轴也只需补同样因子。第二式用 $|L|^{1/3}\lesssim B_1^{1/3}r^{1/2}$ 即可。

现在用[远墙删除 (3)](slab.md#截断远墙且先缩图)，在 $|v-x|\le R^{400}$ 内该文 (4) 可直接取 $C\sqrt E(t+|v-x|)^{-3/2}$，更远处用截断面 $S$ 只有 $O(t^2)$ 个点。根闭迹到达其中单点 $w$ 的质量为 $K(v-w)$，见[单访恒等式 (6) 的证明](../../large-charge/twotrail.md#单点次数与访问概率)，由 $K\le G^2$ 和红外至多为 $C|v-x|^{-2}$。故在该文 (3) 中，乘次数积分的 $O(|v-x|^{-2})$ 上界后求和得 $O(t^2 R^{-400})$，再乘 $n$ 仍是 $O(R^{-100})$。这也给出 (3) 取无限柱极限所需的支配。在 $d=2^jr,\ j\ge1$ 的壳、$h=\min(s,d)$，由对数阶管道矩将[小图出盒 (6)](weighted.md#递推)改成
$$
       \sum_{y\in L}\int N_{\{d\le|v-x|<2d\}}\,dQ^{D_s}_{xy}
          \le e^{C Z} h^{3/2}
                     [F_L(h/2)+R^{-80}].
$$
这里乘事件质量后仍保留 $e^{C Z}$，因为次数矩的阶数至少为 $\log R$。最内盒由 (4) 及同一个 Hölder 界直接给 $e^{C Z}A_0$。几何壳数 $O(N)$ 可吸收。对各截断面相加，每批的
$U(t)=t^{3/2}F_L(t)/A_0$ 满足
$$
     U(t)\le e^{C Z}\left[(t/s)^{3/2}
                           +\sup_{r\le u\le s} U(u)\right].         \tag{5}
$$

取 $s=\lfloor t/H\rfloor$，在 $t\le32Hr$ 时用 (4) 的直接界 $U(t)\le e^{C Z}H^{3/2}$。总层数 $O(1+N/\log H)$，故
$$
     U(t)\le H^{3/2}\exp\{C Z(1+N/\log H)\}\le H^C .
$$

这证明 (1)。再用[两臂切口 (1)](../drift/triangle.md#两处时间切口)计数，在全格每一壳取 $h=d$，所得的 $F_L(d/2)$ 用 (1) 即证 (2)。

## 逐时刻的二访

现取 $x$ 和整张表均在 $Q_{R^2}$。由[一张表上的二访 (2)](../drift/short.md#一张点表上的二访)同一分解，
$$
   \sum_{y\in L}\mu_{ff}\{\text{同时访问 }x,y\}
      \le H^C R^{-3/2}
          \left(\frac n{(r\wedge R)^{3/2}}
                        +\frac{B_1^2 n^{2/3}}r\right).
                                                                    \tag{6}
$$
具体地，对两端 $i,j$ 按窗作单位质量平均。由[逐腿反射 (1)](../../large-charge/pointmirror.md#反射和链)，
$$
       \langle z_z^2 \bar z_i\bar z_j\rangle
          \lesssim \sqrt{G_{zi}G_{zj}}\,
             \big(\sqrt{k(\lfloor |z-i|/8\rfloor)}
                  +\sqrt{k(\lfloor |z-j|/8\rfloor)}\big),
       \qquad k(d)=K(de_1) .
$$
Cauchy 配合窗内 $G$、$k$ 的平均各为 $O(a_R)$、$O(E/R^3)$，乘回磁单位得
$\langle z_z^2\bar Z_f^2\rangle\le C\sqrt E R^{-3/2}$。这里窗离 $z$ 任意远也适用，因两种轴值均单调。

于是[局部协方差 (4)](../drift/triangle.md#先取全部相邻位置的和)按对数阶盒内矩改得对任一半径 $w\le R$ 的盒至多为 $e^{C Z}R^{-3/2}w^{3/2}$。同文从行和到点值的多项式逼近只付 $\log R$ 的固定次幂，取 $w=r\wedge R$ 得 (6) 第一项。在[三段成圈 (3)](../drift/triangle.md#两处时间切口)的和中，$x+Q_{R^8}$ 内用上述单访与 (2)，外部用
$$
    U_{xyz}\lesssim K(x-z)\lesssim |x-z|^{-2},\qquad
    \langle z_z^2\bar Z_f^2\rangle\lesssim a_R^{-1}|x-z|^{-2}
                  \lesssim R^3 |x-z|^{-2}.
$$
首式由三点轮换及 $T_y\le1$，次式用复 Wick 及红外，故尾项每点至多 $C R^{-5}$，已计入 (6)。

最后按[全部中尺度的步数](../drift/short.md#从点表到全部时刻)固定第一桥和步号 $i$。取两桥均在 $Q_{RH}$ 内且满足[管道范数 (1)](../virial/length.md)，代价 $O(H^{-1})$。固定二进档 $r\le|x-y|<2r$，将 $|i-i'|<(2r)^{3/2}H^{-C_1}$ 的第二位置按时刻列入 $L$。非空表有
$$
        n\lesssim r^{3/2}H^{-C_1},\qquad B_1\le e^{C Z}.
$$
半径超过 $4RH$ 的管道由整桥到达总数 $e^{CZ}(4RH)^{3/2}$ 支付。给定第一桥，用未限制第二桥的质量代入 (6)，再对第一桥的全部步号及二进档求和，代价至多 $H^{C-2C_1/3}$。取 $C_1$ 充分大并交换两桥，即得 (3)。
