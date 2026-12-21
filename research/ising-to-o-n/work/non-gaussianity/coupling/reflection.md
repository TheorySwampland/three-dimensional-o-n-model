# 从两份弱连接到一份图内的镜面连接

三维最近邻临界 XY 全空间自由态。设 $\Lambda$ 是正时间半空间的固定有界长方体按 $R$ 放大后的格点，离时间零面至少 $aR$，$a>0$ 固定。记 $\vartheta$ 为时间反射，$\Pi$ 为整个零时刻自旋。取
$$
   X=X_R=\sum_{Q_R}G,\qquad
   G_{xy}=\mathbb E z_x\bar z_y,\qquad
   M_{xy}=\mathbb E z_x\bar z_{\vartheta y}\quad(x,y\in\Lambda).
$$
沿[弱连接定理](link.md)的高斯极限列，要求 $X_s/X\le C_0(s/R)^\eta$（$1\le s\le R,\ 1<\eta\le3/2$）。本页无需 $X^2/R^3\to\infty$。

给定实对称逐项非负、半正定的矩阵 $P$，每行和至多 $T/X$，$T$ 固定。写
$$
    C=P^{1/2}G P^{1/2},\qquad L=P^{1/2}M P^{1/2},\qquad
                     \|C+L\|_{\rm op}\le1-\epsilon                 \tag{1}
$$
对固定 $\epsilon>0$ 成立。为逐项使用配对，以下取 $P=B^{\mathsf T}B$ 且 $B$ 逐项非负，可以是长方形。这个条件包括对角概率表，也允许在其上叠加非负秩一测量。

## 结论

在**同一份**原图内，两镜像区域之间加入弱连接。按 $\vartheta$ 标识负半边坐标，记 $z_+,z_-$ 为两边的圆自旋向量。则
$$
 \boxed{\quad
 \mathbb E\exp(2\operatorname{Re} z_+^* P z_-)
       =(1+o(1))D(C,L),\qquad
 D(C,L)=\frac{1}{\det(I-C-L)\det(I+C-L)} .
 \quad}                                                            \tag{2}
