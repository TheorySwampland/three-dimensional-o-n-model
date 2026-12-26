# 硬端谐波与一枚或两枚普通磁腿的相邻增量

**原格条件推导，待复核。** 三维最近邻自由 XY 取 $\beta_\chi$。假设[非零全格距磁极限 W](../normalization.md)和[标准柱曲率上界 H](../../os/vector/twist.md)。沿用[内外硬端指数](../smoothing/ladder.md)的最优一致幂 $\lambda_k$，即 $Q_s,\partial Q_R$ 各接为一枚自由角后角差的第 $k$ 谐波 $W_k(s,R)$ 满足
$$
 W_k(s,R)\le C_{k,\sigma}(s/R)^\sigma\quad(1\le s<R)
$$
的 $\sigma$ 的上确界。写
$$
 h=\Delta,\qquad d=D_2,\qquad
 \delta_k=\lambda_k-\lambda_{k-1}\quad(k\ge1),\qquad \lambda_0=0 .
$$
由所引稿及[真二荷维数](../endpoint/coincidence.md)，
$$
  1/2<\lambda_1\le h,\qquad 2\lambda_1\le\lambda_2\le d,\qquad
                2h<d<3/2,\qquad \lambda_k/k\to\infty .
$$
每个 $\lambda_k$ 有限。确实[双份 Ginibre](../../infrared/charged.md#证明)给 $W_{2j}\ge W_j^4$，另有[谐波系数比](../../os/terminal.md#两个方向的比较)给 $W_{j+1}\le W_1W_j$，特别 $\delta_j\ge\lambda_1$。

## 任意硬端荷的必要条件

对一切 $k\ge1$，
$$
     \boxed{\quad \delta_k<h\quad\Longrightarrow\quad
                                      \delta_{k+1}\le h .\quad}       \tag{1}
$$
还有下列约束，任取实数 $x,y>0$ 时成立。$k=1$ 时首项视作 $+\infty$。
$$
 \boxed{\quad
 \min\left\{
 \begin{array}{l}
       y(d-\delta_{k-1}-\delta_k),\\
       x(\delta_{k+1}+h-d)+y(h-\delta_k),\\
       x(\delta_{k+1}+\delta_{k+2}-d)
 \end{array}\right\}\le0 .
 \quad}                                                            \tag{2}
$$
因此若 $\delta_{k-1}+\delta_k<d$，则
$$
          \delta_{k+1}\le d-\lambda_1,\qquad
 \delta_k<h\ \Longrightarrow\ \delta_{k+1}+\delta_{k+2}\le d.       \tag{3}
$$
这些推论也允许 $k=1$ 时略去前提。第一项用 $\delta_{k+2}\ge\lambda_1$ 并令 $x/y$ 充分大，第二项令 $y/x$ 充分大。

例如，$\lambda_2<d$ 一定给
$$
                         \lambda_3\le\lambda_2+d-\lambda_1 .          \tag{4}
$$
相对[同一硬端阶数的比较 (1)](../smoothing/ladder.md)省去一项损失。若 $\lambda_1<h$，则必有某个 $j\ge2$ 满足 $\delta_j=h$，因为从低于 $h$ 到严格超过 $h$，由 (1) 不能跳过等号。这里不假设 $\delta_j$ 单调。

## 只把第二份的外腿移走

以下计数只需有限图零场铁磁 XY。$A,B$ 代表接线点，$C(P)$ 为整数荷表的复磁矩。令 $H,Z$ 各由 $m$ 枚普通正腿组成，$k,m$ 任意正整数。若 $J\subset H$ 表示按标号选出一组腿，则
$$
 \begin{aligned}
  &C(kA-kB) C(H-Z)\\
  &\quad\le \sum_{\substack{J\subset H\\ m-|J|\le k}}
        {k\choose m-|J|}
        C\big(kA+J-Z-(k-m+|J|)B\big)
        C\big(H-J-(m-|J|)B\big).
 \end{aligned}                                                       \tag{5}
$$
在[和差定向表](../../switch/identity.md#定向数)中固定和荷定向，将差荷 $kA-kB-H+Z$ 配成无向半边表。标记 $Z$ 各腿引出的轨道。这些轨道分别到 $H$ 中某些腿 $J$ 和 $B$ 中 $m-|J|$ 枚负标签。把这些轨道的方向一起反转，权重不变。保留接收标签组，忘掉指定配对，恢复两份荷恰为 (5) 的两个因子。右侧组合数只枚举 $B$ 的接收标签集，反转前无需逐个枚举配偶。借自由穷竭也可用全格加有限接线。

## 让内外两组普通腿各自分开

取 $m=1,2$。设 $s\ll r\ll t\ll R$，$A=Q_s$，$B=\partial Q_R$。取 $H$ 的各点距原点和彼此的距离均与 $r$ 同阶，$Z$ 同样用 $t$。在 $m=2$ 时令 $Z$ 中一腿距原点 $t$，另一腿距原点 $L t$，$L$ 充分大且固定。记
$$
    a_v=\sqrt{E z_0\bar z_{ve_1}},\qquad
    b_v=\sqrt{E z_0^2\bar z_{ve_1}^2},\qquad
    u_0(v)=1,\quad u_1(v)=a_v,\quad u_2(v)=b_v,
        \qquad d_0=0,\quad d_1=h,\quad d_2=d .
$$
这里 $u_i$ 均取全格。则
$$
                  C(H-Z)\gtrsim a_r^m a_t^m\,u_m(t)/u_m(r).        \tag{6}
$$
确实可按 Ginibre 撤去接线。一腿时用全格普通二点，两腿时用[近团点态下界 (1)](../pole/lattice.md)，其中普通核的单位为本页 $a_v^2$。固定倍率采用正规变化，所得下界为 $c a_t^2 b_t a_r^2/b_r$。这里把内侧真二荷分成两枚相距 $r$ 的普通腿，是为使只转移其中一枚时仍在同一单位下计费。

将 $W_j(c_1 u,\lfloor v/c_1\rfloor)$ 略记为 $V_j(u,v)$，$c_1$ 为充分大的固定整数，$V_0=1$。设 $j=|J|$，$l=m-j$。有
$$
 \begin{aligned}
 C(kA+J-Z-(k-l)B)&\lesssim
            a_r^j a_t^m V_k(s,r)V_{k+j}(r,t)V_{k-l}(t,R),\\
 C(H-J-l B)&\lesssim a_r^l
       \left[\frac{u_l(R)}{u_l(r)}+V_1(s,r)^2 V_l(r,R)\right].
 \end{aligned}                                                       \tag{7}
$$
第一行先在 $A$ 周围的真壳上用[共同转角模界 (2)](../wire.md#两张角表的共同转角)预测 $k$ 荷，在 $J$ 中每一腿周围另取完整小盒，以[全正上界](../crown.md)付 $C a_r$。这些小盒两两不交，与给 $A$ 的真壳也不交。给定它们的壳后各内端条件独立，向外传递时总荷已为 $k+j$。在 $Z$ 处同理分别付 $C a_t$，剩下 $k-l$ 荷继续向外。

第二行先不接 $A$。当 $l=2$ 时，按[同号裂腿 (2)](../amplitude/split.md)以及 H 下全正边界上界，两个正腿给 $C b_R a_r^2/b_r$。当 $l=1$ 时用全正边界即可。恢复 $A$ 时如[恢复小盒的费用](../smoothing/ladder.md#恢复小盒的费用)，将接线权除以在只接 $B$ 的图中的均值，所得密度在 $A$ 以外距离 $\asymp r$ 的完整外表上与一之差的一阶绝对矩至多 $C V_1(s,r)^2$。另在每枚普通腿周围用互离的半径 $\asymp r$ 的小壳预测，先付 $C a_r^l$。再将接线权差乘这些普通腿的结果预测到包住内组的 $O(r)$ 壳上，带荷 $l$，一阶矩按条件 Jensen 至多 $C a_r^l V_1(s,r)^2$。向 $B$ 用共同转角模界再付 $V_l(r,R)$。这给出第二行，$l=0$ 时直接用一。

## 把短的两个倍率留在外侧

取 $M=R/s$，$r\asymp s M^{1-x-y}$，$t\asymp s M^{1-y}$，先将 $x,y$ 同乘一个充分小的正数，使 $1-x-y>0$。由 (5) 至 (7)，将总上界同 $M^{-\lambda_k}$ 比较。$u_l(R)/u_l(r)$ 项多出的下降指数为
$$
          x(\lambda_{k+j}-\lambda_k-d_m+d_l)
                       +y(\lambda_{k-l}-\lambda_k+d_l).              \tag{8}
$$
接线恢复项则多出
$$
   2\lambda_1(1-x-y)
      +x(\lambda_{k+j}-\lambda_k-d_m+\lambda_l)
      +y(\lambda_{k-l}-\lambda_k+\lambda_l).
$$
这里各式均允许损失任意小固定幂，由正规变化和上确界定义成立，常数容许依赖这些固定幂。后一指数可令其严格为正，不影响 (8) 的符号，因为 $x,y$ 可同倍缩小。如果对所有允许的 $j$，(8) 也都严格为正，就在全部大 $M$ 有 $W_k(s,R)\lesssim M^{-\lambda_k-\epsilon}$，矛盾。$m=1$ 给 (1)，$m=2$ 给 (2)。

这项推导仍容许 $\lambda_1<h,\ \delta_2=h,\ \delta_3=d-h$ 的最初三项。只用这些增量约束还不能把[小盒接线](../channel/mesoscopic.md)的格距损失换成关于 $R/s$ 的任意小幂。
