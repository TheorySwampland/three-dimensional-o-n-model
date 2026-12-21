# 任意弱外端进入完整区域后的一访极限

**研究推导，待复核。** 三维最近邻临界自由 XY，取磁高斯反设 W、无纯接触协方差子列及普通上纪录 $R$，即 $X_l/X_R\lesssim(l/R)^{3/2}$ 于 $l\le R$。按[磁链](../branch/identity.md)抽取共同极限，磁二点为 $G$，磁链系数为 $\alpha>0$，格点单位为 $g_R,b_R$。记 $N=R^3$。

在任意有限图上只要求 $0\le J\le\beta_\chi$，$Q_{L_R R}$ 内保持原临界耦合，$L_R\to\infty$。取外端 $w\notin Q_{L_R R}$，记
$$
 F_{xy}=G^J_{xy},\quad U_x(i,j)=\langle z_x^2\bar z_i\bar z_j\rangle_J,\qquad
       \bar h=\frac{\sum_{Q_R} F_{wt}}{|Q_R|}>0,\qquad h_R(t)=F_{wt}/\bar h .
$$
不对 $\bar h$ 假定任何下界。把 $h_R$ 作为边长 $1/R$ 的格胞常数函数。以原真空配分归一的普通桥为 $\mu^J_{wt}$，$T_x$ 仍为实际时间。

## 两个密度

存在 $\epsilon>0$，$h_R$ 在局部 $L^{1+\epsilon}$ 有界。任取弱聚点 $h$，它在每个有界区域有正下界。再取子列，有另一局部密度 $\lambda$，满足
$$
 \boxed{\begin{gathered}
     \frac{\alpha}2 h(x)\le \lambda(x)\le C h(x)
                                          \quad\text{几乎处处},\\[2mm]
 \frac{1}{N\bar h}\sum_t\int
      \sum_v \frac{T_v}{N b_R}\,\delta_{(v/R,t/R)}\,d\mu^J_{wt}
           \ \longrightarrow\
                 \lambda(x)\,G(x-y)\,dx\,dy .
 \end{gathered}}                                                    \tag{1}
$$
按局部连续紧支测试收敛，$C$ 与图、外端位置、紧集大小无关。特别，按实际时间在内区取一访，即使整张外面图早已减弱，给定标记后的终点分布仍只按原磁二点乘终点窗。这里给定的是一次标记的位置及外部图，未给定进入内区以后到标记为止的全部步列。

## 外端权的局部一致可积性

在每一个固定倍数大盒中，对任一子立方胞 $D$ 有
$$
                 \operatorname{Avg}_D h_R\le C\min_D h_R            \tag{2}
