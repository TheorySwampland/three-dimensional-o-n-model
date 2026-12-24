# 一条主动臂的逐层删圈与终态上的共同选择

**研究推导，待复核。** 取任意有限零场铁磁球面图，整数 $N\ge3$。两条臂在同一张图上，终点可以不同，所有先前的势只加在第一臂。使用[双轴的删圈核](../twoplane/tilt.md#同时给第一块加势)，在给定主动平面振幅以后，它就是普通 XY 图的删圈核。

## 每一层的确切质量

记 $w,v$ 为格点概率，$\alpha:w\to x$，$\beta:v\to y$。固定 $y$ 和有限个终点窗 $f_j^y(x)\ge0$、非负势 $u_j^y$，$j=0,\ldots,m$。设 $U_j^y=\sum_{l<j}u_l^y$。另有 $0\le h_j^y(\alpha)\le1$，允许依赖整条 $\alpha$。取
$$
     P_j=\sum_y\int d\mu_{v,y}^{\mathbf1}(\beta)
          \int h_j^y(\alpha)e^{-T^\alpha(U_j^y)}
                          d\mu_{w,f_j^y}^{\mathbf1-T^\beta}(\alpha).
                                                                    \tag{1}
$$
例如以 $y$ 所在的边长 $s_j$ 的胞 $C_j(y)$ 为准，取
$$
      f_j^y=s_j^{-3}\mathbf1_{C_j(y)},\qquad
      h_j^y=1\ \ \text{或}\ \
                   1-e^{-T^\alpha(C_j(y))/\bar m_{s_j}}.
$$
这给两端独立在同胞内求和的试验。也可取限制到若干二进数位的稀疏窗。若 $y$ 在若干域中重复出现，可带额外固定非负混合。

先读 $\beta$，在 $\mathbf1-T^\beta$ 的物理图上抽一个平面两轴的实际平方振幅 $a_0$。此后在给定的 XY 图中，按 $u_0^y,u_1^y,\ldots$ 的顺序逐段删圈，状态为 $a_{j+1}=a_j-\Delta_j L$。滤过 $\mathcal F_j$ 读 $y,\beta,a_0,\ldots,a_j$。这一初始混合与删圈的测度记为 $\nu$，未对 $y,\beta$ 归一。设
$$
                    M_j(a)=\int h_j^y\,d\mu^a_{w,f_j^y},
$$
这里及下文上标为平面振幅时是无附加场的 XY 桥。则
$$
 \boxed{\quad
       P_j=\int M_j(a_j)\,d\nu,\qquad
       \mathbb E_\nu[M_{j+1}(a_{j+1})\mid\mathcal F_j]
         =\int h_{j+1}^y e^{-T^\alpha(u_j^y)}
                                   \,d\mu^{a_j}_{w,f_{j+1}^y}.
        \quad}                                                      \tag{2}
$$
证明只用[共同染色](../traceaxis/color.md#一份公共的底层测度)把 $\alpha$ 给两个平面坐标，再用[指定桥的删圈生成元](../interior/damping.md#生成元)。两轴一起加势时，给定平面平方半径后单点附加因子恒定，方向图仍为普通角图。故 (2) 包含原来全部旧势，更新时只需要一张确定角图。

## 只在最终选中的轨迹上数坏层

若 $\mathcal F_j$ 可测的正数 $c_j$ 满足
$$
      \mathbb E_\nu[M_{j+1}(a_{j+1})\mid\mathcal F_j]
                                      \le c_j M_j(a_j),
$$
则 $M_j(a_j)/\prod_{l<j}c_l$ 是非负超鞅。因此在 $P_m>0$ 时，以 $\mathbb Q_m$ 记密度 $M_m(a_m)/P_m$ 相对于 $\nu$ 的概率，任意确定数 $B$ 有
$$
      \boxed{\quad
         P_m\,\mathbb Q_m\!\left\{\prod_{j<m}c_j\le B\right\}
                                                     \le B P_0 .
            \quad}                                                  \tag{3}
$$
例如若好层有一段收缩，坏层只用逐点的 $f_{j+1}^y h_{j+1}^y\le c_j f_j^y h_j^y$，则只须在 $\mathbb Q_m$ 下以固定正概率限制坏层个数。无需分别在每份 $P_j$ 下剔除坏事件。好层条件本身须在 $\mathcal F_j$ 上判定，不能直接使用 $\alpha$ 的未来记录。

## 以完整路径为条件的反向构造

在 $\mathbb Q_m$ 上按终端图的桥质量再抽取 $\alpha$。等价地，先按 (1) 的终端真实筛选 $j=m$ 归一抽取两臂，在 $q_*=\mathbf1-T^\alpha-T^\beta$ 的物理图上抽取平面实际平方振幅 $a_*$。从 $a_*$ 开始，按原来的所有 $u_j^y$ 做一次新的逐段删圈。记 $L_j$ 为第 $j$ 段开始前累计删量，$L_0=0$。则整个 $\mathcal F_j$ 状态序列有如下共同实现，
$$
              \boxed{\quad a_j=a_*+T^\alpha-L_j .\quad}             \tag{4}
$$
事实上[逐路径删圈等式 (3)](../twoplane/tilt.md#负二次势和两条路)对固定 $\alpha$ 的一条臂依次使用，每一步把 $\alpha$ 换到删圈以前，乘上该步的显式 $e^{-T^\alpha(u_j^y)}$，并从扣掉 $T^\alpha$ 的图上作同一次删圈。固定平方半径的两轴势为常数，故沿全部步骤只需无场平面删圈核。最后按共同染色将 $a_0-T^\alpha$ 写成 $a_*$ 即得。这个转移保留了各段删量，不只有最终的总删量。

于是对任意 $0\le T'\le T^\alpha$，特别包括任意已走前缀，
$$
             a_*-L_j\le a_j-T'\le a_*+T^\alpha .
                                                                    \tag{5}
$$
在 $\mathbb Q_m$ 下，若 (1) 的终端总质量至少为 $R^{-A}$，端窗总权、$y$ 的个数与混合总权均至多为 $R^A$，则 (5) 的两个未删圈基准 $a_*$ 和 $a_*+T^\alpha$ 对任何振幅事件都受原图振幅律乘 $C R^{C_A}$ 支配。前者是[末图支配 (1)](../slow/visit.md#结论)。后者在初始角图 $a_0$ 上先放弃终端筛选，给定 $y,\beta,a_0$，全部 $\alpha$ 的质量至多为端窗总权，$a_0$ 本身只扣过 $\beta$，同用末图支配。这里不要求新删量与选中路径无关。
