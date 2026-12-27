# 核心点的稀疏时间及停后余程

研究推导，待复核。取[单表条件](support.md#点集和少量例外位置组)及[横向行暂界 (1)](label.md#两个弱端以外只收互不相交的横向核)。$D$ 在任意一条路或数条路上始终只计 $A$ 中的时间。$F$ 是可用作终点或辅助点的较大集合，$A\subset A_0\subset F$。所有时间都在实际平方半径单位。

## 结论

取充分小的固定 $\epsilon>0$。取充分大固定 $P_*$，再将[标签矩 (4)、(9)](label.md#稀疏矩和剩余的三种读数)中的奇数阶选得足够大。对余图 $p$，令
$$
 \begin{split}
 Z&=\lambda\#\{y\in F:m_y^p<c_0m\},\\
 W&=\lambda\sum_{s^{1-\kappa}\le t\le s,\ t\ {\rm 二进}}
          (s/t)^{1/2}\#\{y\in A:\text{在 }t\text{ 处不满足辅助条件}\},\\
 \mathscr R&=K_p(u,b)+R_{\rm dir}+R_{\rm field}
       +\sum_{t}(t/s)^8\sum_{\psi\in\Psi_t}R_\psi .
 \end{split}                                                        \tag{1}
$$
辅助条件指[环带 (2)](label.md#稀疏矩和剩余的三种读数)，常数足够小，$c_0$ 小于 $F$ 上初始磁化下界系数的四分之一。最后的和取同样的二进档。以下写 $K=K_p(u,b), H=H_p(u,b)$。有
$$
 \boxed{\begin{aligned}
    \mathbb E_u^p D/T_* &\lesssim_\epsilon
       1+J_s^+ + R^{1/2+\epsilon}(1+W)^\epsilon
                    (1+Z)^2(1+J_s^+)^\epsilon,\\
    \int D/T_*\,d\mu^p_{ub}
       &\lesssim_\epsilon R^{1/2+\epsilon}(1+W)^\epsilon
          \left[K+H+(1+Z)^2 K^{1-1/M}\mathscr R^{1/M}\right].
 \end{aligned}}                                                       \tag{2}
$$
$M$ 可取任意充分大的奇数，零分母时忽略该项。在起始图可进一步将第二行右边改成
$$
                       C_\epsilon R^{1/2+\epsilon} m_u m_b.         \tag{3}
$$
另有以下局部估计，$u\in F$，$z$ 为盒内任意位置，$k$ 预先固定：
$$
              \int (T_{Q_{2s}(z)}/\Gamma_s)^k d\mu^p_{u h}
                          \lesssim_k m.                              \tag{4}
$$
(4) 对任意余图成立，常数不读 $R$。

## 选择集中的尺度

先证明两个稀疏估计。对任意 $E\subset A$，写 $L=\lambda |E|$。若 $E$ 上均有 $m_y^p\ge c_0 m$ 且 $L\le1$，则对某个 $\sigma<\alpha<1/2$ 有
$$
           \mathbb E_u^p T_E/T_*
               \lesssim_\epsilon R^{1/2+\epsilon} L^\alpha
                                       (1+W)^\epsilon .             \tag{5}
$$
这里 $\sigma$ 是[普通积分幂](support.md#点集和少量例外位置组)。对于任意 $E$，只要 $L\lesssim Z$，有
$$
 \begin{split}
       \mathbb E_u^p T_E/T_* &\lesssim_\epsilon
           R^{1/2+\epsilon}(1+W)^\epsilon(1+Z)^2(1+J_s^+)^\epsilon,\\
       \int T_E/T_*\,d\mu^p_{ub}&\lesssim_\epsilon
           R^{1/2+\epsilon}(1+W)^\epsilon(1+Z)^2
                                   K^{1-1/M}\mathscr R^{1/M}.
 \end{split}                                                        \tag{6}
$$

沿用[选择集中的盒 (2)–(3)](../../../ising-to-o-n/work/xy-cft/pulse/sparse.md#选取集中的盒)。在每条实际路上最大化 $(s/r)^\gamma T_{E\cap Q}$，$r\le s$ 取二进值，$Q$ 用边长至多 $10r$ 的覆盖，同档重叠有界，每个半径 $r$ 的球能用有界个这种盒覆盖。另加全图一个候选，此时记 $r=s$。所选盒满足
$$
        T_{E\cap Q}\ge v^\gamma T_E,\qquad
        \sup_z T_{E\cap Q\cap Q_j(z)}
                   \lesssim(j/r)^\gamma T_{E\cap Q},\quad
                v=r/s,\quad 1\le j\le r .                         \tag{7}
$$
$\gamma>0$ 充分小。若 $r$ 有界，$T_E/T_*\lesssim s^\gamma/T_*$，在 (5) 中也足够，因为 $L\ge\lambda,\ U\gtrsim s^{-p},\ \lambda\le s^{-3}$ 且 $\alpha<1/2$。

对每个候选盒内的 $E$ 点，从不超过 $c_3 r$ 的最大二进格长起，逐次减半至 $s^{1-\kappa}$，按首次满足辅助条件的位置分档，档号 $n\ge0$。没有可用的一档时收进最后的剩余档。若起始档就小于下限，直接收进剩余档，记 $n=0$。各普通档的 $t\asymp c_3 r\,2^{-n}$，剩余档也以这个可比的实数作记账，实际不作辅助。记 $L_{Q,n}=\lambda |E_{Q,n}|$。同档满足
$$
  \sum_Q L_{Q,n}\lesssim L,\qquad
  L_{Q,n}\lesssim
        \min\{L,\ v^3,\ (1+W) 2^{-n/2}\}                           \tag{8}
$$
在局部盒成立。全图候选没有 $v^3$ 的限制，最后一项可改为 $(1+W)(1+L)2^{-n/2}$。事实上 $n\ge1$ 时这些点在上一档均失败，(1) 已计其体积。

取很小的 $\eta>0$。所选盒有一档承担至少 $c_\eta2^{-\eta n}T_{E\cap Q}$。设
$$
              l=\lfloor c_4 r\,2^{-2\eta n/\gamma}\rfloor.
$$
先取 $\eta<\gamma/4$，再取充分小 $c_4$，最后 $c_3$ 更小，使 $t/l$ 满足标签估计。在所用非有界 $r$ 上 $l\ge1$。对该档按时间独立抽取 $M'=4M+1$ 点，由 (7) 任一对距离小于 $l$ 的概率总和至多 $C (M')^2 c_4^\gamma 2^{-\eta n}/c_\eta<1/2$。在互距足够的 $M'$ 点中，要么有 $M$ 个点不含坏对和坏三元组，要么至少有 $M$ 个互不相交的坏组。后者用极大不交族，每个坏组至多占三点。由并界，在这两类中至少一类在其相应的 $M$ 次或 $M'$ 次抽样中概率有正下界。因而在相应路上
$$
      (T_E/T_*)^j\lesssim_{M,\eta}
              v^{-j\gamma} 2^{j\eta n}
           \sum_{\text{该类的 }j\text{ 点}}
                                 \prod_i (T_{y_i}/T_*),            \tag{9}
$$
$j=M$ 或 $M'$。在剩余档直接取互距足够的 $M$ 个点，不要求有好组。先在各档对盒求和再作积分和开根，所选盒和档依赖路径不影响该步。

## 计算各档

普通档的第一类用[有辅助的 (4)](label.md#稀疏矩和剩余的三种读数)。其中的 $A_E$ 一律用整个 $E$ 的期望，时间标记属于 $E_{Q,n}\subset E$。两弱端式用 $\mathscr R_t\le (s/t)^8\mathscr R$。先对盒求和，留下一个 $L_{Q,n}$ 用总和支付，再取 $M$ 次根。除了单端的 $(1+A_E+J_s^+)^{1/M}$（高磁点去掉 $J_s^+$）或双端的 $K^{1-1/M}\mathscr R^{1/M}$，局部盒每档贡献至多
$$
 C_M R^{1/2}
  v^{-\gamma}2^{\eta n}
     (s/t)^{C/M} (r/l)^C (s/l)^p
       L^{1/M}\max_Q L_{Q,n}^{\,1-1/P_*-11/M}.                    \tag{10}
$$
高次项 $L_{Q,n}^{M+1}$ 在局部盒由 $L_{Q,n}\lesssim1$ 并入。全图一档时 $v=1$，$L_{Q,n}\le1$ 的项用 $L_{Q,n}^{1/2-10/M}$，较大时用 $L_{Q,n}^{1+1/M}$，无须留一份对盒求和。

在局部盒中，预选 $\alpha$ 使 $\sigma<\alpha<1/2$。可取 $\beta>p/3$、极小的 $\omega_0>0$ 和 $P_*$ 足够大，使
$$
                    \alpha+\beta+\omega_0<1-1/P_* .
$$
在 (8) 的三项上分别花这些幂，额外的幂用 $L_{Q,n}\lesssim1$。在全图候选取 $\alpha+\omega_0<1/2$，$L_{Q,n}>1$ 时只取 $\omega_0$ 换 $2^{-n\omega_0/2}$，其余用 $L$ 上盖。取 $\gamma<3\beta-p$，再取 $\eta$ 使 $\eta(1+2(C+p)/\gamma)<\omega_0/4$。最后 $M$ 足够大，$v$ 与 $2^{-n}$ 都有可和正幂。故好组项给 (5) 或 (6) 的相应上盖，(6) 在吸收前的 $1+Z$ 的幂可取至多 $3/2$。

说明两种粗估计都不影响上述参数。用[无辅助 (9)–(10)](label.md#无辅助点时的粗估计)，除沿用的首项系数外，每档开根后只多 $s^{(C_0+o(1))/j}$，局部体积幂可取 $1-5/j$，全图小体积可取 $1-4/j$。若 $j=M'$，用 $K\le\mathscr R$ 将 $K^{1-1/j}\mathscr R^{1/j}$ 放大到 $M$ 的版本。

* 若 $|E_{Q,n}|\le s^{3-c/4}$，则 $L_{Q,n}\le s^{-c/4}$，局部或全图小体积多出的固定正幂可吸收上述损失。
* 若是有 $M$ 个不交坏组的项，且规模大于此数，[不交坏组 (10)](label.md#无辅助点时的粗估计)在开根后仍给 $s^{-c'}$ 的固定负幂，足以吸收。
* 剩余档若不属小体积情形，必有 $v\lesssim s^{-\kappa/2}$ 或 $2^{-n}\lesssim s^{-\kappa/2}$。在 (10) 的两个几何级数中预留一半余量，同样足够。

这里 $C$ 在 $\omega^{CM}$ 的指数中可固定不读 $M$，因而先选 $\eta$，后增大 $M$，不会让可和余量失效。$c_3,c_4$ 最后才按所需阶数固定。$\omega_0$ 先取小于 $\epsilon/4$，取 $1/M$ 充分小，将含 $A_E^{1/M}$ 的项用 Young 吸收。$R^{1/2}$ 变成至多 $R^{1/2+\epsilon}$，(5) 的 $L\le1$ 故吸收后小量幂不减。得 (5)、(6)。

## 两枚终点

对 $A$ 中 $m_y^p\ge c_0 m$ 的点，用[中间端换位](../../../ising-to-o-n/work/xy-cft/amplitude/face.md#通过一个中间端换位)
$$
        B_y^p(u,b)\lesssim m^{-1}
         \{K_p(b,y)B_y^p(u,h)+K_p(u,y)B_y^p(b,h)\}.
$$
令 $\mathcal P_y=K_p(b,y)/(m_b^p m)$，零磁化时跳过。$\lambda\sum_y\mathcal P_y=1$。任取这些点的子集 $I$，$\lambda |I|\le1$，由[普通行上盖 (2)](support.md#点集和少量例外位置组)及 $G_p\le G$ 得
$$
     \sup_{y\in I}\frac1{|I|}\sum_{i\in I} K_p(y,i)
              \lesssim m^2 (\lambda|I|)^{-\sigma}.
$$
对 $I$ 的均匀概率使用[横向极大值 (2)](../../../ising-to-o-n/work/xy-cft/antibubble/maximum.md#比值不等式)，即
$\lambda\sum_{y\in I}\mathcal P_y\lesssim(\lambda|I|)^{1-\sigma}$。将高磁点按 $\mathcal P_y$ 降序每 $\lfloor1/\lambda\rfloor$ 点一组，第一组再按序号分二进档。在第 $j$ 至 $2j$ 位，$\mathcal P_y\lesssim(\lambda j)^{-\sigma}$，相应的归一时间由 (5) 付 $(\lambda j)^\alpha$。其余各组的最大值之和由前一组的平均值之和控制。因此高磁点的 $\int T/T_*\,d\mu^p_{ub}$ 至多
$$
         C_\epsilon R^{1/2+\epsilon}(1+W)^\epsilon
              m_u^p m_b^p
           \le C_\epsilon R^{1/2+\epsilon}(1+W)^\epsilon(K+H).
$$
末式用纵向 Ginibre。余点用 (6)。在初始图全部点均属高磁点，且 $W=0$，这也证明 (3)。

## 一端接场

取 $t_0\asymp\eta_0s$ 二进，$\eta_0$ 充分小。对 $y\in A$，若 $m_y^p\ge c_0m$ 且 $t_0$ 环带内低磁 $F$ 点比例不到四分之一，则有不少于固定比例的 $v\in F$ 满足
$$
                  K_p(y,v)\gtrsim m^2,\qquad
                  B_y^p(v,h)\lesssim_{\eta_0} mU .
$$
选好对，$G_p(y,v)\ge m_y^p m_v^p$，而 $H_p(y,v)\le H_{yv}\lesssim m^2\eta_0^\delta+o(m^2)$。第二项用混合好对上盖。故不适用的 $y$ 组成的 $E$ 有 $\lambda |E|\lesssim Z$，由环带计数。

对适用点取满足两条要求的 $v$ 的均匀概率 $f_y$，用[一次换端 (5)](../../../ising-to-o-n/work/xy-cft/pulse/path.md#一次换端)，
$$
 B_y^p(u,h)\lesssim m^{-1} B_y^p(u,f_y)+(U/m)K_p(u,y).
$$
首项对 $y$ 求和，以 $f_y(v)\lesssim s^{-3}\mathbf1_{\{|v-y|\le2s\}}$ 作上盖，$\sum_v$ 补场端后至多 $C m_u^p\Gamma_s J_s^+/(hm s^3)$。次项求和直接 Ward。非适用点用 (6)，即得 (2) 首行。

## 任意起点到一只局部盒

证明 (4)。这里只需对 $k$ 充分大的奇数作证，其余用 $m_u^p\le C m$ 和 Hölder。对半径 $2s$ 的盒用 (7)，$E=A\cap Q_{2s}(z)$。只用局部候选盒，可在顶层包括 $Q_{2s}(z)$。在所选 $r$ 档抽取 $k$ 枚互距至少 $c_k r$ 的标记，并要求它们离 $u$ 也至少 $c_k r$。由 (7) 同样有至少一半的概率。取切口后只需估
$$
                         C(2\sum_i\sigma_i y_i-u-\star),
$$
因为给定余图的磁词可直接补满，不需要换出 $u$。若 $r\ge s^{1-\kappa/2}$，好位置组用[完整词 (5)](label.md#完整图中的二荷中心)，$u$ 是普通单腿，不需要它在标记盒内。具体在该式的证明中中心只有二荷位置，$u$ 到每处至少 $c_k r$，故给 $a_r$ 即可。$\star$ 与一枚二荷同组时用混合好对的 $C a_r b_r$，未引入 $s/r$ 损失。匹配只在标记之间。每个自由端的 $W$ 求和由局部 (8) 给 $C_k r^3(s/r)^{3/P_*}$，故标记和至多
$$
                  C_k a_r (r^3 b_r)^k (s/r)^{3k/P_*}.
$$
若位置组有坏对或坏三元组，先用初始图的 (5) [次幂上盖](support.md#点集和少量例外位置组)，对 $u$ 固定后坏组占比仍为负幂。确实触及 $u$ 的坏对或坏三元组剩下的位置计数分别至多 $s^{3-c}$ 或 $s^{6-c}$，未触及者可先任留一点再用同一界。除回 $r^3$ 或 $r^6$，由 $10\kappa<c$ 得到固定负幂。小于 $s^{1-\kappa/2}$ 的档不区分好坏，直接用次幂。每档盒数至多 $C (s/r)^3$，乘回 (7) 的 $(s/r)^{k\gamma}$ 后，除以 $m\Gamma_s^k$ 得到不超过
$$
        C_k(r/s)^{k(3-p-3/P_*-\gamma)-3-p/2}
$$
及小尺度的次幂。可取 $P_*$ 大、$\gamma$ 小、$k$ 大后求和。有界底层用单点时间不超过一及路径质量至多 $C m$。这给 (4)，全程没有假定给定表后平移不变。