$$
保留每个有向项 $P_{xy}\bar z_x z_{\vartheta y}$ 及其反向的指数重数，归一化表概率与使用同协方差圆复高斯场时的总变差趋零。后者是[圈规则](link.md#高斯匹配和圈)，允许长度一的圈。取 $P$ 为对角阵时，(2) 也给出逐点同真实角度方向上的镜面通量。

有更强的迹范数结论。设 $u=Bz_+$，定义向量
$$
     e(u)_{\alpha,\gamma}
            =\frac{u^\alpha\bar u^\gamma}{\sqrt{\alpha!\gamma!}},
     \qquad
     K=\mathbb E\left[\mathbb E(e(u)\mid\Pi)
                          \mathbb E(e(u)\mid\Pi)^*\right].
$$
两个多重指标遍历全部非负整数，使用其计数测度。把 $BGB^{\mathsf T}$、$BMB^{\mathsf T}$ 也记为 $C,L$，与原定义只差同一个等距嵌入及去掉零方向。由[真整面的条件独立性](../../ising-ii/plane.md#整层-markov-性)，$0\le L\le C$。令 $\xi,\eta_+,\eta_-$ 为独立中心圆复高斯，协方差分别为 $L,C-L,C-L$。定义
$$
            K_G=\mathbb E[e(\xi+\eta_+)e(\xi+\eta_-)^*] .
$$
逐项定义这张表，先对两组 $\eta$ 取条件平均。则
$$
                 \boxed{\quad
                      \|K-K_G\|_1=o(D(C,L)).
                       \quad}                                      \tag{3}
$$
下标一为迹范数。这里允许单位矩阵插入，因而保留了全部重数的对角和。

## 平方迹只用独立副本

两矩阵半正定且逐项 $0\le K_{ij}\le(K_G)_{ij}$。确实，$K$ 的每项是正侧的词乘负侧反射共轭词的期望，按[指定端配对](identify.md#一个负荷位置只付一次)得到 Wick 上界。$B$ 的非负性用在这里。取迹并展开，分别得 (2) 两边的真实积分和高斯积分。后者将两侧按和与差变换，协方差是 $C+L,C-L$，相互独立，故等于 $D(C,L)$。高斯侧也可先按 Wick 展开求和，绝对收敛来自 (1)。这证明两张正表有有限迹。没有要求未条件化的高斯 $e(u)$ 有有限二次矩。

对 $K$ 取平方迹。在两份独立原图中，将第一份的正侧与第二份的负侧相接，同时将第一份的负侧与第二份的正侧相接。每对连接仍用 $2\operatorname{Re} z^*Pz'$。将两处指数分别展开便得
$$
              \operatorname{tr}K^2=
        \mathbb E\exp\big(2\operatorname{Re}
               ((z_+^1)^*P z_-^2+(z_-^1)^*P z_+^2)\big).
$$
$\operatorname{tr}K_G^2$ 相应地换成两份独立高斯。这个网络的对称化算子范数至多 $1-\epsilon$，按正负半边的和差及副本的和差分块，非零谱取自 $\pm(C+L),\pm(C-L)$。行列界也恰合要求。于是[弱连接 (3)](link.md)给出
$$
        \|K-K_G\|_{\rm HS}^2
             \le\operatorname{tr}K_G^2-\operatorname{tr}K^2
             =o(\operatorname{tr}K_G^2)=o(D(C,L)^2).                 \tag{4}
$$
首式是逐元素非负支配。仅此处需使用磁场极限高斯。平方迹的比较本身还不能给一次迹。

## 高斯表的谱尾

下面证明对任意 $\delta>0$，存在仅依赖固定参数及 $\delta$ 的有限秩上限 $m$，使某个秩至多 $m$ 的正交投影 $Q$ 满足
$$
                  \operatorname{tr}((I-Q)K_G)\le\delta D(C,L).       \tag{5}
$$

先对跨面核 $L$ 作有限秩逼近。记 $h_x=\mathbb E[z_x\mid\Pi]$ 为 $L^2$ 空间中的向量，$M$ 为其 Gram 矩阵。有
$$
    \|h_x\|^2\lesssim X/R^3,\qquad
    \|h_x-h_y\|^2\lesssim (X/R^3)|x-y|/R .
$$
第一式用[位置上界](../../infrared/scale.md)。第二式在 $G(x-\vartheta y)$ 的时间距离至少 $2aR$ 时用[联合谱锥](../../ward/flux/cone.md)及 $Ee^{-aRE}\lesssim_a R^{-1}$ 控制一次格移，再求和。与[薄层报告的平移估计](../mirror/layer.md#对报告位置的紧性)相同。把 $h_x$ 投影到网格边长 $lR$ 的各非空小盒中各取一个代表向量所张空间。所得 Gram 矩阵 $M_0$ 给出 $L_0=BM_0 B^{\mathsf T}$，满足
$$
       0\le L_0\le L,\qquad
       \operatorname{rank} L_0\le C_l,\qquad
       \operatorname{tr}(L-L_0)\lesssim_T l,\qquad
       \operatorname{tr} L\lesssim_T1 ,
$$
因为 $\|B\|^2\le T/X$。

记 $K_G(C,L_0)$ 为保持单侧协方差 $C$、把共同部分换成 $L_0$ 的表。它在半正定序下不超过 $K_G$，因为在共同高斯中先分出独立的 $L-L_0$ 分量，再将该分量也从条件期望里平均掉。由对数行列式沿 $[L_0,L]$ 的导数，
$$
      0\le \log D(C,L)-\log D(C,L_0)
                 \le 2\epsilon^{-1}\operatorname{tr}(L-L_0).
$$
所以作此替换的迹损失任意小。

最后将 $K_G(C,L_0)$ 按 Wick 配对中跨面的边数 $k$ 分解为 $\sum_{k\ge0} H_k$。每个 $H_k$ 都半正定，秩至多为 $(2\operatorname{rank} L_0)^k$（零次取一）。事实上在两份词中分别选出 $k$ 个未配标签，其余在本侧按 $C$ 配完。将未配标签用 $L_0$ 的 Gram 向量及其共轭放进 $k$ 个张量槽，对全部标号分配求和并除以 $\sqrt{k!}$。两侧内积就把所有跨边双射恰计一次。也可将它视为对共同高斯取第 $k$ 阶 Hermite 投影。

有
$$
              \sum_{k\ge0} t^k\operatorname{tr}H_k=D(C,tL_0)
                     \qquad (1\le t\le1+\epsilon/2).                \tag{6}
$$
为说明可超过一，先取 $0\le t\le1$。同一 Wick 式和高斯积分给出等号，允许 $L_0$ 有负的矩阵元。具体地，在求迹时另以 $s^{|\alpha|+|\gamma|}$ 加权，$s$ 充分小可直接绝对积分，得到 $D(sC,stL_0)$。按 $s$ 的系数比较，左侧各系数由 Gram 式非负，右侧在 $|s|\le1$ 邻域解析，故能取 $s=1$。再按 $t$ 作幂级数比较，右侧解析半径至少 $1+\epsilon/2$，由 $I\pm C-tL_0$ 的可逆性可知，因 $C+(1+\epsilon/2)L_0\le(1-\epsilon/2)I$。故 (6) 成立。其右侧至多为 $C_{\epsilon,T,a}D(C,L)$，仍用迹导数及 $\operatorname{tr}L=O(1)$。这给出 $k$ 的几何尾，截断后取各值域的和便得 (5)。

## 回到整个对角

固定 $\delta$ 及上述 $Q$，由 (4) 可将 $\operatorname{tr}(Q K_G)$ 换成 $\operatorname{tr}(Q K)$，误差至多 $\sqrt m\,o(D(C,L))$。由 $K\ge0$ 和对角逐项支配，得
$$
      (1-\delta-o(1))D(C,L)
          \le \operatorname{tr}K\le D(C,L).
$$
令 $\delta\downarrow0$ 即证 (2)。逐个有向表的真实质量也受高斯质量支配，故得总变差结论。对 (3)，两个矩阵在 $I-Q$ 上的压缩迹都至多 $(\delta+o(1))D(C,L)$。交叉块的迹范数由正矩阵平方根分解和 Hilbert–Schmidt 不等式至多 $\sqrt{\delta+o(1)}D(C,L)$，而 $Q$ 上的块直接用 (4)。这就证明了 (3)。
