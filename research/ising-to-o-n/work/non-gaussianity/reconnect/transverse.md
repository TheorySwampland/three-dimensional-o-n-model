# 两枚内根到远窗时实际时间和横向二次读数的高矩

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，固定有限整数 $N\ge3$，取[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 的平移不变态，假定 $\limsup Rg_R>0$。采用[两臂时间](clock.md)的 $z=s^1+\mathrm i s^2$、$V(F,G)=\langle z_F\bar z_G\rangle$、$g_t=V(0,te_1)$、$b_t^2=\langle z_0^2\bar z_{te_1}^2\rangle$。所有固定格点和窗读数先取偶周期热力学极限。对路径高矩可取上极限。

## 结论

给充分大的二进半径 $t$，令 $P$ 为支在 $Q_{t/1000}$ 的任意格点概率。取 $H$ 为正壳 $v_R$ 的非负组合，所有 $R\ge 32t$ 且组合系数和有界。这里取有限组合即可，常数不看项数和最大半径。允许每枚壳另除以其有统一下界的规范 $V(0,v_R)$，如[同点二次插入](../positive/jet.md#二进段内的格点平均)的 $H=U+W$。在
$$
             B_t=\{i:t/4\le |i|_\infty\le 2t\}
$$
上取任意实权 $|a_i|\le1$，写 $\lambda_i=a_i/(t^3b_t)$，盒外取零。令 $\Pi$ 表同一张图上两条指定 $P\to H$ 的普通桥测度，只除一次真空配分，质量 $\langle z_P^2\bar z_H^2\rangle/2$。记实际时间为 $T_i^1,T_i^2$，$q_i=1-T_i^1-T_i^2$。

对 $p\ge1$ 固定、$L$ 为任一实对称无迹矩阵，有
$$
     \boxed{\quad
       \int\left[
          \left(\sum_i|\lambda_i|(T_i^1+T_i^2)\right)^p
            +\left\langle
                  \left|\sum_i\lambda_i\,s_i^{\mathsf T}L s_i\right|^p
                                   \right\rangle_q
           \right]d\Pi\ \lesssim_{p,L}\ 1 .
          \quad}                                                     \tag{1}
$$
余图的 $s_i$ 包含实际剩余半径 $\sqrt{q_i}$。另取 $\mathcal Y$ 为平面以外任一部分真实分量的观察，至少含下式所取的 $s_i^3$，令
$$
      F_H=\mathbb E[z_P^2\bar z_H^2\mid\mathcal Y],\qquad
      B=\sum_i\lambda_i\big((s_i^3)^2-1/N\big).
$$
给定全部横色以后，展开平面角得到 $F_H\ge0$，故取任一子观察仍然如此。则
$$
      \boxed{\qquad
          \mathbb E\,F_H |B|^p\lesssim_p1 .
              \qquad}                                               \tag{2}
$$
可把单轴换成任意几个横轴的和。在额外的壳上可用不同窗、不同权。只要同一 $P,H$ 和同一 $\mathcal Y$ 满足各层的条件，将各层的 $B$ 按绝对值系数和不超过一作线性组合，(2) 对组合仍成立，直接用凸性即可。一般没有将 $F_H$ 再除以其期望。

## 内外各有一组同号腿

先证一个[弱端逐腿界](../arrival/remote.md#任意固定数目的同号远腿)的延伸。以 $P'=\sqrt t\,P,\ H'=H/\sqrt t$ 作两类特殊普通窗。取 $k$ 枚正二荷和 $k$ 枚负二荷，位置 $x_j\in B_t$，记为 $D_j$，允许重合。令 $d_j$ 为到最近另一枚标记的最大范数距离，截到 $[1,t]$。则任意固定 $1<\rho<3/2$ 有
$$
      \left\langle z_{P'}^2\bar z_{H'}^2\prod_{j=1}^{2k}D_j\right\rangle
                    \lesssim_k b_t^{2k}\prod_{j=1}^{2k}(t/d_j)^\rho .
                                                                    \tag{3}
$$
这里两组特殊窗分别同号，允许 $V(P',P')$ 及 $V(H',H')$ 都很大。

核对[将普通窗当作单腿](../offdiagonal/window.md#把窗当作单腿)的递推。给 $P',H'$ 每根孤腿的权均取一。以 $x$ 为二荷中心，内部的 $y$ 为其它中心或辅助位置。取辅助点到本中心的距离不超过 $d_j/100$，因此所有这些内部位置仍与两种窗分别有正比例间隙。用 $K_{vw}(x)=\langle z_x^2\bar z_v\bar z_w\rangle$，令 $J$ 为 $P'$ 或 $H'$，有
$$
 \begin{gathered}
     V(P',H')\lesssim1,\qquad
        V(x,J)+V(y,J)\lesssim t^{-1/2},\\
     K_{J,J}(x)\lesssim b_t,\qquad
        K_{J,y}(x)\lesssim t^{-1/2} b_{l},
                       \qquad l=1\vee(|x-y|_\infty\wedge t).
 \end{gathered}                                                       \tag{4}
$$
前两项直接用红外二点。后两项用[普通增长 (3)](../twoplane/regular.md#结论)。在 $P',P'$ 的情形费用至多 $C t g_t b_t$。在两枚分别来自 $R\le R'$ 的外壳时，费用至多 $C R R'g_{R'} b_R/t\lesssim b_t$，用了[全部大半径的比较](../plateau/drift.md#全部充分大的半径可用)和 $R b_R\lesssim t b_t$。若另一根是内部 $y$，两类费用分别至多 $C\sqrt t\,g_t b_l$ 和 $C R g_R b_l/\sqrt t$。有界短距时也可直接用普通配对。线性组合按正系数相加即可。

在[原辅助偶极的交换](../../large-charge/tensorhardy.md#从标签交换到逐腿权)中，每根特殊腿在移动到另一表时仍保留自己的符号。若对全表作共轭，两组的符号同时交换，故普通二点配对只需 $V(P',H')$，同一个二荷抽出的两枚特殊伙伴则只需 $K_{J,J}$。内部位置之间的估计、辅助偶极分母及孤腿权均不动。更具体地，正二荷有辅助反腿时先付 $C b_{r_j}$，其中 $r_j$ 为辅助距离。若一枚伙伴为特殊窗，另一枚为内部腿，则 $l\gtrsim r_j$，(4) 最后一项至多是这个价格乘内部腿权。若两枚皆为特殊窗也有 $b_t\lesssim b_{r_j}$。在当前牛顿分支可直接取 $r_j$ 为 $d_j$ 的充分小固定比例，令辅助点沿一根轴，因 $g_r\asymp r^{-1}$。$b_{r_j}\lesssim b_{d_j}\lesssim (t/d_j)^\rho b_t$，无辅助腿的改进因子可并入常数。短中心拆成普通腿，所有费用不变。因此该递推给 (3)。

## 同一份平面矩的两种保留

写
$$
                     D=\sum_i|\lambda_i|z_i^2 .
$$
在 $|D|^{2k}$ 的每份位置上用 (3)。按[最近距离乘积的求和](../arrival/integral.md#在一枚固定位置下求和)，或用[逐腿上界后的求和](../../large-charge/tensorhardy.md#求和与预测)，有
$$
              \left\langle z_P^2\bar z_H^2 |D|^{2k}\right\rangle
                                \lesssim_k 1 .                       \tag{5}
$$
只需 $\rho<3/2$。确实展开每个最近点权为所有其它点的和加常数的上界，每点至多选一条出边。逐叶积分剩下的环用二范数，每枚 $(t/d)^\rho$ 在 $t^{-3}$ 计数下有一致二范数。重合项也用格距一截断。

在 (5) 中先只保留两条 $P\to H$ 各自直接相接，所有二荷留在余图，得到
$$
                 2\int \langle |D|^{2k}\rangle_q\,d\Pi\lesssim_k1 .
$$
平面荷展开每一项都非负，故原 $a_i$ 有号时也可先逐项取绝对值。任一无迹矩阵 $L$ 的读数都是有限个旋转后的平面二荷实部的线性组合。每份余图仍有内部旋转对称，因而得到 (1) 的第二项。

另一种保留是在第一条真实臂上按时间先后作 $2k$ 次切口，依次放负、正二荷交替，第二条仍直接相接。每段恰保留一正一负两枚端。给定各切口位置，指定编号的配对质量就是原两条桥按这个次序的时间积分，由[绝对时间 (4)](../traceaxis/active.md#普通链的绝对时间)。即使同点重复，仍可把停留按先后分成多份，时间的 Jacobian 为一。按位置求和，乘 $(2k)!$ 把有序单纯形送回无序时间幂，故
$$
           \int\left(\sum_i|\lambda_i|T_i^1\right)^{2k}\,d\Pi
            \le (2k)!\left\langle z_P^2\bar z_H^2 |D|^{2k}\right\rangle .
$$
交换两臂并用总质量有界即得 (1) 的第一项。非偶次用上一个大于等于 $p$ 的偶次和质量上界。

## 还原实际横色

对平面外各分量的任意连续读数 $h$ 有
$$
            \langle z_P^2\bar z_H^2 h\rangle
                       =2\int\langle h\rangle_q\,d\Pi .
$$
先对多项式看平面标签不能接向横色，剩余图按实际半径读 $h$，再一致逼近。对 $B$ 而言，在余图中恰有
$$
          B=\sum_i\lambda_i\left((s_i^3)^2-q_i/N\right)
                     -\frac1N\sum_i\lambda_i(T_i^1+T_i^2).
$$
首项是余图无迹二次读数。两项代入 (1) 即得 (2)，未在给定横色时假设普通桥间独立。
