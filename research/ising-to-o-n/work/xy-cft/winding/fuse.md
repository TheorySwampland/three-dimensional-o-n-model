# 完整小盒中的两枚同号腿与任意弱外端

**条件推导，待复核。** 三维最近邻临界自由 XY 在 $\beta_\chi$。只假设[非零全格距磁场极限](../normalization.md)。用 $g_s=G_\infty(se_1)$，$b_s=\sqrt{K_\infty(se_1)}$，$d_s=b_s/g_s$。在有限自由子图完整保留 $Q_{Ls}$ 内的原边，$L$ 为充分大的固定常数。其余允许任意削弱、删点、逐点平方半径 $q\le1$，腿和边都带实际振幅。该图的真实复荷矩写作 $C$，$G(u,i)=C(u-i)$。令
$$
     F=Q_s,\quad N=|F|,\qquad
     U(i,j)=C(u+v-i-j),\qquad H(i)=U(i,i).
$$
两端 $u,v$ 可重合，可为任意外端。结论对端点作任意非负联合求和也成立。

## 结论

有
$$
             \boxed{\qquad
        N^{-2}\sum_{i,j\in F} U(i,j)
                       \le \frac{C}{d_s N}\sum_{i\in F} H(i).
                \qquad}                                           \tag{1}
$$
无需把右侧换成全格上界，特别在两根外腿只能经极弱入口传入时仍是相对的估计。换言之，在这张图上，以 $w=\mathbf1_F/(s^3\sqrt{g_s})$ 作为纵场，
$$
        C_w(u+v)\ \lesssim\
                \frac1{s^3 b_s}\int T(F)\,d\Pi_{uv}.                \tag{2}
