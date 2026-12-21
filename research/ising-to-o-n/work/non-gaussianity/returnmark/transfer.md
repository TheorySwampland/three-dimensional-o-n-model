# 任意尺度的锥内标记换端

**研究推导，待复核。** 三维零场最近邻临界自由 XY。用[首次入盒的高度筛选](../height/transfer.md)。这里直接把一份标记时间换成新桥的质量。旧终点计数以后仍保留较粗筛选的全部一次幂。前两节不需要磁场的 Wick 假设 W。

全格上写 $g_l=G(le_1)$，$X_l=\sum_{x\in Q_l}G(x)$，$a_l=X_l/l^3$，$b_l^2=\langle z_0^2\bar z_{le_1}^2\rangle$。给定 $3/2<\rho<3$，用[平滑相对矩](../interiorbox/envelope.md)的单位
$$
        B(d)=\max_{1\le l\le d}(l/d)^\rho b_l,\qquad
                       m(d)=d^3B(d).
$$
特别 $m(d)$ 不减。末节把它和主层的 $s^3 b_s$ 比较。

## 停止以后按小胞换端

给定[主层的入步及旧资料](../height/stop.md)，终点胞 $C$ 边长为 $s$，活动点 $u$，余图 $J$。写 $\mu_{u b}$ 为从 $u$ 续读到 $b$ 的余桥，有总质量 $h_b$，含端点的剩余半径。设 $H_C=\sum_{b\in C}h_b>0$。取 $D_C$ 为以 $c_C$ 为心、半径至少 $10s$ 的固定倍数盒，所需区域的充分大固定倍数仍未动。在这份给定的记录下用
$$
              d\mathbb M=H_C^{-1}\sum_{b\in D_C}d\mu_{u b},
$$
另乘所有新波的独立概率。$\mathbb M\{b\in C\}=1$。先不要求 $\mathbb M$ 的总质量有统一上界。以下 $T$ 均为主层停止以后的实际时间。

