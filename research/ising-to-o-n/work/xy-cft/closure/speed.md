# 不必有活动下界的非磁速度方程

**原格推导，待复核。** C135 在 [C134](matching.md#结论) 的所有窗口使用同一组固定精度。记 $V(t)$ 为完整物理速度，$M=M_3(t)$，$S_{\rm x}=S_{\rm bot}\oplus S_{\rm hi}$，$P_{\rm bot}$ 也表示取值在 $S_{\rm x}$ 的投影。$e_t$ 是 C134 的任一组非磁三次列，$R_{t,l}=\int_0^l e^{-uM}\,du$。所有 $O_\star$ 代表 $O(d^{2\gamma+c})$，某个固定 $c>0$。

## 结论

有共同有界的实际矩阵 $\mathcal R_t:S\to S_{\rm x}$ 及双线性图 $\mathcal B_t:S^{\otimes2}\to S$，满足
$$
 \boxed{\begin{aligned}
       e_{t+l}-e_t&=\mathcal R_t R_{t,l} V(t)+O_\star,\\
       \mathcal R_t V(t)&=-P_{\rm x} M e_t+
                       P_{\rm x}\mathcal B_t(e_t,e_t)+O_\star,\\
         \mathcal R_t&\longrightarrow P_{\rm bot},\qquad
                  \mathcal B_t\longrightarrow -2\pi\mathcal C .
 \end{aligned}}                                                      \tag{1}
$$
$l$ 可取任意固定实数，前后读法可按 C134 更换起层。对两矩阵保留同一组测量及截断，固定步的变化至多 $C_l d^{\gamma+\eta/8}$，$\eta>0$ 按 C134 的慢速余量。$\mathcal R_t$ 的定义无需所用起层、字母权和驻定参照，容许依赖共同的窗口参数。$\mathcal B_t$ 只取在固定分离壳的实际点表上。这里的严格幂没有用 $\|M\| L=o(1)$。

## 原格正向读数的一阶时间项

固定一个非磁三次正底轨道 $O$ 的正向几何。先证有一份有界全纯行 $C_O(Z)$，$Z=Z_t^0$，使
$$
     r^+_O(t+l)-r^+_O(t)=C_O(Z) R_{t,l} V(t)+O_\star,\qquad
               C_O(Z_Q)=c_{+,O}\,e_O^{\mathsf T}.                  \tag{2}
$$
此处 $e_O$ 是轨道单位和，$c_{+,O}>0$。要注意 [实际行的零阶冻结 (1)](../extended/scalar.md#结论) 只有 $O(w(t))$ 的值误差，先保留原始移位再比较。

用[真实衰减解 (2)–(5)](../extended/scalar.md#固定一段保正转移) 的 $b_*,K_{ij},h_i$，在 $t$ 和 $t+l$ 上先统一终点步数 $m=\lfloor C_* L\rfloor$。由[末端变化 (5)](../extended/ray.md#一维主项的两向乘积)，$C_*$ 足够大时误差可小于任意预定幂。各系数是长链的有限表和有限矩阵运算。每张表按自己的偏移 $\tau$ 读取，$|\tau|\le C_O(1+i)$。由 [真实表的一阶移位](../extended/series.md#结论)，
$$
       Z(t+l+\tau)-Z(t+\tau)=
         \mathcal V(Z)e^{-\tau M}R_{t,l}V(t)
             +O_l(e^{\epsilon_1 i}d^{2\gamma+2\eta}) .
$$
$\epsilon_1>0$ 可预定小。按长链[在一张图上的上盖](../extended/scalar.md#将长系数读成一张图)及真实时移的同页证明，$K_{ij}$ 的有限表在固定参数间距上有 $C 20^{-(i-j)}$ 上盖，$h_i$ 用 $C20^{-i}$。改变固定倍数或作两次微分时可将二十降到十六。更明确地，中间保留的整份链是一张图，只有端部打开的环带、模板及逆矩阵，故 Cauchy 的次数及半径都可固定。若将不同时间的端部先逐个改动，新增的 $e^{\epsilon_1 i}$ 只来自实际时间差和换算，至多固定次数。$\epsilon_1$ 可为这些次数预留余地。原格取整或插值给 $e^{-c m_I(t)+C_O(1+i)}$，在 $i\le m$ 时仍可忽略至任意幂。

将所有表置为 $Z$ 后记系数为 $K^0,h^0,b^0$。在线性项中对各个偏移表分别代入 $\mathcal V(Z)e^{-\tau M}u$ 作一阶导，记为 $\dot K[u],\dot h[u],\dot b[u]$。于是实际差例如满足
$$
   K_{ij}(t+l)-K_{ij}(t)=\dot K_{ij}[R_{t,l}V(t)]
       +O_l\big(16^{-(i-j)}e^{\epsilon_1 i}d^{2\gamma+2\eta}\big).
$$
对 $h_i$ 用 $16^{-i}$，对 $b_*$ 用固定常数。把微分点从实际表改到 $Z$ 时只多一份一次改动，已计入二次误差。原系数与零次系数之差有同一上盖，幂改成 $d^{\gamma+\eta}$。

在[衰减方程 (3)](../extended/scalar.md#固定一段保正转移) 的无穷零次解 $d^0$ 上代入这些一次导数，解同一线性方程得 $\dot d[u]$。置 $C_O(Z)u=\dot b[u]-\dot d_0[u]$。在 $\sup q^i |d_i|$ 的 $q=4,3,2$ 三个权上原压缩率都统一小于一。带 $e^{\epsilon_1 i}$ 的系数变化可由权四到权三、三到二各付一次。确实对核 $16^{-(i-j)}e^{\epsilon_1 i}$，用 $q_1>q_2 e^{\epsilon_1}$ 即有从 $q_1$ 到 $q_2$ 的共同上界。系数的相邻步逆在一附近，满足同一 Taylor 估计。先在权三上得实际解距零次解 $O(d^{\gamma+\eta})$，再在权二用两次变化，得实际差减 $\dot d[R_{t,l}V(t)]$ 为 $O(d^{2\gamma+2\eta})$ 加终值尾。若先在 $m$ 步比较，零次尾从四到三付 $(3/4)^m$，一次尾从三到二付 $(2/3)^m$，放大 $C_*$ 即够。故 (2) 首式成立。全纯性由共同压缩及几何和得到。在基点 $M=0$，各个偏移处的导数正是同一份插入导数，由[基点正斜率](../extended/slope.md#结论) 得 (2) 的归一，包括激发方向上为零。

## 由同一行的两个值取差

用 [C134 (5)–(6)](matching.md#一份只读真实表的有限方程) 的叠置式
$$
           Y(t)=D(t)e_t+H(t)e_t^{\otimes2}+O_\star .
$$
选同一批几何、$J,n_0$ 和全部截断。固定步的 $D,H$ 变化至多 $C_l d^{\gamma+\eta/8}$。说明来源。C119 (2) 的各行有 $C_l d^{\gamma+\eta/4}$ 的变化，主投影的两个有界图解和一个 $d^{-\kappa/10}$ 图解按 [C120 的三份 Sylvester 式](drift.md#将能量三和两枚的乘积分开) 作差，每次求逆只除固定谱隙。所用 $O(L)$ 步的 $T_3$、两次张量积、壳源及有限和逐项作差，另外只乘 $d^{-o(1)}$ 和固定个 $d^{-\kappa/10}$。低行 (6) 的 $H_0(t)$ 来自固定个壳、[C118 高带和](nested.md#不碰磁点的一对) 及准确行，固定步估计相同。各谱投影多项式系数由特征多项式和固定圆的积分给出，分母共同离零，固定步变化亦同。先定 $\eta$ 后选 $\kappa\ll\eta$ 足以支付所有费用。

$Y_O(t)=\sum_j p_j(t)r_O^+(t+jb)$，其中 $b=\log K$，$p_j$ 是 C120 的谱投影多项式系数。其变化乘 $|r_O^+|\le C d^{\gamma-\epsilon}$ 为 $O_\star$，见 [Ac5](../activation/forward.md#要取的坐标)。对每个固定 $j$ 用 (2) 在 $t$ 处分别计算 $l+jb$ 与 $jb$，差为 $C_O(Z)e^{-jbM}R_{t,l}V(t)+O_\star$。又
$$
                 \sum_j p_j(t)e^{-jb M}=1+O(d^{\gamma+\eta}).
$$
因为投影在三次对角块 $T_3(t,b)$ 上精确为一，且该块与 $e^{-b M}$ 仅差固定步误差。故 $Y(t+l)-Y(t)=C(t)R_{t,l}V(t)+O_\star$，$C(t)$ 在正底行是各 $C_O(Z)$，在低层测试行为零。

对叠置式取差，$D,H$ 的变化乘 $e_t$ 或其平方都为 $O_\star$。$D$ 的有界左逆取 Gram 逆 $B(t)$。先吸收 $C d^{\gamma-\epsilon-\kappa/6}|e_{t+l}-e_t|$，得到 $|e_{t+l}-e_t|\le C_l d^{\gamma+\eta}+O_\star$，再代回，整个二次项的差为 $O_\star$。这就证明 (1) 第一行，$\mathcal R_t=B(t)C(t)$。由 C134 的左逆极限和 (2)，$\mathcal R_t\to P_{\rm bot}$，固定步变化也满足所称上盖。

## 保留实际壳并只在有限样本上取导数

取
$$
   \mathcal B_t(u,v)=\tfrac12\lambda_{3,t}
       \int (x\cdot\nabla\theta(x))\,
                 W_3(t)u\,\tau^*_{e^t x}W_3(t)v\,d^3x .
$$
只取三次实对称投影。实际固定分离壳的上盖、固定步变化由[带投影的全纯读数](../extended/terminal.md#带投影的全纯读数)给出。球面平均及 $\int_0^\infty\theta'(r)dr=-1$ 给末行的极限。对 [C134 (2)](matching.md#结论) 中的 $\mathcal N_{t,l}$ 先写
$$
       \theta(e^{-l}x)-\theta(x)=
                    -\int_0^l e^{-u}x\cdot\nabla\theta(e^{-u}x)\,du .
$$
逐项以 $e^{-u}x$ 换元，换算两枚三次标签及外行，体积与三次尺度幂抵消。于是
$$
       \mathcal N_{t,l}=
           P_{\rm x}\int_0^l T_3(t+u,l-u)\mathcal B_{t+u}
                         T_3(t,u)^{\otimes2}\,du .
$$
固定 $l$ 时把 $\mathcal B$ 冻结在 $t$，两份 $T_3$ 改成 $e^{-(l-u)M},e^{-uM}$，误差乘 $|e_t|^2$ 为 $O_\star$。比较 (1) 首行和 C134 (2)，得到对每个固定 $l$
$$
   \mathcal R_t R_{t,l} V(t)
       -P_{\rm x}(e^{-lM}-1)e_t
       -P_{\rm x}\int_0^l e^{-(l-u)M}
             \mathcal B_t(e^{-uM}e_t,e^{-uM}e_t)\,du
                                      =O_\star .
$$
左边是维数共同有界的指数多项式，频率只有零、$-M$ 的本征值及两两和，允许重根。按 [有限个实整数采样 (2)](../extended/sample.md#同一个有限维时间空间) 在足够多的固定 $l$ 上取值即可给零处导数同一上盖。得到 (1) 第二行。没有微分实际选位、角预测或截断长度。
