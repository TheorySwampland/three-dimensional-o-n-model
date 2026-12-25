# 先减去一个可预测的一次项，低磁化点留到第二次揭示

**研究推导，待复核。** 取[自适应精确记录](adaptive.md)的易平面图及参数，$N\ge4$。以下第一阶段按固定低密度取记录，并给少量异常点作记号。第二阶段才另外读取这些点的精确坐标。第一阶段的预测不受第二阶段影响。为使这种分工有用，须在估计量中补回一个可预测的一次项，它使[自适应上界 (5)](adaptive.md#把两种密度用于方差)中受 $q/p$ 放大的费用不再乘这个数。

下文只用沿一根实轴作精确记录。除易平面项以外的步骤，在各向同性下可用于 $N=3$，见[三轴下的两种记录](../anisotropy/combine.md#分段所用的两式)。

## 记录顺序

体积 $V$，$M=\mu X_i$，$0<h\le p\le q\le1/2$，$t=h/q$。先独立抽密度 $q$ 的候选集 $C$，取
$$
              a=h\mathbf1+t\mathbf1_C,\qquad \lambda=p/q .
$$
本节先固定 $C$。候选点按确定顺序排列。第一次经过时，在第 $i$ 点之前，用此前记录的精确 $Y$ 及位置计算 $m_i=\langle X_i\rangle$。若 $m_i<l$ 则作记号 $E_i$，其中 $0<l<M/2$。接着不论是否有记号，均按独立概率 $\lambda$ 决定 $I_i=1$ 并读取 $Y_i$，否则 $I_i=0$ 且不读取。故第一阶段实际读数恰为密度 $p$ 的独立记录。

第二阶段按固定次序读取有记号且 $I_i=0$ 的候选点。第三阶段按固定次序读取其余未读候选点，最后补齐非候选点。决定记号时不用候选身份以外的未用随机数，也不用 $a$。在候选点 $i$ 本次**实际**读取之前用上标 $*$ 表示各项，其中
$$
 m_i^*=\langle X_i\rangle,\qquad
 b_i^*=\langle W_i W_a\rangle,\qquad d_i^*=\langle Y_i W_i W_a\rangle,
 \qquad Z_i^*=\langle W_i^2-Y_i^2\rangle+2\langle Y_i\rangle^2 .
$$
在首次经过时，决定 $I_i$ 之前的量仍不带星号。特别 $E_i$ 只用 $m_i$，而 $c_i=d_i/b_i$ 可用候选全集，且 $|c_i|\le1$。

## 一次项的选择

取估计量
$$
   F=\frac1q\sum_{i\in C}
       \left[\mathbf1_{E_i} Y_i^2+
         \mathbf1_{E_i^c}
           \left( 2 c_iY_i+\frac{I_i}{\lambda}(Y_i^2-2 c_iY_i)\right)
       \right].
$$
给定 $C$ 及全表，逐项期望是 $Y_i^2/q$。所以
$\operatorname{Var}_\mu\sum Y_i^2\le \mathbb E_C\operatorname{Var}(F\mid C)$，这是先对候选集用方差凸性，再对指标试验用条件 Jensen。

应用[顺序分部 (1) 至 (4)](triangular.md)，其中 $w_i$ 按实际读取顺序只用到当前记录，记 $R_i$ 为该处的单项散度。在最终的倒推中，先逐点去掉第三阶段，再去掉第二阶段，此时各次序都已由第一阶段决定。之后仍按第一阶段的指标项 $N_i=(I_i-\lambda)\eta_i$ 和已读取点的 $R_i$ 倒推，所以稠密性、正交性及平方下界不变。对前后两个不同位置，早一步的 $w$ 和决定两者顺序的事件都不用后一步的读数，故不产生额外导数。

与 $R_i$ 配对时，除 $2/q$ 和散度的系数 $\bar b_i w_i$ 外，来自 $F$ 的导数为
$$
 \begin{cases}
      Y_i, & E_i,\\
      c_i+\lambda^{-1}(Y_i-c_i),& E_i^c,\ I_i=1,\\
      c_i,& E_i^c,\ I_i=0 .
 \end{cases}                                                        \tag{1}
$$
确实在第一阶段读取时，先给定全表及该次历史，未来项的指标平均后成为单独的 $Y_j^2/q$，所以不需微分未来的 $c_j,E_j$。在第二、三阶段读取时所有指标及系数均不读本点。与 $N_i$ 的配对只留当前一项，平方费用至多 $C/(q^2\lambda)$ 每个候选点。

在 $E_i^c,I_i=1$ 时，(1) 按单点的 $b_i(y)$ 加权均值为 $c_i$，不乘 $\lambda^{-1}$。故[单点加权不等式 (3)](triangular.md#单点加权不等式)中的第一项乘 $\lambda^{-2}$，第二项不变。$E_i^c,I_i=0$ 时只需质量项，费用为 $c_i^2 b_i^*/t$，在给定首次经过的历史及 $I_i=0$ 后，$b_i^*$ 的条件均值仍是 $b_i$，条件期望的塔式适用于第三阶段的实际揭示顺序。$E_i$ 上以实际读数前的带星号量直接用同一单点不等式。

以下用 $\mathbb E_\circ$ 表示按 $i$ 平均，每一项在给定 $i\in C$ 时取期望。令 $B=(hM/V)\operatorname{Var}_\mu\sum Y_i^2$。合用顺序分部的平方下界、Cauchy 和上述稠密性，有
$$
 \begin{aligned}
  B\le C M\bigg\{\frac h p+
       \mathbb E_\circ\bigg[
       \mathbf1_{E_i^c}\left(\frac{t b_i^2/\lambda}{m_i^4+t b_i}
                                    +\frac{d_i^2}{b_i}\right)
         +\mathbf1_{E_i}\left(
                \frac{t(b_i^*)^2}{(m_i^*)^4+t b_i^*}
                               +\frac{(d_i^*)^2}{b_i^*}\right)
                           \bigg]\bigg\}.                            \tag{2}
 \end{aligned}
$$
特别只有无记号的第一项还须支付 $1/\lambda$。

## 两阶段的有效信息

记 $d=\mathbb E_\circ\mathbf1_{E_i}$，假设 $\max(s,h)\le p^\eta$、$p\le M^{4+\eta}$，$\eta>0$ 固定。以下容许对数或任意小幂的损失。对任何固定 $\epsilon>0$，在体积趋于无穷时，
$$
            d\le C_{\epsilon,\eta}p^{1-\epsilon}M^{-4}+o_V(1).
                                                                    \tag{3}
$$
这是[精确记录](precise.md)对第一阶段的应用，用块平均及阈值 $M/2$ 的[后验尾](adaptive.md#从最终记录回到每一步)。因为第一阶段的完整数据是独立密度 $p$ 的精确记录，估计中不含 $q$。

置
$$
             v=p+q\sqrt{\max(d,p)} .
$$
对没有记号时的第一次历史，或有记号时的实际读取前历史，以下分别用 $b=p$ 或 $b=v$ 计费。对 $D=X,Y,W^2-Y^2$，对任一 $0<a_0\le1$，有
$$
       \mathbb E_\circ\big[
        \mathbf1_{\mathcal I}\mathbf1_{\{|\langle D_i\rangle-\mu D_i|>a_0\}}
                    \big]\le C_{\epsilon,\eta}p^{-\epsilon}
                                 b\,a_0^{-4}+o_V(1).                \tag{4}
$$
其中 $\mathcal I$ 相应取 $E_i^c$ 或 $E_i$，尖括号指相应历史。对 $W^2-Y^2$ 加入探针族的梯度界用[单点二次式](dilate.md)，零模用[真实场下的投影](../../../ising-to-o-n/work/uniform-phase-diagram/center/ghost.md#有实际场的单符号投影)分别估计两个平方。

证明 (4)。不用候选表描述前两阶段的读数，先取普通的密度 $p$ 集合 $S$ 并读取，记号在顺次经过时只用 $S$ 和此前的值。给定第一阶段，$i\notin S$ 的候选身份独立，概率为 $(q-p)/(1-p)\le2q$，故在有记号且不在 $S$ 的位置用此概率额外读取，得到相同的自旋后验。全部未用身份在已知第一阶段后与自旋条件独立。

在[自适应互信息 (2) 至 (4)](adaptive.md#用一份带指示的估计自举)中改用现在的 $E_i$，对最终记录的附加二值组及读数照作两项自举。只须核对新旧互信息的上界。第一阶段的选取概率为 $p$，第二阶段的条件概率至多 $2q\mathbf1_{E_i}$。在旧记录的链式估计中，将这两项分别求和，后者可保留已知的 $E_i$，再用带指示的平方误差估计。有限圈内已有记录的费用至多 $C(p+q\sqrt{\max(d,p)})\sqrt{v}$：当该点在第一阶段，只计 $C p^2$；在第二阶段，遇此前第一阶段记录的联合概率至多 $C q p$，遇此前第二阶段记录至多 $C q^2 d$。这里暂加 $q\le\sqrt p$ 的条件，即可得所写上界。靠近的额外二值组照原证处理。故同一自举给[高频熵试验](adaptive.md#用一份带指示的估计自举)的 (4)，只需在其中用 $p^{-\rho}v$ 作为有效强度，$\rho>0$ 任意小。只用第一阶段时将 $v$ 换成 $p$。对阈值 $a_0$ 取块宽 $C a_0^{-2}\log(2/p)$，即得到 (4)，损失吸入 $p^{-\epsilon}$。

说明条件 $i\in C$ 不会使尾估计多付 $1/q$。在普通扫描中，对每个 $i$ 都用决定是否读取前的历史，故此条件可去掉。对有记号的实际读取前，若在第一阶段读取，仍用普通历史。若延后，先固定 $i\notin S$，记号照原规程而在第二阶段走到 $i$ 时先不决定它的候选身份，历史的自旋后验相同。此时额外给定其候选身份不改变这份后验。平均时去掉 $i\notin S$ 最多支付 $1/(1-p)\le2$。故每项均可用原来实验的条件 Jensen 放大至最终记录，无需同时指定所有点的候选身份。


## 费用合计

假设还有 $q\le\sqrt p$、$t\le M$。取 $M+\sqrt s\le z\le1$。由 (2) 至 (4)，有
$$
 \boxed{\begin{aligned}
  B\le C_{\epsilon,\eta}p^{-\epsilon}
       \bigg[&
       \frac{h}{p M}+\frac{h}{M^3l^2}
       +\frac{p\,t^{1/3}}{M^3}
       + M^2(\sqrt p+\sqrt s)+M p^{2/3}\\
       &+\frac{l z p}{M^3}+\frac{M}{z^2}
                  \left(p+\frac{q\sqrt p}{M^2}\right)
                    \bigg]+o_V(1).
 \end{aligned}}                                                     \tag{5}
$$

以下各次应用 (3)、(4) 及精确记录估计时可先把 $\epsilon$ 减小任意固定倍。用[抽样误差](adaptive.md#把两种密度用于方差)分别在第一次经过及实际读取之前，有 $b_i\ge c(m_i+t)$ 以及
$$
        \mathbb E_\circ
         \frac{(b_i-2m_i)^2+(d_i-2\langle X_i Y_i\rangle)^2}{m_i+t}
                                                               \le C t .
$$
带星号也一样。事实上给定整个强平面外表，候选集独立，后续是否读取的全部决定不改变条件角图，最后对两种历史的条件均值用 Jensen 即可。因此 $b_i>3m_i$ 的第一项或带星号的相应项，及两个交叉项的抽样误差，在 (2) 中合计至多付 $C M h/p$。

当 $b_i\le3m_i$，无记号第一项在 $m_i\ge M/2$ 时支付 $C h/(pM)$，在 $l\le m_i<M/2$ 时至多 $C M h/(p l^2)$ 乘 $C_{\epsilon,\eta}p^{1-\epsilon}/M^4+o_V(1)$。有记号时第一项在实际历史下至多为 $C t^{1/3}$，再乘 $M d$。

对交叉项只须按[实场矩阵的两个缺口](deficit.md#单点下界留下的另一项)估计 $M m_i Z_i$ 及带星号的同一量。$Z_i=\langle W_i^2-Y_i^2\rangle+2\langle Y_i\rangle^2\ge0$，$\mu(W_i^2-Y_i^2)\le C\sqrt s+o_V(1)$。在第一阶段，仍有 $\mathbb E_\circ Z_i\le C_{\epsilon,\eta}(p^{1/2-\epsilon}+\sqrt s)+o_V(1)$，这里只用普通精确记录。由 (4)，以 $p$ 或 $v$ 记为 $b$，对任何相应历史上的事件 $D$，令 $d'=\mathbb E_\circ[\mathbf1_{\mathcal I}\mathbf1_D]$，有
$$
 \begin{aligned}
   \mathbb E_\circ[\mathbf1_{\mathcal I}\mathbf1_D(m_i-M)^2]
                       &\le C_{\epsilon,\eta}p^{-\epsilon}\sqrt{b d'}+o_V(1),\\
   \mathbb E_\circ[\mathbf1_{\mathcal I}\mathbf1_D(Z_i-C\sqrt s)_+^2]
                       &\le C_{\epsilon,\eta}p^{-\epsilon}\sqrt{b d'}+o_V(1).
 \end{aligned}
$$
带星号时相应替换。这是将 (4) 与平凡界 $d'$ 取小后积分，第二行也用了 $|\langle Y_i\rangle|\le1$。无记号时在 $m_i\le M+p^{1/6}$ 直接用 $Z_i$ 的均值；其中 $\sqrt s$ 这部分始终按 $\mathbb E_\circ m_i=M$ 合计即可。大于此阈值时，对 $(m_i-M)(Z_i-C\sqrt s)_+$ 用上述两行和 Cauchy，因 $d'\le C_{\epsilon,\eta}p^{1/3-\epsilon}+o_V(1)$，给出 (5) 中 $M p^{2/3}$ 的费用。

有记号时，塔式给
$$
               \mathbb E_\circ[\mathbf1_{E_i}m_i^*]
                =\mathbb E_\circ[\mathbf1_{E_i}m_i]\le l d .
$$
故在 $Z_i^*\le C' z$ 时只付 $C M l z d$。其余部分有 $d'\le C_{\epsilon,\eta}p^{-\epsilon}v/z^4+o_V(1)$，用刚才的两行及 $M+\sqrt s\le z$，费用至多 $C_{\epsilon,\eta}p^{-\epsilon} M v/z^2+o_V(1)$。代入 (3) 得 (5)。

## 与整列估计接合

令 $\delta=u^{10^{-6}}$，$0<u\ll1$。在
$$
     u^2/3\le M\le u^{8/5},\qquad
     u^{40}\le h\le M u^{18}/\delta,\qquad 0\le s\le u^{15}
$$
取
$$
         p=u^{10-1/200},\qquad q=u^{8-1/10},\qquad
         l=u^{5-1/20}/M,\qquad z=u^{1+1/10}.
$$
充分小的 $u$ 时满足全部参数条件，例如 $\eta=1/4$ 可用。列出 (5) 中各列费用的幂次下界，此处先忽略 $p^{-\epsilon}$，允许固定乘数。
$$
 \begin{array}{c|c}
     \text{费用}&\text{幂次下界}\\ \hline
      h/(p M)&8+1/200-10^{-6}\\
      h/(M^3l^2)&8+1/10-10^{-6}\\
      p t^{1/3}/M^3&10-1/200+(18-10^{-6}-8+1/10)/3-16/3\\
      M^2(\sqrt p+\sqrt s)&16/5+5-1/400\\
      M p^{2/3}&8/5+2(10-1/200)/3\\
      l z p/M^3&5-1/20+1+1/10+10-1/200-8\\
      M p/z^2&8/5+10-1/200-2(1+1/10)\\
      q\sqrt p/(M z^2)&8-1/10+5-1/400-2-2(1+1/10)
 \end{array}
$$
均严格大于 $8+10^{-6}$，故取 $\epsilon$ 足够小，与[整列估计 (1)](pair.md)合并，得到
$$
  \boxed{\begin{gathered}
    u^2/3\le M\le2u,\quad A\le2u^4,\quad
    u^{40}\le h\le M u^{18}/\delta,\quad 0\le s\le u^{15}\\
      \Longrightarrow\quad
     \frac{hM}{V}\operatorname{Var}\sum_iY_i^2
                            \le C u^8\delta+o_V(1).
     \end{gathered}}                                                \tag{6}
$$
低磁化的半段不需要 $A\le2u^4$。在易平面势下，(6) 控制的是 $h/M$ 足够小的路径，尚不能将前提自动换成整个 $hM\le u^{20}/\delta$ 的区间。


## 各向同性正场的推论

在三维最近邻各向同性球面模型上，$N\ge3$，置 $\delta_0=10^{-6}$，$d_0=19-\delta_0/2$。用 $M(H)$ 及 $A(H)$ 表示正场体极限，$m=M(0+)$。则
$$
   \boxed{\qquad
      A(H)>16m^2\quad\Longrightarrow\quad
           M(H) A(H)^{(d_0-1)/4}\le C H ,
            \qquad 0<H\le1 .
          \qquad}                                                  \tag{7}
$$
特别在零磁化点上
$$
      M(H)\le C H^{1/d_0},\qquad A(H)\le C H^{4/(d_0+1)} .
$$

按[终点横向磁化率的办法](../anisotropy/endpoint.md#终点与中间点)，令 $u=A(H)^{1/4}$，假定 $u$ 充分小且 $H/M(H)\le u^{18-\delta_0/2}$。取 $h_0$ 使 $M(h_0)=u^2/2$，$A(h_0)\le u^4/4$。这里还须保证 $h_0\ge u^{40}$。可将 (6) 中的 $u^{40}$ 改成 $u^{50}$，因为[大磁化段](pair.md)用它仅为 $\ell\le C\log(2/u)$，而本页的第一阶段 $p$ 固定由 $u$ 给出，$h$ 更小只会减小 (5) 中含 $h$ 的项。故用[全温区撤场模](../anisotropy/oblique.md#斜轴下的一次撤点与二值探针)的 $h_0\ge c u^{46}$ 即足够。

在 $h_0$ 和 $H$ 中间取 $A$ 首次达到 $u^4$ 的终点。整段有 $u^2/2\le M\le u$、$A\le u^4$，且由 $h M'(h)\le M(h)$，$h/M(h)\le H/M(H)$。取足够大的有限偶周期立方图，(6) 的前提成立；$M$ 的一致性由单调及连续极限，$A$ 可用[方差行和](factor.md#二次谐波行和)与协方差 Cauchy 在正紧区间给等度连续。故在此段
$$
              h|A'(h)|\le N\sqrt{B}
                          \le C u^4 \sqrt\delta+o_V(1).
$$
先积分再取体积极限，与端点差至少 $3u^4/4$ 矛盾。$u$ 离零有界时由撤场模直接得到 (7)。最后用 $M^4\le A\le M^2$。三轴时零模和强平面探针的适用说明见[三轴下的两种记录](../anisotropy/combine.md#分段所用的两式)。这里 $W^2-Y^2$ 的零模也只需对 $Y,W$ 分别用真实场投影。

## 固定 $h M$ 时的易平面增压

将 (5) 另选一次参数。对任意固定
$$
                  328/15<Q<22
$$
在 $0<h,s\le1$ 及 $m_*=0$ 有
$$
 \boxed{\qquad
                A(h)\le C_Q (h M(h))^{4/Q},\qquad
     P(s,0)-P(0,0)-2s/N\le C_Q s^{Q/(Q-4)} .
     \qquad}                                                       \tag{8}
$$
$P(s,h)$ 指共同单点项 $s(X^2+W^2)+hX$ 的体压强，第二式取 $N\ge4$。第一式的 $A(h)$ 仅指各向同性正场，仍允许 $N=3$。

给定小 $u$，考虑有限体积的
$$
  u^2/3\le M\le 2u,\qquad A\le2u^4,\quad h\ge u^{50},\qquad
                   hM\le 2u^Q,\quad 0\le s\le u^{Q-4}.
$$
则存在 $\gamma=\gamma_Q>0$ 使 $B\le C_Q u^{8+\gamma}+o_V(1)$。在 $M\ge u^{8/5}$ 的区间用[整列 (1)](pair.md)，此时 $h/M\le 2u^{Q-16/5}$。在其余区间取
$$
    p=u^{Q-8-\rho}M^{-2},\qquad
    q=u^{4Q-80-4\rho},\qquad
    l=u^{Q/2-4-\rho}M^{-2},\qquad
    z=u^{34-3Q/2+3\rho}
$$
其中 $\rho>0$ 固定充分小。$p\le q\le\sqrt p$，$l<M/2$、$M+\sqrt s\le z$、$p\le M^{4+\eta}$，例如 $\eta=1/4$ 可用。由 (5)，$h/(pM)\le 2u^{8+\rho}$，$h/(M^3l^2)\le 2u^{8+2\rho}$，再用 $M\ge u^2/3$，
$$
  \frac{p\,t^{1/3}}{M^3}\le C u^{8+\rho/3},\qquad
  \frac{l z p}{M^3}\le C u^{8+\rho},\qquad
  \frac{q\sqrt p}{M z^2}\le C u^{15Q/2-156-21\rho/2}.
$$
末项在 $\rho=0$ 时幂严格大于八。其余 $M^2\sqrt p,M p^{2/3},M p/z^2$ 在 $\rho=0$ 时的幂次下界分别为 $Q/2-4+8/5,\ 2(Q-8)/3-2/3,\ 4Q-78$，均严格大于八，$\sqrt s\le\sqrt p$。最后选充分小的 $\epsilon$ 即得所称上界。

先在各向同性正场取 $u=(H M(H))^{1/Q}$。由 (7)，$M(H)=o(u)$。若 $M(H)\le u^2$ 则 $A(H)\le u^4$。否则从 $M=u^2/2$ 积分到 $H$ 或首次 $A=u^4$，用 (7) 证明中的同一方法。中间有 $hM\le u^Q$，故 $A$ 在这段上只变化 $O_Q(u^{4+\gamma/2}\log(2/u))$，不能达到所设的上限。由此得 (8) 第一式，且对充分小的 $u$，若 $M(H)>u^2$，还有 $A(H)\le u^4/3$。

现在在有限体积取 $h(s)$ 为 $hM=u^Q$ 的正解与 $u^{Q-2}$ 二者的较小值。为清楚处理截断，可将上面的场段下限 $u^2/3$ 改成 $u^2/10$，常数相应调整，然后将场上端改成 $4u^{Q-2}$，即在 $M\le u^2/4$ 时才截断。设 $D=\mu(X_i^2+W_i^2)-2/N$。整个路径有
$$
    \frac{N}{N-2}D=A+2\mu(W_i^2-Y_i^2),\qquad
          |\mu(W_i^2-Y_i^2)|\le C\sqrt s+o_V(1).
$$
第二项为非负，可由 $W,Y$ 平面给定半径后的同号傅里叶展开得到，上界为[两个缺口](deficit.md#单点下界留下的另一项)。在截断段 $D\le (N-2)u^4/(8N)+o_V(1)$，用 $A\le M^2$ 即得。初值沿用上一段，将其起始 $M=u^2/2$ 改为 $u^2/5$，故未截断的初值同样有 $A\le u^4/3+o_V(1)$。有限体积与体极限切换时只需固定 $u$ 后的正紧场区间一致收敛。

在未截断段，先停在 $M=2u$ 或 $A=2u^4$。由[联合场路径的微分 (3)](easy.md#使两个量的乘积不再增加)，
$$
        |\dot M|\le C_Q u^{4+\gamma/2} M/u^Q+o_V(1),\qquad
        \dot D\le C_Q u^{8+\gamma-Q}+o_V(1),\qquad
        M|\dot h|\le C_Q u^{4+\gamma/2}+o_V(1).
$$
于是对 $s\le u^{Q-4}$，从每个未截断段的左端起，$M$ 只改变 $o(u)+o_V(1)$，$D$ 最多增加 $o(u^4)+o_V(1)$。这排除了两种停时。初始压力代价至多 $u^Q$，沿途 $D+M\dot h\le C u^4+o_V(1)$，终点撤场只减小压强。取 $s=u^{Q-4}$ 后送体积趋无穷，得到 (8) 第二式。

由[正交平面交换](exchange.md#结论)，这里 $Q/4$ 的下端为 $82/15<11/2$。所需平面数仍为整数，故这一步仍不能推出 $N=11$ 的固定中心结论。
