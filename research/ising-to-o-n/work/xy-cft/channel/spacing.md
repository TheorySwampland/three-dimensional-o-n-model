# 完整包围外部下真盒位移的全阶尺度界

**条件定理，研究推导待复核。** 三维零场最近邻自由 XY 在 $\beta_\chi$，只假设[标准柱曲率](../../os/vector/twist.md)一致有界。取 $r\ge1$，$X_x=(s_{x+j}:j\in Q_r)$ 编号随位置整体移动，$Y$ 是 $Q_R$ 外的全部真自旋，可包括 $\partial Q_R$。令 $\mu=\mathcal L(X_0)$，$\pi=\mathcal L(Y)$。以下用 $\|\cdot\|_1$ 记测度的全变差质量，位置差分 $\Delta^\nu$ 作用于 $x$，阶数 $k=|\nu|$ 固定。

对本盒函数指定一个投影 $\mathcal P$，记 $\Lambda_x$ 为利用
$$
           \Lambda_x(f\otimes g)
                      =E[(\mathcal P f)(X_x)g(Y)]
$$
给出的有号联合测度。对下列各行，
$$
    \boxed{\qquad
          \|\Delta^\nu\Lambda_x\|_1
                    \le C_{\nu}\,R^{-k}(r/R)^\alpha ,
         \qquad |x|_\infty\le R/8,\quad R\ge C_0 r .
          \qquad}                                                    \tag{1}
$$

| $\mathcal P f$ | $\alpha$ |
|---|---|
| $f$ | $0$ |
| $f-\mu f$ | $1/2+\epsilon$ |
| $f-\mathcal A f$，$\mathcal A$ 为空间立方群平均 | $3/2$ |
| 空间类别二投影 | $5/2$ |
| $\frac12(f(s)+f(-s))-\mu f$，内部同时反号的偶部 | $1+2\epsilon$ |