$$
于充分大 $R$，常数不依赖大盒的固定倍率。由[区间比较](../spectrum/transfer.md)，$g_l\asymp X_l/l^3$，整个固定倍率壳都有普通二点比较。用[内盒平均值下界](trial.md#一条相反方向的平均值不等式)，该步只需要普通壳的比较及完整的大盒。将胞包入同阶中心盒即可，包括有界小胞。大盒的平均有上界，因为它包含 $Q_R$，在 $Q_R$ 上 $h_R$ 的均值为一；下界也由包含关系得到。再用 (2) 得局部逐点正下界。

列出 (2) 的高次可积推论。在任一二进格胞 $D$ 取 $H=h_R$，平均 $a$。对 $l\ge a$，取极大二进子胞使平均大于 $l$，可细分到单点。它们覆盖 $\{H>l\}$，平均至多 $8l$，且每一胞上均有 $H>l/C$。故
$$
              \sum_{H>l} H\le 8l\,\#\{H>l/C\}.
$$
乘 $\epsilon l^{\epsilon-1}$ 从 $a$ 积到无穷，得
$$
       \sum_D H^{1+\epsilon}
             \le a^\epsilon \sum_D H
                +\frac{8\epsilon C^{1+\epsilon}}{1+\epsilon}
                                                   \sum_D H^{1+\epsilon}.
$$
取充分小 $\epsilon>0$ 吸收。包含固定紧集及 $Q_R$ 的同阶二进格胞可任意平移，故局部高次界成立。弱聚点保留局部正下界。

## 内部的普通腿及二荷腿

对非负连续紧支窗 $k,l$，下面在求和时用 $k_i=k(i/R)/N$，$l$ 类似。写
$$
   A_x(k)=F_{xk}/g_R,\quad
   B_x(k,l)=U_x(k,l)/(2 b_R g_R),\quad
   D_x(k)=U_x(w,k)/(2 b_R\bar h).
$$
下标窗按线性求和。固定有界位置区，$A_x(k)\to(Gk)(x/R)$ 一致成立。事实上用全格放大和只保留完整大盒的下界，由[六面比较](../speed/arm.md#在入盒后作三角)，每对内点与全格差至多 $C g_{\lfloor L_R R/2\rfloor}=o(g_R)$，再在全格用分离极限及短距行和。这里和以下可以使用一座趋于无穷的较小完整盒。

作为 $x/R$ 的函数，$B_x(k,l)$ 在有界位置区上有
$$
           B_x(k,l)\ \longrightarrow\ \alpha (Gk)(Gl)
                                 \quad\text{于 }L^1_{\rm loc}.         \tag{3}
$$
全格情形由[一次实际时间矩](../clock/laplace.md#输入)给出弱收敛，分离紧集一致收敛且核非负。先留三点互距正的部分，弱极限在对角无质量，再放开间隙即为所需的 $L^1$ 结论。对改图，Ginibre 给逐项上界，下界在全格有限盒的普通桥中只留未离开完整大盒的项。删去外部边不会使这些路径的权下降，见[实际时间在自由内盒中的比较](trial.md#在原图的自由内盒中保住一次标记)。出盒质量除以 $g_R$ 趋零，乘以固定位置区内的定标时间后仍趋零，由[相对三次矩 (2)](moment.md)在全格有限盒内求和，或用[普通桥高矩](../speed/prefix.md#同时覆盖全部前缀的损失)。这就证明 (3)。

另由[相对三次矩 (2)](moment.md)，
$$
             \frac1N\sum_{x\in Q_{C_0R}}D_x(k)\lesssim_{C_0,k}1 .   \tag{4}
$$
确实用包含 $k$ 支撑及 $Q_{C_0R}$ 的同阶格胞，(2) 控制其中实际外端总质量；[单尺度合格性](../spectrum/transfer.md)使此胞的平滑时间至多为 $C_{C_0,k}N b_R$，平滑指数可取 $7/4$。这一界还允许在 $D_x(k)$ 之和中略掉任意一组总 $h_R$ 质量趋零的终点。

## 改换终点

应用[活动端比较 (1)](../clock/active.md#当前图的一次比较)，把外端的线性单位改成 $1/\bar h$。固定非零的 $k$，取 $r_x=A_x(l)/A_x(k)$。有
$$
   \left|D_x(l)-r_x D_x(k)
      -\frac{h_R(x)}{A_x(k)}B_x(k,l-r_x k)\right|^2
        \le\frac{2 h_R(x) D_x(k)}{A_x(k)}
                            \big[-B_x(l-r_x k,l-r_x k)\big].
                                                                    \tag{5}
$$
在紧集上 $A_x(k)$ 有固定正下界，$r_x$ 一致趋向相应连续比。所括非负项及 $|B_x(k,l-r_xk)|$ 按 (3) 在计数平均下趋零。为与 $h_R$ 相乘，可先限制 $k,l$ 的支撑与当前标记区正距，这时 $B_x(k,l)$ 一致有界，由[短腿上界](../../embedding/association/residence-power.md#结论)和合格性即可，未要求两枚普通腿相互分离。一般情形也有一致上界。按到 $x$ 的两段距离排序并用上述短腿界，上界可分成两项，每项的短腿行和至多 $C N b_R$，长腿行和至多 $C N g_R$，后者用 $\sum_{d\le CR} d^2 X_d/d^3\lesssim X_{CR}$，由无纯接触下增长。两腿都在 $x$ 时按原值一计，单点也由这些行和吸收。因此 (2) 的高次推论使括号乘 $h_R$ 的平均仍趋零。由 (4) 及 Cauchy，(5) 左端开根及另计的 $h_R(x)|B_x(k,l-r_x k)|/A_x(k)$ 的平均均趋零。

对 (1) 左边的正测度取局部聚点，由 (4) 可行。对终点用 $k$ 作测试，所得标记测度为 $D_x(k)$ 乘格胞计数权的极限。除以连续正函数 $Gk$ 记为 $d\Lambda$。上述比较给出聚点正是
$d\Lambda(x)G(x-y)\,dy$，可先对可数稠密的窗族操作。由[同号三角式 (3)](../../large-charge/collisionlimit.md#两条格点比较)，
$$
                  2 D_x(k) A_x(k)\ge B_x(k,k)h_R(x).
$$
取极限有 $d\Lambda\ge(\alpha/2) h(x)\,dx$。最后要证它没有另一个集中的部分。

## 用小胞检验上界

取任意固定小二进数 $\delta>0$，$s=\delta R$，$D$ 为半径 $s$ 的格盒。让 $k$ 是远离它的同一固定窗，在一个固定紧标记区上的应用中可令这个窗离全区至少为该区直径加一，取总质量一。由于无纯接触时普通二点的全区间固定倍率比较，$A_x(k)$ 在区内上、下界之比为模型常数。

对 $k$ 支撑内的每个终点用[两外端的相对矩 (3)](../interiorbox/power.md)，取一次矩。由 $X_s\asymp s^3 g_s$ 和远腿的固定倍率比较，得到
$$
       \frac1N\sum_{x\in D}D_x(k)
           \lesssim
           \frac{b_s}{g_s q_R}\ \sup_{v\in D} A_v(k)
                                    \frac1N\sum_{x\in D} h_R(x),
            \qquad q_R=b_R/g_R.                                    \tag{6}
$$
该处要求的内盒二点下界在每个固定 $\delta$ 可统一取全格值的一半。又由[连续二荷上界](../branch/identity.md#磁读数的全部后果)，
$$
             \lim_R\frac{b_{\delta R}}{g_{\delta R}q_R}
                             =\sqrt{K(\delta)}/G(\delta)\le 2\alpha .
$$
对每个固定倍率令 $R\to\infty$，(6) 在每个开小盒上给出
$\Lambda(D_{\rm cont})\le C\int_{D_{\rm cont}} h$，用弱极限的开集下界及 $h_R$ 的局部高次界。用同一倍率的盒覆盖任意紧集并保留有界重叠，再送倍率到零，得到 $\Lambda\le C h\,dx$。故 $\lambda=d\Lambda/dx$ 满足 (1)。这一论证没有把任意外端与全格普通远端识别，也未用未定的 $\bar h$ 来放大荷二误差。
