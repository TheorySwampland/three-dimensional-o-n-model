# 有场贯穿的开边增量与局部短路的未归一质量

**研究推导，待复核。** 将[普通桥的开边增量](../../../ising-to-o-n/work/xy-cft/row/join.md)用在两端都是真场腿的图。结合[幂距离的线性重抽](sheath.md#一次重抽只需控制线性和)，一段穿盒路如果很短，整个盒中有许多小窗，各自都能向含路簇贡献横向质量。用开边增量控制这些窗的共同贡献，可在**未除以端角曲率**的测度下给出短路界，代价只含测试盒的二荷尺度。

## 任意有限图

取非负纵场 $h=u+v$，$K_h(i,j)=\langle Y_iY_j\rangle_h$，$M_{ij}=\langle z_i z_j\rangle_h$。写 $r_i=|Y_i|$，取横向 FK 图，$L_{ab}=r_a r_b\mathbf1_{\{a\leftrightarrow b\}}$，非负表作双线性延拓。按[真实横向路和补开](../../../ising-to-o-n/work/xy-cft/arm/attach.md#路径给定后的补开)在 $L_{uv}$ 加权的图上读出记录 $\omega=(\gamma,p)$，$\gamma$ 是有序步列，$p$ 是余振幅。记录的测度 $\mu=\mu_{uv,h}$ 质量为 $T=K_h(u,v)$。记
$$
 J_\omega(i,j)=\mathbb E[L_{ij}\mid \omega]-K_{p,h}(i,j).
$$
右侧第一项给定记录后在含路的原图上取值，第二项在真实余图中计算，包含全部场。则
$$
 \boxed{\qquad
    J_\omega(i,j)\ge0,\qquad
    \int J_\omega(i,j)\,d\mu\le M_{ij}.
       \qquad}                                                     \tag{1}
$$
第一个符号逐项成立，因为补开只会增大横向绝对值和连通性。用[指定真配偶](../../../ising-to-o-n/work/xy-cft/arm/pairing.md)的 $W$，并按独立簇号展开四点，有
$$
 \begin{aligned}
   \int J_\omega(i,j)\,d\mu
     &=\mathbb E L_{uv}L_{ij}-W(uv\mid ij)\\
     &\le \langle Y_uY_vY_iY_j\rangle_h-W(uv\mid ij)
       =W(ui\mid vj)+W(uj\mid vi)\\
     &\le W(hi\mid hj)=M_{ij}.
 \end{aligned}
$$
最后的等式见[两枚同号腿接场](../../../ising-to-o-n/work/xy-cft/pressure/fractional.md#一对位置的损失)。只须将给定直配的两条路的颜色换回纵色；同号复腿的直接互配收缩为零。各式允许点重合。特别地，对原图含路簇 $A$ 及任意非负表 $f$，逐记录有
$$
     \bigg(\mathbb E\bigg[\sum_{i\in A} f_i r_i\ \bigg|\ \omega
                           \bigg]\bigg)^2
                    \le J_\omega(f,f)+K_{p,h}(f,f).                 \tag{2}
$$
在 (2) 中 $f$ 可以依赖记录；使用 (1) 前须换回确定性上界。

## 穿越一座小盒

取[前页](sheath.md)的临界三维 XY、非零全格距磁场极限、$g_r=a_r^2,b_r$，置 $d_r=b_r/g_r$。有限图在 $Q_N$ 内保持完整，内部无场。仍可嵌在周期柱中。全图度数、边强和纵场强一致有界。取
$$
    w=W_{\lfloor N/8\rfloor}\le\epsilon_0 a_s,\qquad
    1\le r\le s\le N/1000,\qquad U_*=w^2d_s .
$$
$W_l$ 为半径 $l$ 的立方格盒外全钉第一轴正向时的中心磁化，$\epsilon_0$ 取固定充分小的数。写 $S$ 为所抽横向路访问的不同点集，$\mathcal H_r$ 为 $S\cap Q_r$ 中有一条连通路的最大范数直径至少为 $r/2$ 的事件。取充分小的固定 $\eta>0$，$D=\max(2,\lfloor r^\eta\rfloor)$。则
$$
 \boxed{\quad
     \int_{\mathcal H_r}
          \exp\left(-C\frac{D b_D}{r}\,|S\cap Q_{2r}|\right)d\mu
                   \le C'\frac{U_*}{b_r}.
       \quad}                                                       \tag{3}
$$
可直接令 $\mu=\mu_{hh,h}$，此时常数可乘二，或把场腿等分成两组后乘四。没有用 $T$ 的上界，没有命中处的时间取样。特别是 $|S\cap Q_{2r}|\le A r/(D b_D)$ 的穿越总质量至多 $C'e^{CA}U_*/b_r$。

### 两个确定的误差

记 $C_h(i,j)=\langle z_i\bar z_j\rangle_h$，$C_h^p$ 是带振幅读数。置 $E_\omega=C_h-C_h^p$。由[旋转式](../../../ising-to-o-n/work/xy-cft/pressure/fractional.md#一对位置的损失)及 (1)，对 $i,j\in Q_{3r}$，
$$
    J_\omega,E_\omega\ge0\ \text{逐项},\qquad
    \int(J_\omega+E_\omega)(i,j)\,d\mu
       \le 3 M_{ij}\lesssim g_r\,U_*/b_r ,\qquad
    \mu\{i\in S\}\lesssim U_* .                                     \tag{4}
$$
确实在 $M$ 中可把 $Q_N$ 外全钉，再用[内区同号荷上界](../../../ising-to-o-n/work/xy-cft/pressure/net.md#同一尺度的输入)得 $M_{ij}\lesssim U_*/d_{1\vee|i-j|}\lesssim U_*/d_r$，在大于 $s$ 的固定倍数距离直接用 $M_{ij}\le w^2$。同点 $M_{ii}\lesssim U_*$。最后一项由 $E_\omega(i,i)=1-p_i^2$，已访问点给定步列后的这个量的平均至少为固定正数。

令 $F$ 为 $Q_{3r}$ 上均匀概率。给定大整数 $n\le \sqrt r$，先去掉
$$
   (J_\omega+E_\omega)(F,F)>\delta n^{-6}g_r
                 \quad\text{或}\quad F(S)>\delta n^{-3}
$$
的记录，$\delta$ 充分小固定。坏记录总质量至多 $C_\delta n^6 U_*/b_r$。下文称其余记录为好记录。若 $n>\sqrt r$，直接用 (4) 逐点求和，$\mu(\mathcal H_r)\le C r^3 U_*\le C n^6 U_*/b_r$。

### 给定支撑后选择小窗

只看
$$
    \mathcal E_H=\mathcal H_r\cap
      \{ |S\cap Q_{2r}|\le H r/(D b_D)\},\qquad H\ge1 .
$$
从 $S$ 确定一条见证路。选定足够大的常数 $L$，令 $l=\lfloor c_*r/n\rfloor$，$c_*>0$ 只依赖 $L$ 且充分小。可沿见证路在一根轴上的递增层次选取 $n$ 个中心 $x_j$，使
$$
       |x_j-x_k|_\infty\ge 5Ll\,|j-k|,\qquad
             Q_{Ll}(x_j)\subset Q_{2r}.
$$
略去投影区间最初及末尾的四分之一即可。在每个中心后取至第一次走出 $Q_l(x_j)$ 的前一段，因此有某个坐标方向上连续 $l$ 层的路点各一个。各窗的方向可以不同。大于一半或等于一半的中心满足
$$
               |S\cap Q_{Ll}(x_j)|\le C H l/(D b_D),                \tag{5}
$$
因为各大盒不交。仅保留这些中心，以下就这批求平均。若 $r$ 有界，用 (4) 已足够；否则 $l$ 可取充分大。

在每个保留的中心置边长 $l$ 的体窗均匀概率 $f_j$。写
$$
    P_j=a_l^{-1}\mathbb E\left[\sum_{x\in A} f_j(x)r_x
                                                    \mid \omega\right].
$$
对好记录有
$$
                     \operatorname{avg}_j P_j\le C n^{-1/2}.        \tag{6}
$$
事实上用 (2) 取 $\bar f=\operatorname{avg}_j f_j\le C n^3 F$，其 $J$ 项至多 $C\delta g_r$。对任意 $i,j\in Q_{3r}$，$2K_{p,h}(i,j)\le C_h^p(i,j)\le 2G_\infty(i,j)+w^2$，由外钉及同号矩界。$G_\infty$ 是全格撤场单分量核。每对窗的平均至多 $C g_l(1+|j-k|)^{-q}$，其中任取 $1<q<2\Delta$，同一窗用体积行和。故 $K_{p,h}(\bar f,\bar f)\lesssim g_l/n+w^2\lesssim g_l/n$，$g_r\lesssim g_l/n$，得 (6)。

### 只在支撑给定后平均余振幅

在每个保留中心把所取 $l$ 点的各 $1/l$ 质量在半径 $D$ 的格盒内摊开，得 $\ell_j$。余图测试一律在 $V=Q_{\lfloor N/2\rfloor}$ 外钉正，场记为 $H_0$。由
$$
  2(G_\infty-G_{V,p})(x,y)\le E_\omega(x,y)+2w^2
                   \qquad(x,y\in Q_{3r})
$$
及 $f_j\le Cn^3 F$，每个好记录在全部窗上都满足[体窗条件 (2)](sheath.md#一次重抽只需控制线性和)，这里 $G_{V,p}$ 是 $V$ 内撤场的余图核。此式由同文[两次外钉](sheath.md#固定支撑和逐层自选)得出。取 $f'_j$ 为裁剪后的概率。由[线性重抽 (3)](sheath.md#一次重抽只需控制线性和)，
$$
         K_{p,H_0}(f'_j,\ell_j)
                          \le C g_l (P_j^{1/2}+P_j) .               \tag{7}
$$
该步只需小窗及其局部重抽邻域都在 $V$ 内，且 $w\le\epsilon_0 a_l$。取 $d=1,\xi=1/2$，因 $l\gtrsim\sqrt r$，可在开始时把允许的距离指数减半。这里没有使用 $W_l\lesssim a_l$。

对好记录，从 $f'_j$ 到 $y\in\operatorname{supp}\ell_j$ 的未削弱测试路，先只保留留在 $Q_{Ll}(x_j)$ 中的部分，质量仍至少 $c g_l$。确实在全格零场上用[离盒上界及正场后的保留](../../../ising-to-o-n/work/xy-cft/arm/transfer.md#真实外端)，$L$ 充分大及 $w/a_l$ 充分小即可，逐个起点都成立。于是[局部二荷势的 Jensen 比较](../../../ising-to-o-n/work/xy-cft/amplitude/potential.md#给定路径的局部势)给出
$$
 \begin{aligned}
        K_{p,H_0}(f'_j,\ell_j)&\ge c g_l \exp(-C B_j),\\
   B_j&=\sum_{x\in S\cap Q_{Ll}(x_j)}
        (-\log p_x)\sum_y\ell_j(y)b_{\min(l,1\vee|x-y|_\infty)} .
 \end{aligned}                                                      \tag{8}
$$
关键是 $B_j$ 本身不读好记录事件或裁剪位置。对所有给定的 $S$ 用[支撑保持的次数估计](../../../ising-to-o-n/work/xy-cft/channel/potential.md#保留边支撑的两次删除)，有 $\mathbb E[-\log p_x\mid S]\lesssim 1$。又对每个 $x$，$\ell_j(Q_k(x))\le C(k/l)\min(1,(k/D)^2)$ 于 $1\le k\le l$，因此 (8) 内和至多 $C D b_D/l$，只用 $1<D_2<3$。由 (5)，在 $\mathcal E_H$ 的各个支撑上，
$$
           \mathbb E[\operatorname{avg}_j B_j\mid S]\le C H.
$$
至少一半条件质量有 $\operatorname{avg}_j B_j\le 2CH$。若又是好记录，则合用 (6)–(8) 及 Jensen 有
$$
                     c e^{-C' H}\le C n^{-1/4}.
$$
选 $n=\lceil e^{C_1 H}\rceil$ 使其不可能。故 $\mu(\mathcal E_H)\le C n^6 U_*/b_r$，包括前述 $n>\sqrt r$ 情形。按 $H$ 的整数档求和，增大负指数的系数，即得 (3)。

## 与标准柱直接比较

仍假定非零全格距磁极限。改用[横向周期柱](sheath.md#同一半径的柱)消去侧边，记曲率为 $\widehat T_R\ge T_R$。取
$$
    N=\lfloor R/8\rfloor,\quad
    w=W_{\lfloor N/8\rfloor}\le\epsilon_0 a_s,\quad
    1\le s\le N/1000,\quad D=\max(2,\lfloor s^\eta\rfloor).
$$
取 $2/(2+D_2-2\Delta)<p<1$，则
$$
 \boxed{\qquad
     T_R\le\widehat T_R\le C_p
            (R/s)^2\,\frac{w^2}{g_s}\,
                      (s^2 b_s)^p D b_D^p .
      \qquad}                                                      \tag{9}
$$
缩小 $\eta$ 以使 $(s^2 b_s)^p D b_D^p$ 有固定正下界。可总取满足条件的最大二进 $s$，由[一臂上界](../shell/same.md#中面的一臂单位) $w\to0$。这里允许 $R/s$ 无界。

取 $|x_1|\le s$ 的中心条带，用 $O((R/s)^2)$ 个半径 $s$ 的盒子，使每条贯穿至少有一次 $\mathcal H_s$ 成立。可先按步列取一枚中面点，再用最近的网格中心，跟到首出其半径 $s$ 的盒即可。

### 三根轴同时读层

现在只在一座半径 $s$ 的候选盒上计算，相对中心取坐标。令
$$
   n_{i,k}=|S\cap Q_{2s}\cap\{x_i=k\}|,\qquad
   P_{i,j}=\sum_{|k|\le 2s} b_{\min(s,\max(D,|j-k|))}\, n_{i,k},
                \quad i=1,2,3 .
$$
固定足够小的 $\delta_1>0$，有
$$
    \mu\left(\mathcal H_s,\ \max_i
           \#\{|j|\le s:P_{i,j}>1\}<\delta_1 s\right)
                              \le C w^2/g_s .                       \tag{10}
$$
这是 (3) 证明的另一种应用。先取固定大 $n$，取 $l=\lfloor c_*s/n\rfloor$，再使 $\delta_1s\le l/4$。选窗时仍取 $n$ 个中心，在各窗的见证路上必有某个方向 $i$ 覆盖连续 $l$ 层。因三轴同时满足条件，该方向至少一半的层有 $P_{i,j}\le1$。只在这些层选点，均匀赋权后照旧摊开。对任一入选点 $z$，在 $Q_D(z)$ 中摊开的质量对 $x\in Q_{Ll}(x_j)$ 的二荷势贡献，除以所摊总质量，至多为
$$
                  C_L b_{\min(s,\max(D,|x_i-z_i|))}.
$$
这是因为距离在 $2D$ 以内可直接对三维盒平均，在更远处用固定倍数比较，且 $|x-z|\le (L+1)l$。因此仍有条件于 $S$ 时 $\mathbb E B_j\le C_L$，无需 (5)。证明 (6)–(8) 的常数不依赖 $n$，令 $n$ 足够大，一样迫使至少一半的条件质量是坏记录。由 (4) 得 (10)。小 $s$ 直接用同点界。

剩余路至少在一根轴的 $\delta_1 s$ 层上有 $P_{i,j}>1$。对每一层的边长至多 $s/10$ 的小方块，用[整层分数矩证明 (10)](sheath.md#按整层积分的幂次上界)在半径 $s$ 上保留系数 $w^2/g_s$；先选方块直径小于 $s/4$，检测点取该面内距块心 $s$ 处，完整邻域及场强上界相同。每层只有固定多份。故三个方向都满足
$$
        \int n_{i,k}^p\,d\mu\lesssim_p (w^2/g_s)(s^2 b_s)^p .
$$
由 $p<1$ 的次可加性和 $pD_2>1$，得到
$$
   \frac{1}{s}\sum_{i=1}^3\sum_{|j|\le s}
                   \int P_{i,j}^p\,d\mu
           \lesssim_p (w^2/g_s)(s^2 b_s)^p D b_D^p .
$$
除以 $\delta_1$ 即给剩余路的质量上界。合并 (10) 并对所有候选盒相加，得到 (9)。只按整条路的总点数先求和再取 $p$ 次幂，可能损失 $(s/D)^{1-p}$，所以这里在三个方向都先保留分层。

(9) 不预设硬边界的一臂已在普通磁单位上有界，改由同一根柱所见的自然尺度 $s$ 计费。仍未排除柱曲率随半径增长。