$$
$\Pi_{uv}$ 为本图的实际时间普通桥，质量 $G(u,v)$。若另有[硬端替换的正场压强条件](replace.md#结论)，取 $L$ 充分大并在下式取 $u,v$ 于 $Q_{16s}$ 外，则
$$
        \boxed{\qquad
         \Pi_{uv}\{\gamma\cap Q_s\ne\varnothing\}
             \lesssim \frac1{s^3 b_s}\int T(Q_{16s})\,d\Pi_{uv}.
             \qquad}                                              \tag{3}
$$
这允许在先读两端的任意真实前缀后使用，只需此前没有改变完整邻域。式 (3) 的附加条件也可取标准柱曲率有界及[整格正场压强](pressure.md)。

## 内盒有足够多的三点下界

先设 $s$ 充分大。在 $F$ 中所有 $i$ 都有
$$
          G(u,i)\ge c\,\overline G,\qquad
                  \overline G=N^{-1}\sum_{z\in F}G(u,z).           \tag{4}
$$
由[任意远端的点下界 (2)](../amplitude/point.md#三维窗)。全体点均可保留，因 $i,j\in F$ 时
$G_\infty(i,j)-G(i,j)\le C g_{\lfloor Ls/4\rfloor}$
由[保留软端占据](../arm/transfer.md#保留软端占据)的留盒路径比较，$L$ 充分大即可。若 $\overline G=0$，则 $U$ 恒零，由分量总荷守恒即知。下设 $\overline G>0$。

固定小常数 $\delta>0$。每个 $i\in F$，除至多 $\delta N^2$ 对 $(z,t)\in F^2$，有
$$
             H_{zt}(i):=C(2i-z-t)\ge c_\delta b_s g_s .            \tag{5}
$$
关键是保留给定的 $i$。取完整自由盒 $\Lambda=Q_{\lfloor Ls/2\rfloor}$ 和 $F'=Q_{2s}$。由[全格的分离三点下界](../../embedding/association/harmonic-bridge.md#结论)，$H^\infty_{zt}(i)\ge 2c_\delta b_s g_s$ 在 $i,z,t\in F$ 两两距离至少 $c'_\delta s$ 时成立。取 $c'_\delta>0$ 足够小可使所排除的配对至多 $\delta N^2/2$。由正规变化，全格下界所需的二荷历史由任一固定 $D_2<\rho<3$ 提供。

有 $\eta_L\to0$ 使所有充分大 $s$ 上
$$
  \sum_{i',z',t'\in F'}
      [H^\infty_{z't'}(i')-H^\Lambda_{z't'}(i')]
                         \le C\eta_L N^3 g_s b_s .                  \tag{6}
$$
确实 $H^\infty_{z't'}(i')$ 是 $\Pi^\infty_{z't'}$ 上 $2T_{i'}$ 的积分。保留完全不出 $\Lambda$ 的路径时真空配分比在自由子图只增，故对 $i'$ 求和后，差至多为 $2T(F')$ 在出盒路径上的积分。对 $z',t'$ 取均匀平均，这些路径的质量至多 $C g_{\lfloor Ls/8\rfloor}$，而 $T(F')^2$ 在全部路径上的积分至多 $C g_s (N b_s)^2$，见[软端占据 (4)–(5)](../arm/transfer.md#保留软端占据)。Cauchy 及 $g$ 的正规变化即得 (6)。可先用有限大盒，最后传极限。

对固定的 $i$，每个 $a\in F$ 都可用在当前图中保留的 $\Lambda-a$，所以
$$
  H^\infty_{zt}(i)- H_{zt}(i)
      \le H^\infty_{z+a,t+a}(i+a)-H^\Lambda_{z+a,t+a}(i+a).
$$
对 $z,t,a\in F$ 求和，右端各三元组不重复。由 (6) 取 $L$ 足够大即得 (5)。

## 背景开迹的一行

令 $G_i=G(u,i)$，$W_z(i)=C(2i-u-z)$。对每个 $i$ 存在 $E_i\subset F$，$|E_i|\ge3N/4$ 满足
$$
       W_z(i)\ge c b_s G_i,\qquad G(i,z)\le Cg_s
                        \qquad(z\in E_i).                            \tag{7}
$$
事实上先删去距 $i$ 小于小固定倍 $s$ 的点，损失不超过 $N/10$，其余具有第二式。由[同号三角](../../large-charge/collisionlimit.md#两条格点比较)，
$$
       H_{zt}(i)G_i\le W_z(i)G(i,t)+W_t(i)G(i,z).
$$
故剩余点中若有两点不满足 (7) 第一式，它们组成的对必为 (5) 例外。取 $\sqrt\delta\le1/10$ 即够。

在背景 $u-i$ 上从 $v$ 指向 $i$，依[一访、二访和 Cauchy (5)](../pole/split.md#二荷纪录处的一段)，
$$
 \begin{aligned}
  \left(\sum_{z\in E_i} U(i,z)\right)^2
     &\le 4H(i)\sum_{z,t\in E_i}
          U(i,z)\frac{C(u+z-i-t)}{W_z(i)}\\
     &\le \frac{C N}{d_s}H(i)\sum_{z\in E_i} U(i,z).
 \end{aligned}                                                      \tag{8}
$$
两项中外端振幅一致，也可先吸入边强，末后乘回。最后一步用 (7) 及
$$
       C(u+z-i-t)\le G_i G(z,t)+G(u,t)G(i,z).
$$
对 $t$ 求和，首项至多 $C N g_s G_i$，次项由 (4) 同样。于是该行在好集上的和至多为 $C N H(i)/d_s$。

再对 $i,j$ 用[共同锚点三角](../pole/split.md#裂腿三角和短段)
$$
            U(i,j)G(u,z)\le U(i,z)G_j+U(j,z)G_i .
$$
在 $E_i\cap E_j$ 上平均。交集至少有 $N/2$ 点，左侧用 (4)，右侧用 (8)，得
$$
               U(i,j)\le
              C\,\frac{H(i)G_j+H(j)G_i}{d_s \overline G}.
$$
求和即得 (1)。有界的 $s$ 由在完整盒内逐格将 $j$ 移到 $i$ 的[有界荷换位](../../embedding/energy.md#有界电荷的局部换位)吸收。

## 用于软端与硬端

由[软场的直接端腿 (7)](replace.md#每次只保留有明腿直接到达的支撑)，$C_w(u+v)$ 至多为 (1) 左边的 $C/g_s$ 倍。又[沿桥一标](nematic.md#开桥与余表)给 $\int T(F)\,d\Pi_{uv}=\frac12\sum_{i\in F}H(i)$，得 (2)。对于硬端，先用[触及与两枚软腿](replace.md#实际触及)，再在较大一座 $Q_{16s}$ 上用 (1) 即得 (3)。若事先已经从两外端分别读到停时，只要两份前缀尚未进入完整邻域，剩下中段用其真实余表在两个活动端之间读，常数统一，亦可保留只看此前记录的任意非负筛选。
