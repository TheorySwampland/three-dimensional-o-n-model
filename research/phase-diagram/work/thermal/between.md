# 取根后另一条轨迹的二点与根轨迹的返回段

采用[定向图](return.md)和[取根律](palm.md)，$N\ge3$，选向为 $T$，写 $\zeta=T+\mathrm iY$、$m=\nu T_i>0$、$K_{ij}=\nu(Y_iY_j)$。用 $Q_i$ 表示在 $i$ 依时间取根的律，根轨迹为 $\alpha$，根时刻移到零。每份点时间在各支入箭的时间段内取 Lebesgue 测度。按[两空位的定义](return.md#结论)，$D_i=r_i(d_{i,+}-d_{i,-})$。以下为研究推导，待复核。

## 根处的等式

设 $X_t$ 为根轨迹的位置，定义
$$
    V_{i;j}=\int_{\mathbb R}\mathbf1_{X_t=j}
                   \int_{\mathbb R}\mathbf1_{X_u=i}
                         \mathbf1_{\{0<t<u\}\cup\{u<t<0\}}\,du\,dt .
$$
即按时间读出根时刻与每一次返回 $i$ 之间在 $j$ 的停留。则
$$
 \boxed{\qquad
    \mathbb E_{Q_i}\left[
       V_{i;j}+\sum_{\gamma\ne\alpha} w_i(\gamma)w_j(\gamma)
                  +\mathbf1_{i=j} D_i^2\right]
       =\frac{\nu(Y_i T_i Y_j)}m
       \le 2 K_{ij} .
      \qquad}                                                       \tag{1}
$$
和中包括有限圈和其余无限轨迹。允许 $i=j$，不必排除两次时刻处于同一支箭。有限均匀正场周期图中同样成立，取 $m$ 为实际纵向均值、把无限轨迹换成场开迹，时间积分限于有定义的时段。

更一般地，以 $V_{k;j}$ 表示内层要求 $X_u=k$ 的读数，仍按 $Q_i$ 取根。令
$$
  B(i,k;j)=\mathbb E_{Q_i}\left[
       V_{k;j}+\sum_{\gamma\ne\alpha} w_k(\gamma)w_j(\gamma)
                  +\mathbf1_{k=j} D_k^2\right] .
$$
则有对称化等式
$$
   B(i,k;j)+B(k,i;j)
      =\frac{\nu(Y_j Y_i T_k+Y_j Y_k T_i)}m
      \le 2(K_{ij}+K_{kj}).                                        \tag{2}
$$
此时 $V_{k;j}$ 读的是从根时刻到访问 $k$ 之间的 $j$ 时间。特别是根所在轨迹以外的整张图，按两处时间计算的同圈或同迹概率亦受 (2) 控制。

## 三个有序插入

取 $A=\sigma_T+\mathrm i\sigma_Y$、$B=\sigma_T-\mathrm i\sigma_Y$，其中两枚 $\sigma$ 是[自旋量图的 Pauli 矩阵](spinor.md#两种颜色和一枚箭的记号)。在 $i,k$ 处各放一枚 $A$，在 $j$ 处放一枚 $B$，即读 $\nu(\zeta_i\zeta_k\bar\zeta_j)$。对照实验只把 $B$ 换成 $A$。所有插入有独立标号，位置允许重合。按[有序矩阵乘积](cut.md#两根不同横轴的有序乘积)的证明，各读数为在相应点时间上逐枚积分、按轨迹相乘后取期望。有限场图中先按单点双射展开即可，零场极限用[轨迹分组的收敛](return.md#排除通过无穷远的连接)。两实验的差为
$$
              2\nu(Y_jY_iT_k+Y_jY_kT_i).
$$
按轨迹分类计算差。

* 若三枚在三条不同的轨迹上，则两实验相等，因为 $A_{++}=B_{++}=1$ 且迹均为零。
* 若 $j$ 与 $k$ 同迹，$i$ 另在一条无限轨迹上，则差为二乘三处时间的积。这是 $(AB)_{++}=(BA)_{++}=\operatorname{Tr}(AB)/2=2$ 及 $A^2=0$。两枚全在同一点的空位内部形成闭圈时也须计入。具体地，以 $D_k^0=r_k(d_{k,+}+d_{k,-})$ 计总空位时间，空位二次混合项为 $2(D_k^0)^2/3$，由局部 $\det(I-uA-vB)^{-1}=(1-4uv)^{-1}$ 和[空位矩](cut.md#两根不同横轴的有序乘积)得到。给定总空位时间，$\mathbb E[D_k^2\mid D_k^0]=(D_k^0)^2/3$，即给 $2D_k^2$ 在平均中的贡献。把另一枚的时间作根，以上各项给 $2m B(i,k;j)$ 中除 $V$ 外的部分。同理还有交换 $i,k$ 的贡献。
* 三枚同迹时只有 $ABA=4A$ 的两种带标号次序有贡献，且必须是无限轨迹。$j$ 在 $i,k$ 两时刻严格之间。任取 $i,k$ 其中一处作根，包含两种次序的积分之和即为 $m\mathbb E_{Q_i} V_{k;j}=m\mathbb E_{Q_k} V_{i;j}$，故乘四恰补全上行两项的 $V$ 部分。

于是得到 (2) 的等式。用[三阶同号和异号源估计 (2)](contact.md#结论)给出右侧上界。取 $i=k$ 即得 (1)。

## 返回段的停留时间

对立方盒 $i+Q_R$，一致于正紧温区内的有序点，有
$$
     \mathbb E_{Q_i}\sum_{j\in i+Q_R}
       \left[V_{i;j}+\sum_{\gamma\ne\alpha}w_i(\gamma)w_j(\gamma)\right]
                   \le C R^2\qquad(R\ge1).                         \tag{3}
$$
这里只须按 (1) 求和，使用[轴向反射与红外上界](../../../ising-to-o-n/work/continuity/maximal.md)给出的 $K_{ij}\le C/(1+|i-j|)$。例如若在晚于 $l$ 的时刻根轨迹继续访问 $i$，把根时刻与该时刻之间在 $i+Q_R$ 的时间记作 $L$，则
$$
   \mathbb E_{Q_i}\int_l^\infty\mathbf1_{X_u=i}L(0,u)\,du
                         \le C R^2 .
$$
因此若在 $l$ 以前没有离开盒，晚于 $l$ 的访问时间总量在此事件上的期望至多 $C R^2/l$。这只排除长时间停在小盒内再返回。若根轨迹已先到远处，(3) 本身不足以使[取根极限中远回返](palm.md#一条有根轨迹的极限)的概率消失。