用[高度记录](../height/record.md)的 $r_j=2^{-j}s$、$F_{i,j}$、$Q(C)$、$L_C$、$e_C$ 及[较宽的入盒事件](../height/transfer.md#较宽的入盒事件) $D_j(b)$。即在 $C_j=C+Q_{r_j}$ 内给定 $b$，对余路首次进入 $b+Q_{K_1r_j}$ 的步 $\sigma_j(b)$，要求此步存在且在该步以前属于 $Q(C)$ 的各位置 $z$ 满足
$$
                 F_{i,j}(z)\le F_{i,j}(b)+A_1 r_j L_C .
$$
取 $j\ge j_0$，$2^{j_0}>100K_1$。任取 $C_*r_j\le d\le s$，$C_*$ 充分大固定。设 $Y_d(b)$ 是由旧资料、$b$ 和新波确定的集合，满足
$$
 \begin{gathered}
       |y-b|_2\le C_2 d,\qquad e_C\cdot(y-b)\ge c d,\qquad
         \operatorname{dist}_\infty(y,Q(C)^c)\ge s
                          \qquad(y\in Y_d(b)).
 \end{gathered}
$$
常数 $c>0,C_2<\infty$ 固定。取[高度的梯度误差](../height/record.md#高度中的二进扰动)充分小，依赖 $c,C_2$。

先把本层新波全部给定。对每个 $b\in C_j$ 有
$$
 \boxed{\qquad
   \int\mathbf1_{D_j(b)}\frac{T_{Y_d(b)}}{m(d)}\,d\mu_{u b}
       \le\frac{C'}{d^3}
          \sum_{\substack{b'\in D_C\\|b'-b|_\infty\le C_4 d}}
                   \int\mathbf1_{D_j(b)}\,d\mu_{u b'} .
 \qquad}                                                         \tag{1}
$$
右侧仍用所给的旧 $b$ 及其首次入步。目标改成 $b'$ 后没有剩余的时间标记。

为证 (1)，将格点作不交分格，胞 $E$ 边长 $l=\lfloor\kappa d\rfloor$，$\kappa>0$ 充分小固定。只取与 $Y_d(b)$ 相交的胞。每胞的充分大固定倍数邻域在 $Q(C)$ 内，且在 $D_j(b)$ 上到 $\sigma_j(b)$ 时全未动。事实上从 $b$ 对高度作直线积分，邻域内的高度至少 $F_{i,j}(b)+(c/2)d L_C$。取 $C_*$ 大使此值严格超过筛选门槛，且 $\sigma_j(b)$ 的活动位置 $v$ 距所用邻域至少 $c'd$。也可要求 $\operatorname{dist}_\infty(b,E)\ge c'd\ge 4l$。各常数可依次选择，先定未动倍数，再定 $\kappa$，最后增大 $C_*$ 使 $l\asymp d$。

在 $\sigma_j(b)$ 到达时停下，尚不读这次时间及终止选择。用 $J'$ 表示此时的削弱图。胞 $E$ 的局部二点下界
$$
                G^{J'}_{xy}\ge G(x-y)/2 \qquad(x,y\in E)
$$
在任意尺度成立。[自由小盒比较 (2)](../speed/arm.md#在入盒后作三角)的证明仅用六面误差 $C g_H$，$H$ 为完整盒半径，以及 $g_H\lesssim (l/H)g_{6l}$ 和 $G(x-y)\ge g_{6l}$。其后比较 $g_{6l}$ 与盒平均的 (3) 不在这里使用。

对这张图、外端 $v$、远端 $b$ 用[平滑相对矩 (1) 的末段一次矩](../interiorbox/envelope.md)，得
$$
 \begin{aligned}
       \int T_E^{\rm after}\,d\mu^{J'}_{v b}
       &\lesssim \frac{a_{\lfloor c'd\rfloor}}{X_l}\,m(l)
                          \sum_{b'\in E} h'_{b'}\\
       &\lesssim d^{-3} m(d)\sum_{b'\in E} h'_{b'} .
 \end{aligned}                                                     \tag{2}
$$
这里 $h'_{b'}$ 为此时到 $b'$ 的余桥质量。活动端半径同乘两侧，$b$ 的剩余半径至多一，$b'\in E$ 的半径仍为一。第二行用[滑动红外 (1)](../../infrared/scale.md)给出的 $X_l\asymp X_d$，$a_{\lfloor c'd\rfloor}\lesssim a_d$。在一般的远端高矩中分母为 $l^3g_l$，此处分母为 $X_l$ 是关键。

由[停止后换端 (2)](../clock/active.md#截止到任一前缀)，带 $D_j(b)$ 的前缀测度对全部 $b'$ 相同。所取 $E$ 在停止以前的时间均为零，故按此前缀积分，再对 $E$ 求和即得 (1)，因为每个 $b'$ 只计一次。这里 $C_4$ 取充分大固定常数。没有在停止以前按新终点的响应筛过路径。

## 给定新桥后数旧终点

置
$$
      P(j)=\mathbb M\{b\in C_j,\ D_j(b)\}\quad(j\ge j_0),\qquad
      P(j)=\mathbb M(1)\quad(0\le j<j_0).
$$
取 $h$ 为满足 $r_h\ge C_3 d$ 的最大指标，若没有则取零。$C_3$ 充分大固定，有 $h<j,\ r_h\asymp d$。令 $\theta_{h+1}$ 表由 $F_{i,h}$ 到 $F_{i,h+1}$ 的独立波振幅，即[法向分布](../height/normal.md#新一层不需要同点以外的独立性)中的 $\delta$。在[原来的二进扰动](../height/record.md#高度中的二进扰动)中 $\theta_{h+1}=\delta_0/k$。也可用[有空档时的局部高度界](../growth/height.md#每个区间内的局部形状)，此处只涉及当前长段。则
$$
 \boxed{\qquad
     \int_{\{b\in C_j\}}\mathbf1_{D_j(b)}
               \frac{T_{Y_d(b)}}{m(d)}\,d\mathbb M
             \lesssim \theta_{h+1}^{-2}\frac{r_j}{d}\,P(h).
 \qquad}                                                           \tag{3}
$$
常数独立于 $s,d,j,k$ 与旧资料。对旧资料取[原来的入步分布](../height/stop.md)平均，同式成立，右端 $P(h)$ 亦取该平均。

在 (1) 右侧，当 $h\ge j_0$ 时，$b'\in C_h$ 且 $\sigma_h(b')\le\sigma_j(b)$。由[高度差 (1)](../height/record.md#高度中的二进扰动)，对所需各 $z$，
$$
      F_{i,h}(z)-F_{i,h}(b')
           \le (A_1r_j+C C_4 d+C\delta_0 r_h)L_C\le A_1r_h L_C .
$$
故可保留 $D_h(b')$。若 $h<j_0$，只保留 $b'\in D_C$。

此时固定 $b'$ 和一条未加新筛选的完整余桥 $u\to b'$。它的测度不依赖新波。固定除第 $h+1$ 波以外的所有波，分解 $F_{i,j}=F_{i,h+1}\circ\Psi$。较细变换 $\Psi$ 已固定，双向 Lipschitz 常数有界。要保留的 $D_h(b')$ 也已固定。把 $C_j\cap(b'+Q_{\lceil C_4 d\rceil})$ 内所有候选 $b$ 按边长 $r_j$ 的格胞分组。以 $z_\ell$ 为中心，指定步为新桥第一次进入 $z_\ell+Q_{(K_1+2)r_j}$ 的步，记位置为 $x_\ell$。略去未进入者，按时间排序，同次任意。此列表不依赖所余的一波。若该胞有满足 $D_j(b)$ 的旧终点，其指定步不晚于 $\sigma_j(b)$。较早指定步都在 $Q(C)$ 内。同一步的并列直接以距离估计。因此对全部 $m<\ell$，
$$
 F_{i,h+1}(\Psi(x_m))
       \le F_{i,h+1}(\Psi(z_\ell))
                     + C r_j|\nabla F_{i,h+1}(\Psi(z_\ell))|.
$$
像中心互距至少 $c' r_j$，直径 $O(d)$，像入步距像中心 $O(r_j)$。高度 $F_{i,h+1}$ 的相对二阶导数至多 $C/r_h$，各点法向的条件密度至多 $C\theta_{h+1}^{-2}$。由[入步计数 (1)](../sectorstep/angle.md)得候选胞数的条件期望至多 $C\theta_{h+1}^{-2}(d/r_j)^2$。每胞至多 $r_j^3$ 个点，乘 (1) 中的 $d^{-3}$ 即得 (3)。

若 $g_s\gtrsim a_s$，则 $P(j)\lesssim1$ 对所有 $j$ 成立。确实轴值在固定倍数可比，再按[内区平均值下界 (2)](../interior/trial.md#一条相反方向的平均值不等式)在 $D_C$ 上使用双份二访即有 $\sum_{D_C} h_b\lesssim H_C$。这个简化只在主层 $s$ 使用轴值下界。

## 主层合格时按实际磁化率增长付费

现在假设 W。固定 $3/2<\rho_0<3$，只在主层要求 $b_l\le C_0(s/l)^{\rho_0} b_s$ 于 $1\le l\le s$。例如 $X_l/X_s\le C_1(l/s)^p$ 于 $1\le l\le s$，$p>2/3$ 时，可用[自动合格 (2)](../ratio/record.md)。允许其它尺度有纯接触子列。

给定 $\epsilon>0$，可取 $\rho_0<\rho<3$，使每个固定整数 $k\ge1$ 及充分大二进 $s$，对所有二进 $s2^{-k}\le d\le s$，
$$
 \boxed{\qquad
      \frac{m(d)}{s^3 b_s}
          \lesssim_{\epsilon,\rho_0,C_0}
                 (s/d)^\epsilon\,\frac{X_d}{X_s}.
 \qquad}                                                           \tag{4}
$$
常数与 $k$ 无关，充分大的门槛可以依赖 $k$。没有对 $d$ 作合格性假设。

在二进 $l\le d$ 中最大化 $l^\rho b_l$，得 $l$。因轴向单调，把一般整数向下取二次幂，故 $B(d)\le 2^\rho(l/d)^\rho b_l$。所取 $l$ 自身二荷合格于 $\rho$，且
$$
       d^\rho b_s\le l^\rho b_l\le C_0 s^{\rho_0} l^{\rho-\rho_0} b_s,
       \qquad l/s\gtrsim (d/s)^{\rho/(\rho-\rho_0)}.
$$
由[合格壳比较 (3)](../../embedding/association/residence-power.md#结论)，$g_l\asymp a_l$、$g_s\asymp a_s$。从 $l$ 向外到 $s$ 用[单个纪录的传递 (2)](../spectrum/transfer.md#只在起点作假设)，得 $b_l/g_l\lesssim b_s/g_s$。这里 $s/l$ 对每个固定 $k$ 只在有限个二次幂中取值，故能取同一半径门槛，而比值常数独立于 $k$。于是
$$
      \frac{m(d)}{s^3 b_s}
         \lesssim (d/l)^{3-\rho}\frac{X_l}{X_s}
         \lesssim (s/d)^{\rho_0(3-\rho)/(\rho-\rho_0)}
                              \frac{X_d}{X_s}.
$$
取 $\rho$ 充分接近三即得 (4)。

特别若锥内时间势在每一档用 $X_d/X_s$ 作单位，则 (3) 的左端改用 $T_{Y_d(b)}/[(s^3 b_s)X_d/X_s]$，右端只多付 $C_\epsilon 2^{\epsilon k}$。在[长段逐档递推 (4)](../growth/long.md#自粗到细)的 $j-h\ge\lceil\xi k\rceil$ 范围，可取 $\epsilon<\xi^2/2$，由 $2^{-\xi(j-h)}$ 吸收该因子及波密度中的 $k^2$。此处换端不另损失 $P(h)$ 的幂。
