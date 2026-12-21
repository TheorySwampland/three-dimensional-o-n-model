# 两个独立端点环境的折叠一访

沿用[浅层估计](layer.md)的模型、记号和取盒极限次序。这里假设
$$
 R=2^i,\qquad A=2+\max_{0\le j\le i}A_j=R^{o(1)},\qquad A_i\asymp A .
                                                                    \tag{1}
$$
写 $a_R=X_R/R^3$，$D_R=R^3 a_R^2$。有限自由盒用原图 $J$，对 $P\in[0,1]^{\rm box}$ 记 $J_P=\sqrt P J\sqrt P$，有时将上标 $J_P$ 简写为 $[P]$。

本页在[一臂权](arm.md)的情形再容许两端各带一份独立的环境。需要同时提取两个小的二点平均，不能先对环境中的全部小盒点取最大值。

## 估计

给定常数 $L,N>0$。取三个独立的随机场 $P,Q,W$，各自内部可以任意相关，值在 $[0,1]$。取同心盒 $E=c+Q_r$、$U=c+Q_h$，其中 $h$ 是 $r$ 的充分大固定整数倍。假设 $a,b$ 距 $c$ 均至少为 $R/A^L$，且
$$
       \sup_{x\in U}\mathbb E[(1-P_x)+(1-Q_x)+(1-W_x)]
                                      \le A^L R^{-3/2}.              \tag{2}
