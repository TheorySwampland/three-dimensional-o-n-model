# 硬端下凸包保留每一份磁荷增量

**原格条件推导，待复核。** 三维最近邻自由 XY 在磁化率端点 $\beta_\chi$，假设[非零全格距磁极限 W](../normalization.md)和[标准柱曲率一致界 H](../../os/vector/twist.md)。写 $\lambda_j$ 为[两硬端的最优一致指数](../smoothing/ladder.md)，$p_j$ 为[全格磁团的极限主幂](../multiplication/exponent.md)。置
$$
          d_j=\lambda_j-\lambda_{j-1},\qquad
          a'_j=p_j-p_{j-1}\qquad(j\ge1),
             \qquad \lambda_0=p_0=0 .
$$
保留 $a_r=\sqrt{G_\infty(0,re_1)}$ 表示一荷单位。$G_\infty$ 为无场点积。已知 $p_j$ 凸，$\lambda_j\le p_j$，$\lambda_j/j\to\infty$。这里不要求 $\lambda_j$ 凸。

## 增量与重数

对任意 $k,m\ge1$，
$$
   \boxed{\qquad
       d_k<a'_m\quad\Longrightarrow\quad d_{k+1}\le a'_m .
    \qquad}                                                        \tag{1}
$$
更一般地，对 $k\ge0$、$1\le l\le m$ 和任意 $x,y>0$ 有
$$
 \boxed{\quad
   \min_{0\le i\le k\wedge l}
       \left[
       x(\lambda_{k+l-i}-\lambda_k+p_{m-l+i}-p_m)
        + y(\lambda_{k-i}-\lambda_k+p_{m-l+i}-p_{m-l})
       \right]\le0 .
  \quad}                                                           \tag{2}
$$
与[硬端上的一枚或两枚普通腿](../report/increment.md)相比，此处从 $m$ 枚外腿中只移动 $l$ 枚，其余 $m-l$ 枚留在更外一层。$l=1$ 即为 (1)。

若 $a'_{m-l+1}=\cdots=a'_m=q$，令 $k$ 为 $\lambda_n-nq$ 在 $n\ge0$ 的**最后一个**最小点，则
$$
  \boxed{\quad k\ge l,\qquad
        \lambda_{k-j}-(k-j)q=\lambda_k-kq\quad(0\le j\le l).
   \quad}                                                          \tag{3}
$$
确实在 (2) 中两括号都是以 $k$ 为基点的差，均不小于零。第一括号取等必须 $i=l$，于是第二括号也为零。换成相同增量段的每个较短后段再作一次即得 (3)。

等价的凸分析表述中，令
$$
   D(\theta)=
      \sup_{n\ge0}(n\theta-\lambda_n)
                   -\sup_{n\ge0}(n\theta-p_n).
$$
则 $D$ 非负、凸，且为分段线性函数。确实两项在每个紧区间都只需有限多个 $n$。第二项的导数每跳 $l$，在同处第一项的导数至少跳 $l$，因为导数跳量是最后和最先的两个最小点之差。这也说明 $\lambda$ 下凸包的斜率按横向长度计，包含整个物理增量多重集。仅凭凸分析表述不主张能恢复 (3) 中原序列各中间点的取等。

## 一批磁腿在两个地方终止

用 $C$ 表无场全格复荷矩。以下用 $r\ll t\ll R$，先将三个半径按固定充分大的倍率同时送至无穷。取 $U$ 为 $Q_r(4re_1)$ 上均匀概率；$V$ 为 $Q_{\lfloor\eta t\rfloor}(2te_1)$ 上均匀概率；$W_0$ 为 $Q_{\lfloor\eta R/8\rfloor}(\lfloor R/4\rfloor e_1)$ 上均匀概率。$\eta>0$ 固定充分小。窗标签每次独立重取。写 $b=m-l$，$g_t=a_t^2$。有
$$
 \liminf
       \frac{C(mU-lV-bW_0)}{a_r^m a_t^l a_R^b}
                \gtrsim (r/t)^{p_m}(t/R)^{p_b}.                    \tag{4}
$$
右式及以下倍率式的右侧用所取的极限半径比。比较常数可依赖 $m,\eta$，与两个大倍率无关。

用 $P$ 表 $mU$ 的实际点表，$Q$ 表 $lV+bW_0$ 的实际点表。设 $T,S$ 是各有 $m$ 枚标签的两份独立 $V$ 样本，均独立于 $P,Q$。写
$$
        B=E_{P,T} C(P-T),\qquad
        D=E C(bV-bW_0),\qquad D=1\text{ 若 } b=0 .