$\epsilon$ 取[反射对角](../entropy/decay.md)和[小接线](../smoothing/pin.md)可共用的正增益。类别二指[两次镜奇及第三面偶](../../ward/parity.md#三类块)，包括一切对称无迹二阶分量，不要求内部 $O(2)$ 不变。该投影取正交投影，有限群代数给出固定有界系数，见[整份角频率](derivative.md#同时对本盒所有函数取上确界)。各行在全格下等价于
$$
        E\left[\sup_{|f|\le1}
              |E[\Delta^\nu(\mathcal P f)(X_x)\mid Y]|\right]
                            \le C_\nu R^{-k}(r/R)^\alpha ,
                                                                    \tag{2}
$$
允许使用外部记录后再选择本盒的整个读数。若换为 $Q_{4R}$ 的自由图，(1)–(2) 在 $x=0$ 仍成立，第二行中的 $\mu$ 继续取全格边缘。这里去掉[六片厚壳平滑](closed.md)中任意固定阶的全部对数代价，未给出 $C_\nu$ 随次数的解析型上界。

## 有限分箱作为一张表

给 $X$ 空间任选有限 Borel 划分 $\{D_j\}$，记 $f_j=\mathbf1_{D_j}$，置 $Z_j=(\mathcal P f_j)(X_0)$。所有五种投影均有 $\sum_j|Z_j|\le C$ 的逐样本上界。取 $h\ge 1024r$，以 $t_h$ 表[短方臂传递 (11)](../screen/crossbox.md#任意幂的传递)的单个坐标整面反射范数。先证
$$
                       \sum_j t_h(Z_j)\le C(r/h)^\alpha .           \tag{3}
$$

第一、二行可直接用[反射对角增量 (1)](../entropy/decay.md#整个小盒)。写 $u_j=E[f_j(X_0)\mid \mathcal H_h]$，$\mathcal H_h$ 是从反射面起的远侧真半空间。由整面分隔及反射，
$$
      t_h(f_j(X_0))=\|u_j\|_2,\qquad
      t_h(f_j(X_0)-\mu(D_j))^2=\|u_j\|_2^2-\mu(D_j)^2 .
$$
$\sum_j\|u_j\|_2\le 1+C(r/h)^{1+2\epsilon}$。将第二式右端写成和与差的乘积，对 $j$ 用 Cauchy 即得。

新增的内部偶行由[内部字符界 (3)](character.md)的上游双端估计给出。令 $Z_j$ 在该行取内部同时反号的偶部减全格均值。以一枚本盒与其反射像作两端，则
$
              t_h(Z_j)\le C(r/h)^{2\gamma}m_{2r}(Z_j),
                      \qquad \gamma=1/2+\epsilon.
$
这里 $m_l$ 为 $Q_{4l}$ 自由图中给定 $\partial Q_l$ 的一阶预测范数。逐样本 $\sum_j|Z_j|\le2$ 直接给 $\sum_jm_{2r}(Z_j)\le2$，得 (3)。

第三、四行先在距本盒 $O(r)$ 的真壳上整体投影，取
$$
             g_j=E[f_j(X_0)\mid s_{Q_{64r}^c}].
$$
每份只用一张外邻表。按[自由内盒的平方核](../entropy/envelope.md#同时截断全部密度行)，对 $q$ 为 $Q_{8r}$ 的自由内边缘，有
$$
      \sum_{j:q(D_j)>0}\frac{\|g_j\|_2^2}{q(D_j)}\le C,
                        \qquad \sum_j\|g_j\|_2\le C .                \tag{4}
$$
第一式由平方核在内侧逐箱平均后积分得到，也可直接用同一切口的 $g_j\le C q(D_j) v$、$E v=1$ 及 $\sum_j g_j=1$。零质量箱可略去。局部投影与全部空间对称可交换。因此 $Z_j$ 先投至本壳后仍为同类，二阶范数和仍有常数界。远侧反射内积不因两份插入各自先投到本壳而改变，它们的盒子互离。于是对这批新的局部读数用[类别一和二的单端幂](../../ward/parity.md#三类块)，结合 (4) 即得 (3)。

## 位置差分与反射范数

若 $h\ge C(k+1+r)$，则
$$
                  t_h(\Delta^\nu Z_j)
                       \le C_k h^{-k}\,t_{\lfloor h/2\rfloor}(Z_j).
                                                                    \tag{5}
$$
在两张整面之间留至少 $h/3$ 个时间步。相对反射面的一步法向平移在正转移中给 $1-A$，符号或向前移去的固定一步可在热段中支付。切向一步差给 $1-U_l$。三者与转移两两交换。由[联合谱锥](../../ward/flux/cone.md#联合谱的下界)，乘剩下的热段后，每次差分给 $C_k/h$。这里用 $\sup_{0\le u\le1}u^m(1-u)^k\le C_k(1+m)^{-k}$，并将切向相位差在低能段由转移能量控制。余下端向量范数就是右侧的近面反射范数。所有分箱用相同系数。

## 只按二幂求和一次

令 $L\ge 2r_0$，$r_0=C_2(k+1+r)$ 取整数充分大。对每个 $j$ 在[单镜传递 (11)](../screen/crossbox.md#任意幂的传递)使用 $\Delta^\nu Z_j$，次数参数选 $b>k+\alpha$。$m_l$ 记同文 $Q_{4l}$ 自由图给定 $\partial Q_l$ 后的一阶预测范数。因单镜范数随镜远移不增，将最大值按 $h_l=2^l(2r_0)\le L$ 分档时有
$$
 \begin{aligned}
       \sum_j m_L(\Delta^\nu Z_j)
       &\le C_b\left[
           (r_0/L)^b \sum_j m_{r_0}(\Delta^\nu Z_j)
              +\sum_{l:h_l\le L}(2h_l/L)^b
                                     \sum_j t_{h_l}(\Delta^\nu Z_j)\right]\\
       &\le C_{k,b}\left[
           (r_0/L)^b r_0^{-k}+
              \sum_{l:h_l\le L}(h_l/L)^b h_l^{-k}
                                         (r/h_l)^\alpha\right]\\
       &\le C'_k L^{-k}(r/L)^\alpha .
 \end{aligned}                                                       \tag{6}
$$
第二行首项需要固定比例下的 $k$ 阶界，不能仅用 $\sum_j|\Delta^\nu Z_j|\le C 2^k$。先补出这个估计。取 $C_2$ 足够大，使 $r<r_0/100$。在 $Q_{4r_0}$ 的自由图内，考虑将 $X_x$ 连同 $\partial Q_{r_0}$ 一起记录的联合律 $\nu_x$，其中 $|x|_\infty\le r_0/16$。有
$
                    \|\Delta^\nu \nu_0\|_1\le C_k r_0^{-k}.
$
确实按[逐级求和](band.md#逐级求和)，在 $r_0$ 单位下用 $a_i=2^i B/(\epsilon_0 r_0)$、$l_i=\lceil B2^{i/2}\rceil$，$B$ 为比 $k$ 大的定常数，$\epsilon_0$ 充分小。每档沿一轴对 $f(X_x)$ 作高频差 $(1-g_i)$ 后，向切向整面预测的二阶范数至多 $C e^{-c l_i}\|f\|_\infty$。用[短臂定量传递 (1)](../concentration/wall.md#两个半径)，在当前自由图上同外壁的有界乘积配对至多 $C_N 2^{-iN}\|f\|_\infty$，任取 $N$。按[同一对参考](measure.md#选一对与位移无关的参考)，有界范围内不同 $x$ 的联合核对固定的一对参考有统一迹范数，内边缘用随位置移动的自由切口，外壁用原位固定切口。故[共同取号](round.md#一次开方)将这一高频差的联合变差压到任意负幂 $C_N 2^{-iN}$。按上述逐级求和的 (6)–(7)，低频项付 $C_k r_0^{-k}$，第 $i$ 档再付 $C_k a_i^k$ 乘该负幂，取 $N>k$。最细档若为空，$r_0$ 由 $k$ 控制，平凡界即可。将联合律作有界投影再分箱即给 $\sum_j m_{r_0}(\Delta^\nu Z_j)\le C_k r_0^{-k}$。

第二行另一项用 (3)、(5)。对 $L<2r_0$ 且 $L\ge C_0 r$，若因 $k$ 太大不满足比较，则 $L$ 仅由 $k$ 控制，可用平凡界。这里先按有限档取反射范数和，避免对每枚分箱各取不同的坏半径后再试图求和。

对自由盒取 $L=R$ 即得 (1)。对全格任意所列 $x$，取 $L=\lfloor R/2\rfloor$，给定 $Y$ 的预测可先投至 $x+\partial Q_L$。按[固定比例删边](../../ising-ii/annulus/twist.md#任意记录与删边集合)，该层边缘被对应自由图边缘乘常数上盖，内核相同，故 (6) 可用。最后令内盒分箱沿可数生成代数逐步加细，条件有号测度的变差由各箱质量绝对值和递增逼近，得到完整联合表的 (1)–(2)。

## 后验同时控制一片位置

在全格中，(2) 还能加强为
$$
       E\sup_{|x|_\infty\le R/16,\ |f|\le1}
           |E[\Delta^\nu(\mathcal P f)(X_x)\mid Y]|
                            \le C_\nu R^{-k}(r/R)^\alpha .           \tag{7}
$$
确实对条件有号测度作三个坐标方向的离散 Sobolev 界。在长度 $L\asymp R$ 的区间内，一维最大范数至多为各格范数平均与一阶差分范数和之和。依次使用三个坐标，对每个 $\ell\in\{0,1\}^3$ 只须在稍大格盒上将格差阶数改为 $\nu+\ell$，乘 $C R^{|\ell|}$ 后作位置平均。再用 (2) 各自的期望界即可。
