# 先在后方用和报告得到两个线性读数

**研究推导，待复核。** 在[双本开关实验](twincap.md)中去掉磁倾斜的第一步。下面从两份独立的**零场**自旋出发，在一座后方盒内按[双本分色](../reconnect/twin.md#一份线性量分成两色)把一个振幅窗分成两个线性读数。前方实验不读真实分色值，只沿用选点的系数。这两份读数的交叉项趋于零，对前方振幅的响应却都与原始二荷单位可比。

## 两座盒和假设

取三维最近邻 $N=3,4$，在偶周期磁化率端点先取同温度的周期热力学极限 $\mu$。固定 $0<\eta\le1/100$，$\rho=1+\eta$ 的二荷纪录，$n=R^3,\ b=b_R,\ Y=n b^2$。假设 W，沿一条[磁链极限](../frequency/residual.md#等式)有 $K_0=0$，即二荷核 $K=2\alpha^2 G^2$，$G$ 为磁核。两个色块的维数为 $d,e$，$p=d/N,\ p'=e/N$。这里 $q_i=|s_{i,A}|^2-p$。

取后方盒 $I_0$ 和前方盒 $I\subset[1,R]\times[-R,R]^2$，各边长与 $R$ 可比，第一坐标有正比例空带，$I_0$ 在 $x_1\le-cR$ 内。可将后方盒的边长取为 $R$ 以内。固定光滑非负窗 $v$，不恒为零，支在后方盒的宏观内部。记
$$
       w_i=\frac{v(i/R)}{n b},\qquad
       H_E=\sum_{i\in E}w_i q_i,\qquad H=H_{I_0}.
$$
取两份独立原图，仍写 $L^\pm=(L\pm L')/\sqrt2$，$U_i=q_i^+,\ V_i=q_i^-$。选点后两份样本总用**同一选集**。

## 结论

存在时长 $\tau_0\to0$ 的和报告及由此选出的 $S\subset I_0$。每点精度至多 $\tau_0/Y$，只读后方盒。记终点记录为 $\mathcal Y_0$，选
$$
        P=H_S,\qquad Q=H_{I_0\setminus S},\qquad
        a_i^T(0)=\mathbb E[T^- V_i\mid\mathcal Y_0],
                     \quad T=P,Q.
$$
则有
$$
 \boxed{\begin{gathered}
      P^-+Q^-=H^-,\qquad
       0\le D_0:=\mathbb E[P^-Q^-]\longrightarrow0,\
      \|P^-\|_k+\|Q^-\|_k\le C_{k,v}
                     \qquad(1\le k<\infty),\\
     \sup_{i\in I}\mathbb E\left|
           a_i^T(0)/b-\pi_T d(i/R)\right|\longrightarrow0,\\
      d(x)=\frac{Npp'}4\int v(y)K(y-x)\,dy,\qquad
                            (\pi_P,\pi_Q)=(p',p).
 \end{gathered}}                                                     \tag{1}
$$
$d(x)$ 在前方盒上有正的下界和有限上界。高矩陈述只用于两份差，不要求单份随机选点后的未中心化振幅和有界。

## 在给定两份真正的过去以前选色

沿用[逐面分割](../cascade/partition.md#结论)中两个磁平方 $F_{A,R}^\epsilon(v),F_{B,R}^\epsilon(v)$，平滑后的支撑仍在后方。分别取第一块平滑磁平方和乘 $\alpha p'/2$，第二块乘 $-\alpha p/2$，减去原图均值，再按 $v$ 积分。由 W 和余核为零，可按充分慢的 $\epsilon\downarrow0$ 的对角列取得两个格点读数 $F,G_1$，使
$$
      \|H-F-G_1\|_2=o(1),\qquad
      \|F\|_2+\|G_1\|_2\lesssim1,\qquad
        0\le D_1=\operatorname{Cov}(F,G_1)=o(1).
$$
这是[磁平方逼近](../cascade/partition.md#在同一份联合律中逼近)中分割以前的输入。给定振幅后，两条件均值不减，两块条件独立。若需，可先把积分取正权有限和。

取 $D_1/\tau_0\to0,\ \tau_0\to0$。对 $w_i>0$ 的位置用[两输入同时报告 (1)](../reconnect/twin.md#先验与试验)，其中 $F,G$ 取 $F,G_1$，$\epsilon_i=c_v Yw_i$，$c_v>0$ 足够小使 $\sum_i w_i\epsilon_i\le1$。因为 $Y\sum_i w_i^2\le C_v$，也可等价地放大 $\tau_0$ 一个固定倍数，使各点累计精度至多 $\tau_0/Y$。在独立均匀时刻截停，初始时就可给出截停时刻。用[双本分色 (6)](../reconnect/twin.md#一份线性量分成两色)，得
$$
                  \|P^--F^-\|_2+\|Q^--G_1^-\|_2=o(1).
                                                                    \tag{2}
$$
$D_0$ 趋零由此得到，非负性由每份记录上的 $R_{ij}=\widehat{V_i V_j}\ge0$。条件于记录，序坐标是 $(q,-q')$，$P^-,Q^-$ 都是递增线性量，条件均值为零。按[有序包络](stripvector.md#一份向量值的凸比较)及 $H$ 的二荷盒矩给出高矩界。

## 传到前方的每个点

令 $\mathcal P$ 包括两份真实过去，截止面取在两盒空带中间。$i\in I$ 时 $V_i$ 给定这份过去的预测 $V_i^0$ 满足 $\|V_i^0\|_k\le C_k b$，见[单点预测](../../large-charge/tensorhardy.md#结论)。给定 $\mathcal P$ 后，$\mathcal Y_0$ 不再用未来，故由 (2)
$$
         \mathbb E|a_i^P(0)-\mathbb E[F^-V_i^0\mid\mathcal Y_0]|=o(b).
$$
右侧条件期望与 $\operatorname{Cov}(F,q_i)$ 相差 $o(b)$ 于一次均值。确实先对固定 $\epsilon$ 使用[双本最大相关 (3)](../reconnect/twin.md#对差梯度的重合费用)，读数 $F^-V_i^0$ 的二阶范数至多 $C_\epsilon b$。无需让对角列的 $C_\epsilon\sqrt{\tau_0}$ 有任何界。先把对角线上的 $F$ 换回另一份**固定** $\epsilon'$ 的平滑磁平方，其 $L^2$ 误差在 $\epsilon'\to0$ 时趋零，乘 $V_i^0$ 只付 $C b$ 的一次费用。对固定 $\epsilon'$ 先送格距极限，再令 $\epsilon'\to0$ 即可。

最后按[过去块向前方的转移 (2)](../cascade/transfer.md#联合二阶误差可以逐点送入普通腿)的确定磁窗计算，
$$
           b^{-1}\operatorname{Cov}(F,q_i)\longrightarrow p'd(i/R),
             \qquad b^{-1}\operatorname{Cov}(G_1,q_i)
                              \longrightarrow p d(i/R).
$$
具体地先在前方点作固定小盒平均，用高斯缩并与 $K=2\alpha^2G^2$ 求极限。因过去与前方有固定空带，真实过去对 $q_i/b$ 的预测在每格移动时二阶误差至多 $C/R$，故小盒平均可以一致撤去。对角误差仍按上段用 $V_i^0$ 支付。得到 (1)。
