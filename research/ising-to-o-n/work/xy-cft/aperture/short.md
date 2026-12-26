# 从一个弱根得到任意固定条数的短场路

**条件推导，待复核。** 三维最近邻自由 XY 在磁化率端点 $\beta_\chi$。取[非零全格距磁极限 W](../normalization.md)和[标准柱曲率界 H](../../os/vector/twist.md)。同[接线后直接升阶](multiple.md)一样用双份 Ginibre，这次先在真实到场路上作时间折扣，故最后仍能指定多条路的合计时间。这里的短路指在指定厚环中的实际时间除以 $\Gamma_s=s^3 b_s$ 趋零，$b_s$ 为[全格二荷二点的平方根](../wire/field.md#直接读正场中的一访)。

## 结论

若[正场环检验 U](../winding/replace.md)失效，取[单根纪录](../screening/half.md#假定单根比较有无界损失)的图列、$s\to\infty$、有限正场 $h$、$m=m_h(x)$ 与 $A(s)\to\infty$。记 $1/2<\gamma<\lambda_1$，$\lambda_1$ 是[内外硬端一荷的一致指数](../smoothing/ladder.md)。对任意充分大的固定整数 $K$，置 $r=\lfloor s/K\rfloor$。可在距 $\partial Q_{4s}$ 至多 $2r$ 处选一中心 $c$，将 $J=Q_r(c)$ 缩为一枚自由角 $o$。缩点图用 $*$ 表示，令
$$
                D=Q_{\lfloor s/4\rfloor}(c)\setminus Q_{Br}(c)
$$
其中 $B$ 取充分大的固定整数，选在 $K$ 以前。

对任一正整数 $b$，按 $C_h^*(bo)$ 的真实带场配偶展开，取 $b$ 条从 $o$ 各接至 $h$ 的明路，未归一测度为 $\nu_b$。写 $T_D$ 表示这 $b$ 条路在 $D$ 的合计时间。对任意固定 $z\ge0$，
$$
   \boxed{\quad
       \liminf_{s\to\infty}\int e^{-z T_D/\Gamma_s}\,d\nu_b
                   \ge c_b K^{-(2-\gamma)b^2}.
    \quad}                                                         \tag{1}
$$
因此
$$
   \boxed{\quad
       \lim_{u\downarrow0}\liminf_{s\to\infty}
                         \nu_b\{T_D\le u\Gamma_s\}
                   \ge c_b K^{-(2-\gamma)b^2}.
     \quad}                                                        \tag{2}
$$
见证盒 $J$ 只依赖图、$s,K$，可供所有 $b,z$ 共用。$c_b>0$ 不依赖 $K$。缩点图除 $o$ 外只用原格删弱，接 $o$ 的边按原格边求和。没有给不同路的时间独立性，也没有将真实横路换成某个任意的穿越。

## 先在原图预删

以 $\pi=\mu_{xh,h}$ 表由 $x$ 到全部场的真实横路。总质量为 $m$。用 $O(K^2)$ 座半径 $r$ 的格盒覆盖 $\partial Q_{4s}$，其中至少有一座 $J$ 满足
$$
                  \pi\{\text{命中 }J\}\ge c K^{-2}m.
$$
固定这样的一座。由[实际时间预算 (6)](../screening/half.md#同一条路的覆盖数和点数)，
$$
               \Gamma_s^{-1}\int T_D\,d\pi\le C m/A(s).
$$
这里 $T_D$ 只读当前一条路，$D$ 在该文所用的 $Q_{5s}\setminus Q_{3s}$ 内。取剂量 $v=z\mathbf1_D/\Gamma_s$。

设 $q$ 为原图平方振幅，按[场路和真空圈的预删 (1)–(2)](../pruning/field.md#在真实场中预删)给出被删对象表 $\mathcal D$，余平方振幅为 $p$，$\mathcal E$ 为删表中全部对象避开 $16J$。记这次删表的平均为 $E$。$B$ 充分大时有
$$
 \begin{split}
    E[\mathbf1_{\mathcal E}\,\mu_{xh,h}^p\{\text{命中 }J\}]
       &\ge c\int\mathbf1_{\{\text{命中 }J\}}
                              e^{-v\cdot T}\,d\pi\\
       &\ge c m[c'K^{-2}-C z/A(s)] .
 \end{split}                                                        \tag{3}
$$

在 $\mathcal E$ 内，给这张余图的 $J$ 缩点。由[硬盒的一枚活动腿 (1)](../report/gate.md#保留一枚真标记的估计)和[相对角与一荷 (2)](../../lee/phase/angle.md#定理)，
$$
  \mu^p_{xh,h}\{\text{命中 }J\}
        \le C\,m_J^p(x)\,m_h^{p,*}(o)
        \le C' K^{-\gamma}m\,m_h^{p,*}(o).                         \tag{4}
$$
第一步中硬 $J$ 与 $h$ 的相对曲率受 H 统一上盖。第二步按[一荷留在小盒内的比较 (6)](multiple.md#在一份余图上增加谐波次数)在 $\partial Q_{6s}$ 上预测 $x$，小盒到固定正倍 $s$ 的一荷付 $C K^{-\gamma}$。由 (3)–(4)，每个固定 $K,z$ 有
$$
       \liminf_s E[\mathbf1_{\mathcal E}m_h^{p,*}(o)]
                                  \ge c K^{-(2-\gamma)} .           \tag{5}
$$

## 将受保护的删表移到缩点图

在缩点图的初表 $q^*$ 上用同一 $v,h$ 重新预删，平均记为 $E^*$，余表记为 $p^*$。$o$ 的初平方振幅是一。在 $\mathcal E$ 上，删表可直接在两图间识别，$p^*$ 就是先得 $p$ 再缩点且保持 $o$ 平方振幅一。对每个只读删表的非负函数 $f$ 有
$$
                     E[\mathbf1_{\mathcal E} f]
                               \le C E^*[\mathbf1_{\mathcal E} f].
                                                                    \tag{6}
$$
确实在这个事件上，删去的每条圈和场路都不进入 $16J$。它们的裸权、删除概率、排列因子完全相同，$\exp(-v\cdot p)$ 也相同，因 $v$ 不碰 $16J$。按预删的密度公式，只须比较 $Z_p(h)/Z_q(h)$ 与 $Z_{p^*}^*(h)/Z_{q^*}^*(h)$。两者的比是锁角乘子在初图中的均值除以在余图中的均值。可先把乘子取为 $J$ 内有限强度的星形边，再送硬。按[未动内盒的配分比 (3)](../report/route.md#在较大盒的首次入口改接终点)，分母可由切到 $8J$ 的自由内图下盖，分子在 $8J$ 全正时上盖。这个固定几何的比值由 H 控制。两图在 $16J$ 内相同，原场也只在远处。硬极限消去同一内部星形边的归一因子，因此正是缩点图所需的配分比。这一比较只针对**被删对象**，没有要求新读出的 $b$ 条路避开 $J$。

## 多条路带同一副时间剂量

给定 $p^*$，把场接到一枚共同自由点。先只读角，不计 $o$ 处额外读数振幅，设两端角差的第 $a$ 谐波为 $c_a$。由[双份 Ginibre](../../infrared/charged.md#证明)，
$$
           c_{a+1}c_{a-1}\ge c_a^2 c_1^2,\qquad c_b\ge c_1^{b^2}.
$$
第二式从 $c_0=1$ 逐次取对数求和，端点不连通时右边为零。把 $o$ 的实际振幅 $w=\sqrt{p^*_o}\le1$ 乘回，由 $w^b\ge w^{b^2}$ 得
$$
               C^{p^*,*}_h(bo)\ge [m_h^{p^*,*}(o)]^{b^2}.
$$
按 (5)–(6) 和 Jensen，左侧取 $E^*$ 后的下极限至少是 $c_b K^{-(2-\gamma)b^2}$。

最后在缩点图的预删公式中同时指定 $b$ 对，每对一端 $o$，另一端按 $h$ 求和，测度按实际振幅读取。[实场单腿抽取](../../large-charge/fieldpair.md#实场下的单腿抽取)中同号标签之间不能直配，明腿到场的收缩系数均为一，故
$$
             E^* C^{p^*,*}_h(bo)=\int e^{-v\cdot T}\,d\nu_b .
$$
此处 $T$ 为 $b$ 条路的合计时间，得到 (1)。因 $\nu_b(1)=C_h^*(bo)\le1$，对固定 $u>0$，右侧至多 $\nu_b\{T_D\le u\Gamma_s\}+e^{-zu}$。先送 $s$，再送 $z$ 和 $u$ 即得 (2)。

## 用三半覆盖和原图行和改善幂

在[独立平移的覆盖下界](../screening/translate.md#结论)下，(1)、(2) 右边还可换为
$$
                           c_b K^{-(3/2-\Delta)b^2}.                 \tag{7}
$$
此处调整见证盒的选择。用步长 $r$、半径 $r$ 的格盒覆盖 $Q_{5s}\setminus Q_{3s}$，可以只取接触 $Q_{\lfloor9s/2\rfloor}\setminus Q_{\lfloor7s/2\rfloor}$ 的中心，以保留 $D$ 位于原来的带内。照[三半覆盖 (3)](cover.md#由整条路选出许多覆盖盒)在最初固定多座八倍盒内计数，有
$$
      \sum_J \pi\{\text{命中 }J\}\gtrsim K^{3/2}m.
$$
置 $B_J=K^{-\Delta}+A(s)\sum_{i\in10J}G(x,i)/(m r^3 a_r)$，由[弱端行和 (5)](cover.md#按原图的一行给小盒加权)有 $\sum_J B_J\lesssim K^{3-\Delta}$ 且 $m_J(x)\le m B_J$。故可固定一座 $J$ 满足
$$
                 \pi\{\text{命中 }J\}
                     \ge c B_J K^{-(3/2-\Delta)}m .
$$
在 (3) 中使用这个下界，(4) 的末式改成 $C m B_J m_h^{p,*}(o)$。对固定 $K,z$，(3) 的误差由 $B_J\ge K^{-\Delta}$ 仍可吸收。因此 (5) 的幂改为 $3/2-\Delta$，其余相同。这个版本中 $c$ 离 $\partial Q_{4s}$ 可达 $s/2+O(r)$，仍可取在 $s/4$ 以内，因为前引八倍盒距该面至多 $9\lfloor s/200\rfloor$。不要求在原版同一座 $J$ 上取得较大的质量。
