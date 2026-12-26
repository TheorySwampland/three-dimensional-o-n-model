# 单条分支上的稀疏预测检验

**研究推导，待复核。** 三维最近邻球面、$N=3,4$、偶周期磁化率端点及极限次序同[一次符号试验](binary.md#分离的两盒)。下文把[给定真外圈的充分条件](../flux/appell.md#所需的估计)改成仅给定排在前面的符号报告。换来的代价是在后方较大的兄弟盒上同时保留少量位置。每段从第 $m$ 层到第 $2m$ 层上的总阶数有固定上界，不随树高改变。以下证明充分性，尚未证明这个预测界。

## 条件

取[原二叉树](../flux/appell.md#所需的估计)，同页 $D$ 在此记为 $D_0$。同层各盒在下一层沿同一坐标二分，按所分坐标从小到大排两子盒，再递归排序。写
$$
 \begin{gathered}
    1<\rho<\rho_1<D_0/2<3/2,\quad b=b_R,\quad
          Y_*=n_0 b^2,\quad
    \delta=\tfrac12-\rho_1/D_0,\qquad
          W_j=\sqrt{Y_*}\,2^{-\delta j}.
 \end{gathered}
$$
$R$ 沿二荷纪录趋于无穷。深度从零开始，节点 $B$ 的深度写成 $j(B)$，$q_B$ 只读其末端所选点。取固定正整数 $K$，使
$$
                            (K+1)\delta>10.
$$
以不重复位置的无序集 $U$ 为下标，记
$$
       A_B(U)=\left.\partial_U
             \frac{\exp(t\cdot q_B)}{\mathbb E\exp(t\cdot q_B)}
                                 \right|_{t=0},\qquad
       A_{B,k}=(A_B(U):U\subset B,\ |U|=k),\qquad A_{B,0}=1 .
$$
张量范数 $|\cdot|$ 为欧氏范数。阶数超过所选点数时为空向量。

在任一子树根 $B_0$ 内选一条下降路径，末节点 $B$ 可为任意深度。取以下测试。

* 取 $B_0$ 内严格排在 $B$ 前面的所有点作报告，另一个选项是把 $B$ 内的点也报出。给定每点的 $q_i$，各报告独立，取值 $\pm1$，均值为 $\vartheta q_i$。这份资料记作 $\mathcal O$。不读 $B_0$ 以外的报告。
* 沿路径每次进入左孩子时，可取右孩子 $D$ 的一枚 $A_{D,k_D}$，$1\le k_D\le K$。记这些盒的集合为 $\mathcal L$。对于每个 $m\ge1$，只允许
$$
                 \sum_{D\in\mathcal L:\ m\le j(D)\le 2m}k_D\le 3K .
$$
* 若 $B$ 本身未报，还可取 $B$ 的一枚 $A_{B,h}$，$0\le h\le K$，或者取两子盒各一枚，阶数均在零和 $K$ 之间。把这里与上一项取到的全部正阶盒合记为 $\mathcal A$。
* $H=1$，或者在 $B_0$ 为整树根时取 $H=J=X_f^2-Y_f^2$，用[符号试验](binary.md#分离的两盒)的磁窗。

以下条件足够。在某个固定 $\tau_0>0$，取 $\vartheta=\sqrt{\tau_0/Y_*}$，要求对上面全部测试和某个固定 $C$，
$$
 \boxed{\quad
   \mathbb E\left|
     \mathbb E\!\left[H\bigotimes_{D\in\mathcal A} A_{D,k_D}
                                      \,\middle|\,\mathcal O\right]\right|
                     \le C^{1+\sum k_D}\prod_D W_{j(D)}^{k_D}.
         \quad}                                                     \tag{1}
$$
当 $\mathcal A$ 为空时直接用 $\mathbb E|H|$。在右侧还可乘 $\exp(C(1+\sum k_D)^a)$，$a$ 是任一固定正数。对较弱的报告，增加独立反号并用条件 Jensen 得到同一上界。实际只需下文停止之前用到的表。

**结论。** 满足 (1) 的一列上 $1-\mathbb E X_f^4/3$ 有严格正下极限。没有使用 W。下面用到的导数账和[真实边缘的扣除](../flux/tree.md)相同，改用符号后每个叶子的误差严格为零。特别说明从多条待展开的路径减到一条的步骤。

## 平方为零的移位

所有报告密度相对于独立公平符号。令 $y_U=\prod_{i\in U}y_i$，
$$
 \begin{aligned}
   R_U p(y)&=y_U\,\mathbb E_{U}^{\rm fair}p(y),\\
   T_B(\theta;q,y)&=\prod_{i\in B}(1+\theta q_i y_i),\qquad
         P_B(\theta)=\mathbb E T_B(\theta),\\
   \mathcal P_B[p]&=\sum_{h=0}^K\theta^h
                 \sum_{U\subset B,\ |U|=h}A_B(U)R_U p,\qquad
   L_B=\mathcal P_B[P_B],\qquad U_B=T_B-L_B .
 \end{aligned}
$$
第一行的平均遍历 $U$ 上所有坐标，固定外部。两个 $R$ 相乘，指标交集非空时为零，否则指标取并。于是 $R_i$ 代入形式幂级数合法，在每个位置只需一次导数。$\mathbb E L_B=P_B$。叶子上 $P_B=1$，$T_B=L_B$。

若 $p$ 是任意一份单点均值绝对值不超过 $1/2$ 的独立符号乘积密度的概率混合，$a=(a_U)$ 限于 $|U|=k$，则
$$
        \left\|\sum_U a_U R_U p\right\|_1\le 2^k |a| .               \tag{2}
$$
这里及下文一阶范数都指相对于公平符号积分。对一份乘积密度除以 $p$，得第 $i$ 位均值为 $m_i$ 时的中心函数 $y_i/(1+m_i y_i)$ 的乘积。单个因子在该律下二阶矩为 $1/(1-m_i^2)$，不同集合正交。用 Cauchy 再作混合即可。不同盒上同时求和时，若函数同是这种混合，(2) 对联合位置表仍成立。

对任意带号密度 $p$，令 $N_r$ 表逐坐标独立反号、保留相关系数 $r\in[0,1)$ 的通道。由相同证明，
$$
     \left\|\sum_{|U|=k} a_U R_U N_r p\right\|_1
                        \le (1-r^2)^{-k/2}|a|\,\|p\|_1 .           \tag{3}
$$
只需把 $p$ 分解成逐点带号质量。每份点质量经过 $N_r$ 都是单点均值为 $\pm r$ 的乘积概率。若外面同时乘其它盒上 (2) 的项，先固定该点质量，对联合系数张量使用正交，最后付一次 $\|p\|_1$ 即可。这一点避免按位置绝对求和。

## 只把一份误差向下传

父盒 $B$ 的左右孩子为 $C,D$。写
$$
       \bar P_B=\mathbb E[L_C L_D],\qquad E_B=P_B-\bar P_B,\qquad
                   V_B=L_C L_D-\mathcal P_B[\bar P_B] .
$$
这里 $E_B,V_B$ 都是带号函数。精确有
$$
 \boxed{\begin{aligned}
   E_B&=\mathbb E[U_C L_D+T_C U_D],\\
   U_B&=U_C L_D+T_C U_D+V_B-\mathcal P_B[E_B].
 \end{aligned}}                                                      \tag{4}
$$
叶上设 $E_B=0$，无需使用第二行。$N_r$ 把参数 $\theta$ 的 $T_B,L_B,P_B,\bar P_B,E_B$ 分别送到参数 $r\theta$ 的同名函数，因为 $N_rR_U=r^{|U|}R_U N_r$。

$V_B$ 中只剩总阶数至少 $K+1$ 的项。具体地，在各 $t_i^2=0$ 的代数中，记 $A(B;t)$ 为用 $A_B(U)$ 作系数的生成式。则
$$
       A(C;t_C)A(D;t_D)
                  =A(B;t)\,\mathbb E[A(C;t_C)A(D;t_D)] .
$$
将 $t_i$ 换成 $\theta R_i$ 作用于 $P_C P_D$，再分别按每个 $A$ 的次数截到 $K$。两侧所得恰是 $V_B$ 中相减的两项，故总次数不超过 $K$ 的项都消去。留下的系数张量分别形如
$$
  A_{C,k}\otimes A_{D,l},\qquad
  A_{B,h}\otimes\mathbb E[A_{C,k}\otimes A_{D,l}],
                       \qquad k,l,h\le K .
$$
第二项中的重合位置删去，分配到同一输出位置集合的项相加，每组至多 $3^{3K}$ 项。故欧氏范数至多付固定倍数。$V_B$ 的移位作用于 $P_C P_D$，可用 (2)。

为了估计 $\mathbb E[H U_{B_0}]$ 的一阶范数，从第二行开始。为了估计 $E_{B_0}$ 的一阶范数从第一行开始，取 $H=1$。遇到 $U_B$ 时按第二行展开。每次继续向下的项恰有一枚 $U$。向右走，在左孩子留下真实 $T_C$。向左走，在右孩子留下 $L_D$，按次数 $k_D=0,\ldots,K$ 分支。到达 $B$ 时所有留下的 $T$ 恰是子树内 $B$ 以前的完整前缀。$k_D=0$ 的盒只留 $P_D$，不读格点。其它右孩子构成 $\mathcal L$。

到深度 $l\ge1$ 时，若
$$
            \sum_{D\in\mathcal L:\ j(D)\ge\lceil l/2\rceil} k_D>K ,
                                                                    \tag{5}
$$
就停止，直接用 $U_B=T_B-L_B$。因此 $\mathcal L$ 在每一段 $[m,2m]$ 上最多有 $2K$ 枚标记，按总次数计。确实看该段内走到的最后一级，前一级若仍在该段内，则此前该段的标记数至多 $K$，最后一级最多增加 $K$。前一级不在段内时直接有界。这样 (1) 在停止时也适用，停止项 $T_B$ 只是将前缀补到 $B$ 末端。叶子上可直接用 $U_B=0$。

## 一条分支的费用

先取 $\tau>0$ 足够小，令
$$
     \eta_l=c\,2^{-\delta l},\quad
     r_l'=\sqrt{1-\eta_l},\quad
     \theta_0=\sqrt{\tau/Y_*},\quad
     \theta_{l+1}=\theta_l/r_l',\qquad
     a_l=\max_{j(B)=l}\ \sup_{0\le\theta\le\theta_l}\|E_B(\theta)\|_1 .
$$
可取固定 $c>0$ 使 $\theta_l\le2\theta_0\le\vartheta$。在深度 $j$ 开始的展开中用同一 $\theta\le\theta_j$。只有估计 $E_B$ 的移位时才用稍强的参数。记
$$
          e_l=\sqrt\tau\,2^{-\delta l},\qquad
          \theta W_l\le2 e_l,\qquad
          \theta W_l/\sqrt{\eta_l}\lesssim\sqrt\tau\,2^{-\delta l/2}
                         \quad(l\ge j).
$$

固定一条到深度 $l$ 的路径，记 $t=\sum_{D\in\mathcal L} k_D$。先把真实前缀与所有磁因子、振幅张量一起对原图积分。对给定前缀值，所得是前缀概率密度乘张量的后验均值。其它移位只作用于确定密度。在这些位置用 (2) 或 (3)，再对前缀积分。因此可直接按 (1) 付费，不用除以小的报告密度。对于 $V_B$ 中的确定张量，另用 (1) 取子树根为 $B$、前缀为空、$H=1$ 即可。具体每条路径都有共同乘子
$$
         C_t\prod_{D\in\mathcal L} e_{j(D)}^{k_D},\qquad
         C_t\le \exp(C(1+t)^{a'}),                                  \tag{6}
$$
其中 $a'\ge1$ 固定。以下是共同乘子以外的上界。

* 在 (5) 停止时，费用为常数，$L_B$ 的正阶项至多再付 $C\sum_{h=1}^K e_l^h$。
* 若在 $V_B$ 结束，费用至多 $C e_l^{K+1}$，由总次数及 $W_{l+1}\le W_l$。
* 若在 $\mathcal P_B[E_B]$ 结束，费用至多 $(1+C\sqrt\tau)a_l$。零阶直接付 $a_l$，正阶用 $E_B(\theta)=N_{r_l'}E_B(\theta/r_l')$ 及 (3)。当 $H=1$ 且 $t=0$ 时，零阶项连同 (6) 的全部费用至多 $a_l$，因前缀仍是概率密度，所有零阶的 $P$ 都有质量一。这里保留系数一。

## 误差求和

固定左右路径，先对沿途所取的次数求和。由每段 $[m,2m]$ 的次数限制，若 $t>0$，最大带标记深度至少是 $2^{t/(3K)-1}$。故所有 (6) 的 $C_t$ 均可由一个固定常数乘 $2^{(\delta/4)\sum_D j(D) k_D}$ 吸收。对剩下深度权，有
$$
    \prod_{i\ge1}\left(1+\sum_{h=1}^K 2^{-(\delta/4)ih}\right)<\infty.
$$
所以 (6) 的总和有界，只取 $t>0$ 时为 $O(\sqrt\tau)$。在 (5) 停止的项上，尚余深度权 $2^{-(\delta/2)\sum_D j(D) k_D}$，故其总和至多
$$
                C\,\tau^{(K+1)/2}2^{-\delta l(K+1)/4}.
$$
同样的上界适用于 $V_B$ 项。

现在取 (4) 首行估计 $a_j$。第一步必下行，以后才会遇到 $\mathcal P_B[E_B]$。深度 $l$ 至多有 $2^{l-j}$ 条左右路径。于是
$$
      a_j\le C\tau^{(K+1)/2}2^{-5j/2}
                      +(1+C\sqrt\tau)\sum_{l>j}2^{l-j}a_l .
$$
因为 $\sum_{i\ge1}2^{-5i/4}<1$，取固定充分小的 $\tau$，由有限树逆推得
$$
                  a_j\le C'\tau^{(K+1)/2}2^{-9j/4}.
$$
最后从整树根 $I$ 按 (4) 第二行估计 $\|\mathbb E[J U_I]\|_1$，允许在深度零停止递推。因 $a_j$ 已有上界，直接求和得到 $O(\tau^{(K+1)/2})$。在 $L_I$ 的零阶项用 $\mathbb E J=0$，正阶项用 (1) 空前缀和 (2)，所以
$$
       \mathbb E|\mathbb E[J\mid O_I]|=
           \|\mathbb E[J T_I]\|_1\le C\sqrt\tau
                   \qquad(\theta=\sqrt{\tau/Y_*}).
$$
由[符号试验 (3)](binary.md#分离的两盒)即得所称亏损。

## 剩下的表

整份 (1) 至多有 $O_K(1+\log(1+l))$ 枚标记，树高 $O(\log R)$。各个 $\mathcal L$ 盒与 $B$ 以及彼此之间都留有与较大盒子同阶的空带。相对于每盒 $D$，前缀只用严格在它以前的报告。若只需 (1) 的单盒、单侧真过去、$H=1$，已有[镜像 Appell 估计](../cascade/appell.md#一张镜面只留下跨面的块)和[稀疏点数求和](../flux/appell.md#一份跨因子收缩)。一般的前缀会同时占据几个坐标的低侧，(1) 还需要对不同深度的联合预测作估计。这里未用不同真面的分别预测代替这份联合预测。
