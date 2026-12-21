# 把首次失败中的辅助半径推到普通振幅的多项式倍以内

**研究稿，待复核。** 用[一臂权](arm.md)的三维临界 XY 自由态和记号。记
$$
 R=2^i,\quad a_R=X_R/R^3,\quad D_R=X_R^2/R^3,\quad
 A=2+\max_{0\le j\le i} A_j,\quad Y_R=1+\sum_{s=1}^R s g(s).
$$
以下 $C_*$ 为充分大的固定常数，$\ell=\max(0,i-\lceil C_*\log_2 A\rceil)$。有
$$
 \boxed{\qquad
 1\lesssim Rg(R) Y_R\, q_\ell^* .
 \qquad}                                                            \tag{1}
$$
与[完整浅层因子 (1)](../../large-charge/fulldepth.md)的差别是，当 $A=R^{o(1)}$ 时，$2^\ell$ 可取 $R^{1-o(1)}$。也可同时取该文的 $\lfloor\delta i\rfloor$ 和这里的 $\ell$ 中较大者。不用 Wick 反设。

## 统一的回返代价

取 $x\in c+Q_h$，$1\le h\le m/1024$，$m\le R/32$，$|a-c|\ge R/2$。有限自由盒中边可任意削弱至 $J'$。记 $\mathcal L$ 为从 $a$ 到 $x$ 的普通链进 $c+Q_h$ 以后又到 $c+\partial Q_m$ 的事件。存在固定 $C_1$ 使
$$
 \mu^{J'}_{ax}(\mathcal L)
      \lesssim g(\lfloor|a-c|/2\rfloor)\,A^{C_1}(h/m)^{3/2}.
                                                                    \tag{2}
$$
只用到 $g(s)\lesssim A(1+s)^{-3/2}$ 于 $s\le 16R$，这是由 $A$ 的定义和轴值位置比较得到的。若 $|a-c|\ge c_0 R$ 而 $c_0$ 为更小的固定正数，同式仍成立，只须 $m\le c_0R/16$。

列出[普通链回返 (7)–(8)](../../large-charge/probeshell.md#到整个内盒)在这里的用法，以免引用该文关于 $K$ 的附加假设。反读链为 $x\to a$，给出先到 $c+\partial Q_m$ 再返 $c+Q_h$ 的路径。以 $c$ 为中心取该文向外的移动六面生存场 $T$，半径 $h$。首次到半径 $m$ 后开始试验，失败入边记为 $u\to y$，有 $h\le |y-c|\le 3h$。切在该边，将剩余 $y\to a$ 用 Ginibre 放大至 $g(\lfloor |a-c|/2\rfloor)$。前段反读，从 $u$ 出发到反读中首次到半径 $m$ 以前保留 $T$。再用该文的朝内场 $V$，尺度 $m$，失败入边为 $e\to v$，$|v-c|\asymp m$。第二次切开后，$v\to x$ 至多付 $C A m^{-3/2}$。余下两重生存的中段舍去原有的任意削弱，按[折叠切路 (7)](../../sector/fold.md)得上界
$$
  C\sum_{u\sim y,\ e\sim v}
       \mathbb E[(1-T_y)(1-V_v) F_{TV}(u,e)]
             \lesssim A^{C_2} h^{3/2},
 \qquad F_W(u,e)=\sqrt{W_uW_e}\,G^{\sqrt W J\sqrt W}_{ue}.
$$
$J$ 为未削弱的临界耦合，求和只取上述停止带。最后的求和正是[普通圈跨环 (5)](../../large-charge/ordinaryring.md#跨环圈)。它只用普通二点的上界和[局部吸收 (4)](../../large-charge/outerstop.md#一块平面附近的局部吸收)，与两段外腿的下界无关。两次去削弱均在已求和为自旋矩之后，未对指定路径使用增边单调性。取辅助折叠盒穷竭即可得到 (2)，常数独立于原图和 $J'$。

## 只付到小盒以前的折叠生存

给定平行于坐标面的格面 $P$，$a$ 不在面上。从 $a$ 向 $b$，在 $a$ 一侧取[单份折叠](../../sector/fold.md)随机参数 $T$，面上及另一侧为零。普通自由盒用原临界耦合 $J$，辅助折叠盒足够大且关于 $P$ 对称，独立于普通链。先固定 $R$ 和各点位置，所有盒取穷竭。写
$$
 N_T(a,b;y)=\int \mathbf1_{\{\gamma\ni y\}}
     \prod_{j<\tau_y}T_{\gamma_j}\,d\mu^J_{ab},\qquad
 \tau_y=\min\{j:\gamma_j=y\}.
$$
取距面 $d$ 至 $2d$ 的矩形带 $D$，深度向宽 $d$，其余两方向宽度在 $[R,MR]$，$M$ 固定。考虑两种位置。

* 在第一种位置，$a=0$，$P=\{x_1=S\}$，$64R\le S\le128R$，$D$ 为 $Q_S$ 中相应的深度带，$b$ 取充分远的轴向纪录端，令 $a_0=g(R),\ b_0=G(b)$。如[完整浅层估计](../../large-charge/fulldepth.md#从折叠抽出的削弱桥)，可取 $G(b-y)\le2G(b)$ 于 $Q_{4S}$。
* 在第二种位置，两个端点到面的距离都至少为 $c_0R$、至多 $C_0 R$，横向位置任意。这里 $a_0=b_0=a_R$，常数可依赖 $c_0,C_0,M$。

取 $d$ 为二进数，$R/A^8\le d\le S/32$ 在第一种位置，$R/A^8\le d\le c_0R/32$ 在第二种位置，写 $u=d/R$。则在 $\ell>0$ 时，对充分大 $R$ 有
$$
 \boxed{\qquad
 \limsup_{\rm box} \sum_{y\in D}\mathbb E N_T(a,b;y)
       \lesssim |D|\,u a_0 b_0 q_\ell^* .
 \qquad}                                                            \tag{3}
$$
$C_*$ 可取为模型常数。对第二种位置，以下只需在 $A\to\infty$ 时使用，所有固定几何常数均可由半径门槛吸收。$A\to\infty$ 由[严格反射下界 (1)](../../large-charge/shallowtriangle.md)和 $Y_R\lesssim A\sqrt R$ 得到。

取 $m=\lfloor R/A^{32}\rfloor$，$\hat h=\lfloor R/A^{C_3}\rfloor$，$C_3$ 充分大，依赖 (2) 的 $C_1$。再取 $C_*$ 充分大，故 $\ell>0$ 时 $m,\hat h$ 均随 $R$ 趋于无穷，且 $\hat h\le m/1024$、$m=o(d)$。置 $h=\hat h$，在覆盖 $D$ 的小盒 $E=c+Q_r$ 外取 $U=c+Q_h$，$r\le h/C_0'$，$C_0'$ 为[一臂权](arm.md)的几何常数，$c$ 距 $D$ 至多 $r$。让 $F$ 是到首次入 $U$ 以前的生存积的期望，入步终点不计。对任意 $J'\le J,\ x\in E$，在有限盒有
$$
 \int F\,d\mu^{J'}_{ax}
 \le \mathbb E G^{J'_{T^\sharp}}_{ax}
                    +\mu^{J'}_{ax}(\mathcal L),
 \quad
 T^\sharp=T\ \text{于}\ (c+Q_m)^c,\qquad T^\sharp=1\ \text{于}\ c+Q_m ,
                                                                    \tag{4}
$$
$J'_W=\sqrt W J'\sqrt W$。确实，在 $\mathcal L$ 外，$T^\sharp$ 的全程生存积至少是 $T$ 的入盒前生存积。[带生存权的切路](../../sector/fold.md#带参数的-simon-判据)将前者放大到 $G^{J'_{T^\sharp}}_{ax}$。由两种位置、轴值比较与 (2)，最后一项至多为 $C a_0 A^{C_1}(h/m)^{3/2}\lesssim u a_0$。

第一项先按 Ginibre 去掉 $J'$ 本身的削弱。未恢复 $c+Q_m$ 时有
$$
                   \limsup_{\rm box}\mathbb E G^{J_T}_{ax}
                                     \lesssim u a_0 ,
                                                                    \tag{5}
$$
这是[镜像差 (8)](../../large-charge/shallowtriangle.md#浅层平均)的两端各走一步。差分只需法向位移至少固定倍数的 $R$，对任意横向坐标均适用，见[浅层差分](../../large-charge/foldcharge.md)。在第一种位置，$S/8\ge R$，故可付实际的 $g(R)$。

恢复小盒的平均代价至多为
$$
 C a_0\,g(\lfloor d/2\rfloor)\, X_{4m}
   \lesssim a_0 A^2(m/d)^{3/2}\lesssim u a_0 .                      \tag{6}
$$
具体地，按[删边的导数估计](../../large-charge/foldpotential.md)，恢复邻边 $v w$ 时二点导数至多为常数倍的 $G(a-v)G(w-x)+G(a-w)G(v-x)$，可用全格值。靠 $a$ 的二点均至多 $C a_0$，另一根求和至多 $C X_{4m}$。边强增量至多为 $C(2-T_v-T_w)$，由折叠均值其期望至多 $C g(\lfloor d/2\rfloor)$。这里按实际削弱强度求和，无须要求整盒从未触面。

## 取辅助半径

令 $l=\lfloor\log_2(h/C_0')\rfloor$，取 $j\le l$ 达到 $L_l$ 的最大值。于是 $A_j=L_j,\ q_j^*\le q_l^*$，取 $r=2^j$ 就满足此前的几何条件。由于
$$
 A_l\gtrsim A^{-1},\qquad
 L_l=2^{-(l-j)/4} A_j\le 2^{-(l-j)/4}A,
$$
有 $l-j\le8\log_2 A+C$，从而可保证 $j\ge\ell$。第一项由[临界反射下界](../../os/reflection.md)的 $1\lesssim t g(t)Y_t$ 取 $t=2^l$，用 $Y_t\lesssim A\sqrt t$ 和 $t^{3/2}g(t)\lesssim A_l$ 得到。由[平滑荷比 (1)](../../large-charge/chargeratio.md)，$q_j^*\lesssim q_\ell^*$。

对每个 $E$，(4)–(6) 给出[一臂权 (1)](arm.md)中 $M$ 的盒上极限至多 $C u a_0$，因右端对 $J'$ 一致，且固定半径只有有限个 $x$。$B\le C b_0$。$F$ 只付到首次入 $U$ 以前，故可用于所求 $N_T$ 的上界。以总格点数 $O(|D|)$ 的小盒覆盖 $D$，即得 (3)。

## 六面首次失败

在第一种位置取 $Q_S$ 的六个面，各取两份独立折叠，沿普通链每次访问都试验，至迟到达某面时即失败。若首停由某面的一份导致，停点为 $y$，深度为 $j$，则这一份在 $y$ 的参数小于一，同面另一份在首次到 $y$ 前一直生存。前一事件概率至多 $2g(2j)$，见[触面概率](../../sector/residue/fold-moment.md)。两份独立，故 (3) 在 $d\le j<2d$ 给出首停概率上界
$$
                     C Rg(R)d^2g(d)\,q_\ell^* .                     \tag{7}
$$
这里和以下均先除以普通链总质量，再取自由盒上极限。$d<R/A^8$ 时用[入边切开](../../large-charge/stopcluster.md)与 (5) 的邻点版本，得 (7) 去掉 $q_\ell^*$ 的上界，面上并入 $d=1$。这些深度合计至多 $C Rg(R) A\sqrt{R/A^8}\lesssim A^{-2}$。其余浅层由 (7) 求和至多为 $C Rg(R) Y_R q_\ell^*$。

深度至少 $S/32$ 时，每点触面至多付 $C g(R)$。丢掉生存，上界只需普通链在 $Q_S$ 访问的不同点数。送远端至无穷，由[全方向荷比 (1)](../../large-charge/directionalratio.md)于 $|y|\ge2^\ell$，单端访问概率至多 $C q_\ell^* g(\lfloor |y|/4\rfloor)$，故更准确地有
$$
 \sum_{y\in Q_S}\Pr(y\in\gamma)
            \lesssim X_{2^\ell}+q_\ell^* X_{128R}.
$$
$g(R)X_{2^\ell}\lesssim A^2(2^\ell/R)^{3/2}=o(1)$，$X_{128R}\lesssim RY_R$。因总首停概率为一，推出 (1)。$\ell=0$ 时由原反射下界即可，有限多个小尺度用严格正性处理。

## 对有统一下增长的 Wick 分支

若磁场的每个归一子列极限四点都满足 Wick 分解，且 $X_r/X_R\le C(r/R)^\rho$ 对某 $\rho>0$ 及全部 $r\le R$ 成立，则[远端传递 (2)](../../large-charge/outerleg.md)给 $A=R^{o(1)}$，且 $g(s)\asymp a_s$。沿 $A_i\asymp A$ 的普通上纪录，置
$$
             q(R)=\sqrt{K(Re_1)}/g(R).
$$
对每个 $\epsilon>0$，由[荷比传递 (7)](../spectrum/transfer.md#普通二点与荷二的区间比较)，
$$
 q_\ell^* \lesssim_\epsilon A^\epsilon q(R).
$$
确实 $v_j\lesssim_\xi 2^{\xi(i-j)} q(R)A_j$，取 $0<\xi<1/4$，代回 $V_\ell$ 定义再除以 $L_\ell$，只剩 $2^{\xi(i-\ell)}$，选 $\xi$ 充分小即可。故由 (1) 和 $Rg(R)Y_R\lesssim A^2\asymp D_R$，
$$
 \boxed{\qquad
 D_R q(R)\gtrsim_\epsilon D_R^{-\epsilon},\qquad
 D_R\gtrsim_\epsilon q(R)^{-1+\epsilon}
              \quad (0<\epsilon<1).
 \qquad}                                                            \tag{8}
$$
其余应用见[穿越低尾](crossing.md)。
