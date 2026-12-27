# 真实两平面内等比例自由删图

研究推导，待复核。本页的角图边可以在删图时任意减小。**半径表保持原始的真实律**。先取有限图，零场 $N\ge2$ 球面自旋，指数为
$$
            \sum_{ij} J_{ij} P_i\cdot P_j+Q_i^\top K_{ij}Q_j,
        \qquad P_i=X_i+\mathrm iY_i,\quad
          Q_i\in\mathbb R^{N-2},\quad \|K_{ij}\|_{\rm op}\le J_{ij}.
$$
此式按每条无向边对两项同时求和，$K_{ji}=K_{ij}^\top$。写 $a_i=|P_i|^2,\ r_i=\sqrt{a_i}$，$\lambda$ 为真实半径表律，给定表后活动角图的边为 $J_{ij} r_i r_j$。记 $C^a(x,y)$ 为给定整表后的单位角二点，$A^a(x,y)=r_xr_y C^a(x,y)$，$G(x,y)=E[P_x\bar P_y]=\lambda A^a(x,y)$。自由删图到 $D$ 的量加下标 $D$。

## 过点面的误差

假设整图关于过点面 $S$ 反射对称，两半内点之间没有边，记反射为 $\vartheta$。取同侧内点 $x,y$。给定表后在活动角图用[普通开迹](../../../ising-to-o-n/work/embedding/association/probe-mirror.md#混合界)，令 $p^a_{xy}(S)$ 为触面质量，按真空配分归一并含端点半径，故总质量是 $A^a(x,y)$。则
$$
  \boxed{\quad
     \lambda p^a_{xy}(S)
       \le \min\left\{
             G(x,\vartheta y),
              E[P_x P_y\bar P_{\vartheta x}\bar P_{\vartheta y}]^{1/2}
                    \right\}.
             \quad}                                                 \tag{1}
$$
每个 $p^a_{xy}$ 所在的**角图不必反射对称**。允许 $x=y$。对非负权 $f,h$ 在同侧求和，两端分别用 $P(f),P(h)$ 的版本也成立。

令 $\mu$ 为给定整个面上全部真自旋后同侧条件期望。该半图有任意实外场。用[实球形协方差 (1)](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)，每条边的标记标量取 $J_{ij}$。活动二乘二实协方差的算子范数至多为 $K^\circ_{xy}(\mu)$，所以
$$
    |\operatorname{Cov}_\mu(P_x,\bar P_y)|
           +|\operatorname{Cov}_\mu(P_x,P_y)|\le 2K^\circ_{xy}(\mu).
$$
两独立相位探测两项的模，复协方差按双线性。按[混合触面](../../../ising-to-o-n/work/embedding/association/probe-mirror.md#混合界)作同一代数，$\Re\mu(P_x\bar P_y)-2K^\circ_{xy}$ 同时不超过 $\Re[\mu(P_x)\overline{\mu(P_y)}]$ 和 $|\mu(P_xP_y)|$。对面取边缘平均，由反射和条件独立，这两个上盖正给 (1) 两项，后者另用 Cauchy。左边的平均为 $\lambda p^a_{xy}(S)$。

说明最后这个识别。条件分母恰与真实面边缘中的一份半图配分相消，禁止标记路使用场腿就是禁止到访 $S$。未标记项按原整图收缩，每条标记边取 $J$，与全程用第一根坐标一致。把两根活动坐标相加便是 $2K^\circ$。将球面实配对积分先拆成各点的半径及两块各自球面的积分，若该点有 $2k$ 根活动腿、$2l$ 根剩余腿，则对于 $N>2$，
$$
 \frac{E_0[a^k(1-a)^l]}
       {[2\cdot 4\cdots(2k)]\,[(N-2)N\cdots(N-4+2l)]}
      =\frac1{N(N+2)\cdots(N-2+2k+2l)} ,
$$
由独立先验下 $a\sim{\rm Beta}(1,(N-2)/2)$。空积为一。$N=2$ 直接取 $a=1$。方向合并所留的配对在活动块正是普通角图的无向配对，见[同址的识别](../../../ising-to-o-n/work/embedding/association/disc.md#条件于镜面)。于是整图平均保留的是 $A^a(x,y)-p^a_{xy}(S)$。有限图上的幂级数逐项绝对可和。权重版直接将 $2K^\circ$ 求和，先对两组窗的协方差用相位再作上述推导。

若 $x,y\in D$ 且离开 $D$ 必触及某一整面 $S_j$，各面分别满足上述假设，$x,y$ 在每一面都属于同一半内区，则
$$
 \boxed{\quad
         0\le G(x,y)-\lambda A_D^a(x,y)
                \le \sum_j\lambda p^a_{xy}(S_j).
       \quad}                                                       \tag{2}
$$
左边由固定表的增图。右边用[普通步列的配分比 (7)](../../../ising-to-o-n/work/sector/fold.md#带参数的-simon-判据)，没离开 $D$ 的每条带标记步列，在删去全部外边时配分比只增不减，已用各边强度保持不变。

## 放大固定倍数

现在取[四分量真实温带 (A)](interior.md#结论)，仍在其几乎处处。对整数盒 $D=x+Q_{\lceil MR\rceil}$，$1\le R\le |x-y|\le2R,\ M\ge8$，有
$$
              0\le 1-\frac{\lambda A^a_D(x,y)}{G_q(y-x)}
                             \le C/M .                               \tag{3}
$$
对周期图的每一面取穿过该面的第一层盒外点及其正对的远面，待边长充分大时分别满足 (2)。送周期极限，原格二点及固定盒表分别收敛。各 $x$ 到 $\vartheta_j y$ 的距离至少 $MR$，由[方向与轴向比较](interior.md#空间位置)，(1) 首项除以原二点至多 $C g_q(MR)/g_q(2R)$。

用[正间隙的两尺度比较 (6)](../../../ising-to-o-n/work/continuity/prediction.md#逐点的尺度比较)，这个比至多 $C/M$。这里证明只须对 $X_0$ 的轴向自配对使用，六个反射全同，$G_q(te_1)\to0$ 已排除该向量的零能量。转移谱锥来自[过点与面对角反射](../../../ising-to-o-n/work/ward/flux/cone.md)，在当前活动极限中可用。常数可对 $q$ 的内闭区间一致选定。

## 典型表上任意外部删弱

固定有理 $0<\delta<1/10$，二进 $R$，$L=\lceil R^\delta\rceil$。令 $T'_{Q_L}(x,y)$ 为两端各在 $Q_L$ 小窗中均匀平均后的条件 $A^a$，只要求所用的角图强度在 $x+Q_{\lceil MR\rceil}$ 的诱导边上不变，在其余边上介于零与原强度之间，可依赖整表。对几乎每个 $0<q<q_*$，给任意 $\epsilon>0$，选 $M$ 足够大，有
$$
  \boxed{\qquad
     \sup_{R\le |x-y|\le2R}
        \lambda_q\left\{\sup_{\text{上述角图}}
                \left|\frac{T'_{Q_L}(x,y)}{G_q(y-x)}-1\right|
                                      >\epsilon\right\}
                    \le C_{D,\delta,\epsilon,q} R^{-D}
                                      \qquad(D<\infty).
            \qquad}                                                \tag{4}
$$
于是同一张表可对多项式多个位置同时使用。上偏差用[小窗定理](meso.md#结论)；下偏差只看删到该确定自由盒的最小读数 $T'$。

取 $s\in[q-R^{-\delta/2},q]$ 中的半径极限好点。用 (3) 到每一对位置，盒心偏移 $O(L)$ 至多使有效放大倍数除以四。结合[窄区间的比较 (2)](meso.md#窄区间上的一致上盖)，
$$
                   \lambda_s T'\ge (1-C/M-o(1))G_q(y-x).
$$
取 $M$ 使损失小于 $\epsilon/2$。同页 (4) 的好表改动费用对 $T'$ 仍成立，每个上盖只用原图的单位角二点。对事件 $T'<(1-\epsilon)G_q(y-x)$ 在这段区间用[下偏差导数](tail.md#从偏差概率求导)，与[小窗的单调偏差](meso.md#单调偏差)完全一样，得到任意幂上盖。此处例外集由小窗定理中的窄区间比较给定，不另依赖 $M$。