$$
下文可要求 (2) 在 $c+Q_{2m}$ 上成立，$m=\lfloor R/A^{C_1}\rfloor$，其中 $C_1$ 仅依赖 $L,N$ 和模型。取 $C_2$ 足够大，$h\le R/A^{C_2}\ll m$，$r=2^j$ 满足 $A_j=L_j$。总能如此取 $j\ge\ell=i-\lceil C_*\log_2 A\rceil$，再把 $C_*$ 取得充分大，见[辅助半径](layer.md#取辅助半径)。这些半径在各小盒相同。

如[浅层](layer.md)，对普通链自 $a$ 到 $b$，记 $N_W^{[PQ]}(a,b;y)$ 为在图 $J_{PQ}$ 上访 $y$ 的质量，另在首次到 $y$ **以前**每次访问乘 $W$。写
$$
 U_a=\max_{x\in E}\mathbb E G^{[PW]}_{ax},\qquad
 U_b=\max_{x\in E}\mathbb E G^{[Q]}_{bx}.
$$
若 (2) 在上述大盒成立，则
$$
 \boxed{\qquad
 \sum_{y\in E}\mathbb E N_W^{[PQ]}(a,b;y)
       \lesssim |E|\left(q_\ell^* U_a U_b + A^{-N} a_R^2\right) .
 \qquad}                                                            \tag{3}
$$
$C_1,C_2,C_*$ 可依次增大，只依赖 $L,N$ 和模型。自由盒取到包含所用各小盒即可，(3) 也适用于各盒的上极限。常数不随 $(1)$ 中的半径变化。

## 随机好集

对每份场 $T=P,Q$ 设
$$
 B_T(x)=\sum_{z\in U}(1-T_z)G(x-z),\qquad
 E_T=\{x\in E:B_T(x)\le c_1 A^{-2}\}.
$$
在 $E_P\cap E_Q$ 内各点对有
$$
              G^{U,[PQ]}_{xy}\gtrsim G(x-y) .                       \tag{4}
$$
左侧是仅留 $U$ 内边的自由图。由[内盒比较 (2)](arm.md#在入盒后作三角)，原耦合已有此下界。若 $x\ne y$，$s=|x-y|$，由[临界反射下界](../../os/reflection.md)与 $Y_{3s}\lesssim A\sqrt s$，
$$
           G(x-y)\ge g(3s)\gtrsim A^{-1} s^{-3/2}.
$$
对任意 $z$，$G(x-z),G(y-z)$ 中较小的至多 $C A s^{-3/2}$。由[二点导数界](../../large-charge/foldpotential.md#任意固定局部削弱后的长腿)，逐边削弱的总损失至多
$$
   C A^2 G(x-y) \sum_{T=P,Q}(B_T(x)+B_T(y)).
$$
这里把一条边的另一端移回 $z$ 只付常数，由全格单边正性和[点积三角](../../infrared/charged.md)得到。取 $c_1$ 充分小即得 (4)。单独一份场在自己的 $E_T$ 内也有同一比较。由 (2)，
$$
      \max_{x\in E}\Pr\{x\notin E_T\}
             \le C A^{L+3}(h/R)^{3/2} .                             \tag{5}
$$
因此每个指定点失效的代价可以做到小于任意预定的 $A$ 负幂。没有要求任何一个样本的整个盒内都好。

还要用[局部质量 (2)](../../large-charge/localmass.md)的以下形式。若每个样本在随机子集 $E'\subset E$ 内满足该文的二点比较，则对固定 $t\in E$ 和 $w\notin E$，
$$
 \sum_{y\in E}\mathbb E[\mathbf1_{\{y,t\in E'\}} H^D_{wt}(y)]
   \lesssim r^{3/2} V_j\max_{x\in E}
                   \mathbb E[\mathbf1_{\{x\in E'\}}G^D_{wx}] .        \tag{6}
$$
$D$ 是相应的耦合。为核对，令该文的 $Z$ 取带 $\mathbf1_{\{y,t\in E'\}}$ 的一访和之上确界，$M$ 取这里的最大值。在证三次矩时用测度 $\mathbf1_{\{t\in E'\}}\mu^D_{tw}$，总质量平均至多 $M/2$，每点份额改为 $\mathbf1_{\{x\in E'\}}P_x$。分离三标记只在四个所用标签都属于 $E'$ 时非零，故仍可做该文 (3) 的交换。交换后每项 $H^D_{pw}(q)$ 只保留 $p,q\in E'$，每项 $G^D_{uw}$ 只保留 $u\in E'$，恰由新 $Z,M$ 求和。分格及吸收 $Z\lesssim Z^{1/3}$ 的论证逐字适用。因而 (6) 不在取期望以前对点位取最大值。

## 恢复生存场和拼回两臂

把 $W$ 在 $c+Q_m$ 改成一得到 $W^\sharp$。只增大生存权。按[恢复小盒 (6)](layer.md#只付到小盒以前的折叠生存)的导数估计，
$$
      \max_{x\in E}\mathbb E G^{[PW^\sharp]}_{ax}
          \le U_a+C A^{(5/2)L+1}(m/R)^{3/2}a_R .                    \tag{7}
$$
靠 $a$ 的腿用 $C A^{3L/2}a_R$，其余用 $X_{4m}\lesssim A m^{3/2}$，平均增量用 (2)。以下将 $C_1$ 取得使误差小于 $A^{-N-4L-10}a_R$。

固定 $t\in E$，计 $y\ne t$。在 $y,t$ 都属于 $E_P\cap E_Q$ 时，由[首次切开 (6)](../../large-charge/kernelgain.md#首次切开不损失平方根)和[两臂生存三角 (6)](../../large-charge/shallowtriangle.md#保留第一臂的生存权)，有
$$
 \begin{aligned}
 N_W^{[PQ]}(a,b;y)
 &\lesssim A^{-N}a_R^2\\
 &\quad+\frac{ H^{[PW^\sharp]}_{at}(y)G^{[Q]}_{by}
                   +G^{[PW^\sharp]}_{ay}H^{[Q]}_{bt}(y)}{g(6r)} .
 \end{aligned}                                                       \tag{8}
$$
具体地，先在 $J_{PQ}$ 的普通链上用 $W^\sharp$ 作第一臂的生存权，切在首次到 $y$。两臂若有一条首次入 $U$ 后又到 $c+\partial Q_m$，舍掉生存，按[单臂事件 (4)](../../large-charge/shallowtriangle.md#计一次普通访问)拆开。违例臂用[任意削弱图的回返 (2)](layer.md#统一的回返代价)，另一臂付普通二点。该回返式的证明对 $|a-c|\ge R/A^L$ 也成立，因为只须 $m\le |a-c|/16$，远腿上界为 $g(\lfloor|a-c|/2\rfloor)\lesssim A^{3L/2}a_R$。故取 $C_2$ 足够大，误差至多为首项。

余下两臂读至首次进入 $U$。在两个余段走过的边上 $W^\sharp$ 是一，故两段可一起改用吸收 $W^\sharp$ 后的图。再放开留盒限制、作同号三角，分母由 (4) 从下控制。所引生存三角的证明只在这处分母需要局部未削弱的假设，首次进入共同的 $U$ 即可。按不同顺序拼回外段，得第二行中第一臂的耦合为 $[PQW^\sharp]$、第二臂为 $[PQ]$。最后才在第一臂去掉 $Q$，在第二臂去掉 $P$，由 Ginibre 得 (8)。

对坏的 $y$ 或 $t$ 用普通访点上界 $G(a-y)G(b-y)\lesssim A^{3L} a_R^2$，由 (5) 吸收。对好的点，在 (8) 第一项的 $H$ 只留 $E_P$ 的好集指示，在第二项的 $H$ 只留 $E_Q$ 的。此时两个乘数取决于独立的场。$[PW^\sharp]$ 在 $U$ 中和 $[P]$ 一致，可用 (6)、(7)，$[Q]$ 同理。结合 $g(6r)\gtrsim A_j r^{-3/2}$、$V_j/A_j=q_j^*\lesssim q_\ell^*$，对 $y$ 求和给出 (3)。换两个不同的 $t$ 可计全体 $y$。

用途是当另一端还带一份独立的薄层折叠时，仍能在前一端迭代[局部吸收](local.md)，并在每一次保留 $q_\ell^*$。