$$
右式 $D$ 的窗也按独立取样计算。由[一端缩宽的双向常数 (1)](../multiplication/lower.md#一枚中介窗给全部同号团的统一下界)，
$$
 \lim \frac B{(a_r a_t)^m}\asymp(r/t)^{p_m},\qquad
 \lim \frac D{(a_t a_R)^b}\asymp(t/R)^{p_b}.                         \tag{5}
$$
确切地说，平移到内窗中心后，两处镜距分别为 $t-2r$ 与 $R/8-t$，与 $t,R$ 固定倍可比。负窗改成与该镜距相配的固定小比例窗，用[任意同号团的外模板比较 (2)](../winding/template.md#不用正场检验的任意同号内团与远磁模板比较)，故每次只有固定几何常数。第二处的内窗半径是 $\lfloor\eta t\rfloor$，其磁单位按正规变化换回 $a_t$。取整不影响极限。

对任意具体的 $T$，
$$
           E_P C(P-T)\lesssim B,\qquad
           E_Q C(Q-T)\lesssim g_t^l D.                             \tag{6}
$$
第一项用同一外模板，若 $T$ 各点相隔至少 $\delta t$，则还有反向，常数可依赖 $\delta$。第二项先给 $l$ 枚 $V$ 的实际配偶，它们各接到 $T$ 中不同的负标签。按[保留配偶后分组](../stress/ring.md#保留真实配对)，每枚平均给 $C g_t$，因其二点行和受全格上盖。余下 $b$ 枚 $T$ 可由[同侧逐腿换宽 (1)](../twoleg/width.md#一根内腿)换回 $V$ 平均，给 $C_b D$。

反过来有 $E_{Q,T} C(Q-T)\gtrsim g_t^l D$。将 $T$ 中前 $l$ 枚标号同 $Q$ 的 $l$ 枚 $V$ 配成 $l$ 对独立取样的中性标签。每次用一份余弦的 Ginibre 比较，交换该对的两个样本不改分布，所以两个方向平均相等。每对至少给 $G_\infty(V,V)\gtrsim g_t$。由 (6) 第二项，取固定小 $\delta>0$ 即可在 $T$ 分离的部分保留上述下界的一半，遂有
$$
        E C(P-T)C(Q-T)\gtrsim B g_t^l D .
$$
代入[定向数 Gram 公式 (1)](../pole/gram.md#有限图内积)，向量 $N_{P-Q},N_{P+Q-2T}$ 的内积式适用于任意同长表。连同 $P,Q$ 的独立平均对 $T$ 的向量平均取 Cauchy，
$$
   (B g_t^l D)^2
        \lesssim E C(P-Q)\ E[C(T-S) C(P+Q-T-S)] .
$$
第二因子中按 $P,Q$ 的实际负配偶分组，再用 (6) 于 $T,S$ 的任意重分组，至多为 $C B g_t^l D\,E C(T-S)\lesssim B g_t^{l+m}D$，最后一步用复 Wick。因此 $E C(P-Q)\gtrsim B D/g_t^b$。结合 (5) 正是 (4)。

## 只翻中间窗的标签

取 $s\ll r$，将 $A=Q_s$ 和 $B_0=\partial Q_R$ 分别锁成各自的自由角，记作 $C^*$。可在全格先给有限星形边，送至锁定后外侧不再影响内部。令 $W_k(s,R)=C^*(kA-kB_0)$。在两份定向表上，照[只移动一组标签 (5)](../report/increment.md#只把第二份的外腿移走)的证明，只翻由 $lV$ 标号引出的差荷轨道，得
$$
 \begin{split}
 W_k(s,R) C(mU-lV-bW_0)
     &\le W_k(s,R) C^*(mU-lV-bW_0)\\
     &\le \sum_{i=0}^{k\wedge l}\!
          {k\choose i}{m\choose l-i}
          C^*\big(kA+(l-i)U-lV-(k-i)B_0\big)\\
     &\hspace{37mm}{}\cdot C^*\big((b+i)U-bW_0-iB_0\big).
 \end{split}                                                        \tag{7}
$$
第一步是 Ginibre。差表 $kA-kB_0-mU+lV+bW_0$ 中指定的 $l$ 条轨道有 $i$ 条接到 $B_0$，其余接到 $U$。按接收标签子集翻号，忘掉轨道，恢复和表即得右边。两份 $U$ 的标号不相交，故在各标签独立求和后仍为乘积。

第一因子除以 $a_r^{l-i}a_t^l$ 后，不超过常数乘
$$
      W_k(c s,\lfloor r/c\rfloor)
      W_{k+l-i}(c r,\lfloor t/c\rfloor)
      W_{k-i}(c t,\lfloor R/c\rfloor) .                            \tag{8}
$$
$c$ 取充分大的固定整数。依次从内向外给定真壳，用[净荷的共同转角 (2)](../wire.md#两张角表的共同转角)。经过 $U$ 和 $V$ 时，各窗先投到自己的分离小壳，全正一臂和同号配对分别付 $C a_r^{l-i}$ 和 $C a_t^l$。这不要求窗中各点分离，$W_0$ 作为谐波时指恒等于一。

第二因子中令 $j=b+i$。对固定倍率先送 $s\to\infty$ 有
$$
 \limsup
  \frac{C^*(jU-bW_0-iB_0)}{a_r^j a_R^b}
       \lesssim (r/R)^{p_j}+(s/r)^{2\gamma},                       \tag{9}
$$
其中 $1/2<\gamma<\lambda_1$。先不锁 $A$。将 $W_0$ 窗内的全部负腿给定一座与 $U,B_0$ 分离的邻近壳后换成条件预测，模至多 $C_b a_R^b$。锁定的 $B_0$ 仍是自由角，故外部可用[任意铁磁续接 (1)](../screen/period.md#单镜范数给周期二点及任意远端铁磁续接的上界)于 $U$，尺度取 $c_0R$，$c_0$ 充分小。若 $j>0$，起始尺度 $2r$ 的预测至多 $C_j a_r^j$。任取 $\alpha>p_j$，余下只须上盖
$$
      \max_{4r\le v\le c_0R}
           (v/(c_0R))^\alpha N_j(v,r)/a_r^j ,
$$
$N_j$ 是[同号团的单镜范数](../twoleg/width.md#两团的后果)。该最大值的上极限至多 $C_j(r/R)^{p_j}$。事实上先固定两个倍率，将 $v$ 按相邻因子二分档，各档用最短镜距的范数上盖。在 $v/r$ 有界时用普通 Wick，其余用 (5) 所引文的 $A_j^*(v/r)\asymp(r/v)^{p_j}$。只有有限多个固定倍率取极限，各档几何上界统一，且 $\alpha>p_j$。$j=0$ 直接用一。

恢复 $A$ 时用[恢复小盒的费用](../smoothing/ladder.md#恢复小盒的费用)。具体地，在只锁 $B_0$ 图上把锁 $A$ 的密度归一化，其在 $Q_{2r}$ 外的条件均值与一的差的一阶绝对矩至多 $C(s/r)^{2\gamma}$。两座窗及其各自的小壳均可留在 $Q_{2r}$ 外，且给出两壳以后窗内条件独立。故先换为两座预测再付密度误差，即得 (9)。

## 回到一致指数

固定大整数 $M$，取 $R=Ms$，$r=\lfloor s M^{1-x-y}\rfloor$，$t=\lfloor s M^{1-y}\rfloor$，$x,y>0$ 可同倍缩小。对每个 $M$ 有
$$
            \limsup_{s\to\infty} W_k(s,Ms)\ge M^{-\lambda_k}.        \tag{10}
$$
否则对充分大的 $s$ 有严格更好的幂，按[硬壳串联 (3)](../wire.md#两张角表的共同转角)在整数倍率 $M$ 上反复使用，起始有界段和末端不足一档只付固定常数，即与最优一致指数矛盾。补齐不整倍率时可用径向单调，也可直接在末段用谐波至多一。

现在把 (4)、(8)、(9)、(10) 代回 (7)。先取 $x,y$ 的共同倍数充分小，使 $2\gamma(1-x-y)>(x+y)p_m$，以吸收 (9) 的接线误差。每一项除掉磁单位，与 $M^{-\lambda_k-xp_m-yp_b}$ 相比，多出的下降幂恰是
$$
        x(\lambda_{k+l-i}-\lambda_k+p_{b+i}-p_m)
                  +y(\lambda_{k-i}-\lambda_k+p_{b+i}-p_b),
$$
其中 (8) 用一致指数时容许任意小的额外幂损失。若全部严格为正，先固定足够小的损失，再让 $M\to\infty$，即与 (7) 矛盾。这给出 (2)。该论证只在磁团上使用固定倍率的格距极限；对两硬端始终使用一致指数。
