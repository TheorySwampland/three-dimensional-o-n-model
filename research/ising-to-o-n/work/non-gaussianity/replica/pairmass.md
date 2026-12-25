# 四分量中两枚外臂保留在同一个二荷表

**研究推导，待复核。** 对[两条外段的密度比 (4)](../stair/outer.md#不截中段的一个额外因子)给出四分量的加强。取有限零场铁磁球面图，单位初始半径，度数及边强有统一上界。普通桥质量 $G(i,j)=\langle z_i\bar z_j\rangle$，$z=s^1+\mathrm i s^2$，令
$$
       H_{ij}=\langle z_i z_j\bar z_w\bar z_f\rangle,\qquad
       K_m(i,j)=\langle z_i^m\bar z_j^m\rangle.
$$
$w,f$ 为两枚非负窗，$i,j$ 为两枚互异格点。用 $\Lambda_{ij}$ 表两臂 $w\to i,\ j\to f$ 的同表测度。两臂读完后的图为 $q$，记 $r=q_i q_j$。$K_{m,q}$ 的自旋含剩余半径。

## 有限图

对固定整数 $m\ge1$，$0\le a\le m$，
$$
        \boxed{\qquad
        \int\frac{K_{m,q}(i,j)}{r^a}\,d(\Lambda_{ij}+\Lambda_{ji})
                   \le C_m H_{ij} K_m(i,j).
             \qquad}                                               \tag{1}
$$
$a=0$ 可取 $C_m=1$。事实上给全部 $m$ 条 $i\to j$ 的桥用一个平面，两个外臂用另一个平面。中间 $m$ 条的全部编号配对正好给 $K_{m,q}$，两外臂的两种配对给 $H_{ij}$。按[共同底表](../traceaxis/color.md#一份公共的底层测度)，在未指定任何桥以前先给出两平面的平方振幅。于是左边在 $a=0$ 时正是同一振幅上两份条件角矩乘积的平均。两者随本块振幅均递增，故由[振幅格条件](../../center-plane/twoblock.md#两个有序测试)得到 (1)。

逆幂沿用[两外段及 $m$ 个中段](../stair/outer.md#不截中段的一个额外因子)的同点计算。完整配对表上，$q_i$ 至少留出 $m$ 份接合和空槽，$q_j$ 同样。两点条件独立，$r^{-m}$ 的条件期望由两点总接合数加一的固定次幂上控。把 $i,j$ 两星的平方半径暂时放大到 $e$ 即可支付，重新对该图用上面的无逆幂式，配分比至多固定常数。每份平衡角荷表 $P(q)$ 在恢复两星时至多再损失固定常数。确实由[固定一处振幅比例 (4)](../traceaxis/slope.md#其余振幅的条件序)，$q_i\partial_{q_i}P\le\int u\psi'(u)\,d\beta(u)\lesssim_m\int\psi(u)\,d\beta(u)=P$，最后一步只用固定次数多项式的范数等价及 $\psi\ge0$。对两处依次积分即得。

## 中段另有命中条件

令 $R_q(i,j)\le G_q(i,j)$ 为加了任意筛选的一条中段桥质量。筛选可在给定两外臂后选择，$0\le J\le1$ 可只依赖两外臂。记
$$
       B_{ij}=\int J R_q(i,j)\,d\Lambda_{ij},\qquad
       D_{ij}=\int J R_q(i,j)\,\frac{K_{2,q}(i,j)}{r^2}\,
                                                   d\Lambda_{ij}.
$$
写 $K_m=K_m(i,j)$。有
$$
 \boxed{\quad
       D_{ij}\lesssim
          \min\left\{H_{ij}K_2^{4/5}K_3^{1/5},\
                                      \sqrt{B_{ij}H_{ij}K_3}\right\}.
       \quad}                                                       \tag{2}
$$
只须在[角步差 (5)–(6)](../stair/outer.md#不截中段的一个额外因子)的 Hölder 中改用 (1)。其中 $G_q^4\le r K_{2,q}$ 和 $K_{2,q}^2 G_q\le rK_{3,q}$ 使两次比较的分母幂都在 (1) 允许范围。也可以将 (2) 中上界使用的 $H_{ij}$ 换成它与 $G(w,i)G(j,f)$ 的较小者。

特别若要求中段碰 $D$ 的外邻，$i,j\in D$，则[中段长返 (1)](hook.md#两条外臂和一段中间路)直接给
$$
          D_{ij}\lesssim H_{ij}
                         \sqrt{ K_3\min(m_i^+(D),m_j^+(D))}.
                                                                    \tag{3}
$$

## 各壳先求普通两访

三维最近邻偶周期磁化率端点，先热力学后格距。取[首达前时间](recordtime.md#任意一层的局部时间)中的 $p<2$、$R$ 及固定倍数盒，$w,f$ 非负，总权至多 $R^A$，$A$ 固定。固定倍数盒内每个 $i$ 及 $d\le R$ 有
$$
              \sum_{0<|j-i|_\infty\le d} B_{ij}
                  \lesssim_\epsilon R^\epsilon d^p H_{ii}
                                          +O_M(R^{-M}).              \tag{4}
$$
确实先去掉筛选，将两外臂和中段顺次连成一条普通桥，积分恢复为先 $i$ 后 $j$ 的两访。将第二个时刻在 $Q_d(i)$ 内求和，按真实路上所有格盒的一致时间界可用 $C_\epsilon R^\epsilon d^p$ 乘第一次时间。最后 $\int T_i\,d\mu_{w,f}=H_{ii}/2$。例外上只用确定的 $O(d^3)$ 即可。这里不要求 $i$ 远离端窗。

例如 $R$ 为宽纪录，$w,f$ 是[长返估计 (4)](hook.md#三维的真点费用)中的普通窗，则 $H_{ii}\lesssim b_R$。对二进壳 $d/2<|j-i|_\infty\le d$ 在 (2) 先用 Cauchy 再用 (4)，得到
$$
     \sum_{j\ {\rm 在壳中}}D_{ij}
      \lesssim_\epsilon R^\epsilon
            \left(b_R d^p\sum_{j\ {\rm 在壳中}}
                               H_{ij}K_3(i,j)\right)^{1/2}
                        +O_M(R^{-M}).
$$
此处只有零间距的 $H_{ii}$ 已直接换成 $b_R$。较远的 $H_{ij}$ 仍需在求和时控制。
