# Q1　忘掉一个分量后的一步谱隙

固定三维零场、$N\ge3$、$\beta>0$。取偶宽 $L$，截面为二维周期格，面积 $A=L^2$。纵向先取无限长，圆柱态由[层转移](slab.md)的最大特征函数给出。写 $s^{(j)}$ 为第 $j$ 层。固定正交的两根轴 $X,Y$，在一层的所有点忘掉 $Y$ 分量，保留 $X$ 和另外 $N-2$ 个分量。以 $\mathcal C$ 表示该层上只读保留坐标且关于整层 $X\mapsto-X$ 为奇的实平方可积函数。定义
$$
  \delta_L(\beta)=\inf_{\substack{f\in\mathcal C\\\mathbb E f^2=1}}
       \tfrac12\,\mathbb E(f(s^{(0)})-f(s^{(1)}))^2 .
$$
即若 $P$ 为平稳层链的一步转移，$\Pi$ 为向 $\mathcal C$ 的正交投影，则 $\delta_L=1-\|\Pi P\Pi\|$，因为 $P$ 半正定。

**结论。** 写 $m=m_*(\beta)$。有
$$
  \begin{aligned}
  m>0&\ \Longrightarrow\
     \frac{c_{N,\beta}}m\ \le\liminf_L A\delta_L
                \le\limsup_L A\delta_L\le\frac{N}{2\beta m^2},\\
  m=0&\ \Longrightarrow\qquad A\delta_L\longrightarrow\infty .
  \end{aligned}                                                       \tag{1}
$$
若只保留一根 $X$ 轴，仍有相同结论。允许取所有平方可积函数，不限制其随 $L$ 增长的上确界。以下为研究证明。

## 一　层均值给上界

记 $\bar s$ 为一层的向量均值，则 $\mathbb E|\bar s|^2\to m^2$。确实，将一层内固定 $R\times R$ 正方形的平均与整层平均比较，差的权在横向零频消失。先取纵向长度趋无穷，[周期红外界](../continuity/endpoint.md)对其余横向频率 $k$ 给上界
$$
      \int_{-\pi}^{\pi}\frac{C_\beta\,dq}{|k|^2+q^2}
                    \le C'_\beta/|k|.
$$
这里只用偶长矩形环面，反射证明对各方向分别适用。按 $1/A$ 归一化横向求和，在 $0<|k|\le1/R$ 直接得 $O(1/R)$，其余用 Parseval 给 $O(R/R^2)$。先送 $L\to\infty$，固定窗极限由[球面分类](../continuity/sphere.md)为纯态的均匀旋转混合。各纯态混合，故其二维正方形均值在 $R\to\infty$ 时均方趋于纯态磁化。得到所述极限。

取两相邻层 $X$ 均值之差，周期红外界的纵向分子是 $2(1-\cos q)$，与分母抵消，故其二次矩至多 $1/(\beta A)$。以 $\bar X$ 除以标准差作试探即得上界。

## 二　对近乎不变的函数作旋转

只需处理某一列 $L\to\infty$ 满足 $A\delta_L$ 有界的情形。一步转移的连续正核对层边缘密度之比至多 $e^{C A}$，因为[对称转移核](slab.md)上下界均在 $e^{\pm C A}$ 内，最大特征函数的上下比也由核比控制。故转移紧，压缩后的顶部有实单位特征函数，且当特征值至少 $1/2$ 时有 $\|f\|_\infty\le 2e^{CA}$。可用保留坐标的光滑奇函数作任意精度的 $L^2$ 逼近，仍保留 $e^{C'A}$ 上界。具体地可先连续逼近及截断，再用多项式一致逼近、取奇部和归一化。每个 $L$ 取误差 $o(A^{-1})$。再用充分长偶纵向周期图逼近所需的一层和两层矩并归一化，使
$$
 \mathbb E f^2=1,\qquad
 D=\mathbb E(f(s^{(0)})-f(s^{(1)}))^2
         =2\delta_L+o(A^{-1}),\qquad \|f\|_\infty\le e^{C A}.
$$
以下均在这些有限周期图上，纵长趋无穷。

在 $XY$ 平面把第零层旋转 $\pi$，$f$ 变号。将相关 $\mathbb E[f(s^{(0)})f(s^{(1)})]$ 的变化写成角导数积分，每个角度再共同转回，得到
$$
     2(1-D/2)\le \int_0^\pi
        \left|\mathbb E\left[\varphi_\gamma
                  \sum_{i\in\text{层 }0}Y_i\partial_{X_i}f\right]\right|
                                  d\gamma,                            \tag{2}
$$
其中 $\varphi_\gamma$ 是第 1 层的 $f$ 作反向旋转。它的平方期望仍为一，在相邻层的均方差仍为 $D$。

## 三　棋盘上的条件方差

取每个偶数纵层内的同一种横向棋盘色，合称 $S$，令 $S_0$ 为它在第零层的部分。$S$ 内点两两不相邻。写 $Z_i$ 为其余 $N-2$ 个坐标，$r_i^2=1-|Z_i|^2$，$H_i=\beta\sum_{j\sim i}s_j$。

给定 $S$ 外全部自旋及 $S$ 内 $Z$，在 $i\in S$ 处对 $Y_i=\pm\sqrt{r_i^2-X_i^2}$ 的符号求和得到 $\cosh(H_i^Y\sqrt{r_i^2-X_i^2})$。展开此因子引入整数 $k_i\ge0$。记 $\mathcal R$ 为 $S$ 外全部可见坐标 $(X,Z)$、$S$ 内的 $Z$ 及所有 $k_i$。给定 $\mathcal R$，$S$ 内 $X_i$ 相互独立，且独立于外部全部 $Y$ 符号，密度正比于
$$
          e^{H_i^X x}(r_i^2-x^2)^{k_i-1/2},\qquad |x|<r_i.
$$
上面的扩充可在先对符号积分后的概率空间上做，原自旋边缘可由条件符号再取样恢复。$r_i=0$ 的零测例外可略去。

对 (2) 中含 $Y_i$ 的积分，以 $\sinh$ 取代 $\cosh$，对应第 $k_i$ 项多出的因子为 $H_i^Y(r_i^2-X_i^2)/(2k_i+1)$。对 $X_i$ 分部积分，端点幂为 $k_i+1/2>0$。于是写 $f_0=f(s^{(0)})$，有
$$
  \mathbb E\left[\varphi_\gamma\sum_{i\in S_0}Y_i\partial_{X_i}f_0\right]
    =\mathbb E\left[f_0\sum_{i\in S_0} b_i a_i\right],
 \quad
 b_i=\mathbb E[\varphi_\gamma H_i^Y\mid\mathcal R],\qquad
 a_i=X_i-\frac{H_i^X(r_i^2-X_i^2)}{2k_i+1}.
$$
给定 $\mathcal R$ 后，$a_i$ 彼此独立、均值为零且一致有界。由于第 1 层的未旋转 $f$ 是 $\mathcal R$ 可测的，
$\mathbb E\operatorname{Var}(f_0\mid\mathcal R)\le D$。用条件 Cauchy 得上式绝对值至多
$$
                       C\sqrt{D\,\mathbb E\sum_{i\in S_0} b_i^2}.
                                                                        \tag{3}
$$
矩阵 $K_{ij}=\mathbb E[H_i^Y H_j^Y\mid\mathcal R]$ 半正定，且各项非负。事实上条件外部符号权为铁磁符号权乘 $\prod_{i\in S}(H_i^Y)^{2k_i}$，后者对符号有非负系数展开。故
$$
  \sum_i b_i^2\le \mathbb E[\varphi_\gamma^2\mid\mathcal R]\|K\|_{\rm op},
   \qquad \|K\|_{\rm op}^2\le\sum_{ij}K_{ij}^2\le C\sum_{ij}K_{ij}.
$$
以 $W=\mathbb E[\varphi_\gamma^2\mid\mathcal R]$ 为密度改变扩充律，记新期望为 $\mathbb E'$。则
$$
      \frac1A\mathbb E\sum_i b_i^2
          \le C\left(\mathbb E'\left|
              A^{-1}\sum_{i\in S_0}H_i^Y\right|^2\right)^{1/2}.      \tag{4}
$$

## 四　改变密度后仍能使用体相上界

相对熵至多 $C A$，因为 $W\le e^{C A}$。另一方面，对任意固定偶纵移 $j$，$W$ 与其平移的 $L^1$ 差至多 $2|j|\sqrt D$。这是因为 $\mathcal R$ 的定义与该平移相容，条件期望收缩 $L^1$，再用两平方之差及相邻层 $L^2$ 差。两界关于 $\gamma$ 一致。

令 $B_j=|A^{-1}\sum_{i\in S_j} H_i^Y|^2$，其中 $j$ 偶。故对固定 $k$，$\mathbb E'B_0$ 可换成前 $k$ 个偶层的平均，代价 $O(k\sqrt D)$。对任意固定偶宽 $R$，在每个偶层用全部横向平移的 $R\times R$ 方窗平均再用 Jensen。具体地，记
$$
    F_R(s)=\sum_{\eta=0,1}\left|
       R^{-2}\sum_{\substack{x\in[0,R)^2\\ x_1+x_2=\eta\ {\rm mod}\ 2}}
                    H_{(x,0)}^Y\right|^2 .
$$
任一偶层的 $B_j$ 至多为该层全部平移的 $F_R$ 的平均，因为两种棋盘色的平方都已列入。再用非负性扩展到 $2k$ 个连续层，得
$$
      \mathbb E' B_0\le O(k\sqrt D)+
            \frac2{2k A}\sum_{z\in\text{带}}\mathbb E' F_R(\tau_z s).
$$

固定 $\lambda>0$，熵不等式将最后的带平均（不含前面的二）控制在
$$
      \frac{C}{k\lambda}+
         \frac{1}{2kA\lambda}\log\mathbb E
                  \exp\left(\lambda\sum_{z\in\text{带}}F_R(\tau_z s)\right).
$$
固定 $R,\lambda$，后一项在先 $L\to\infty$ 再 $k\to\infty$ 时趋于加入局部扰动 $\lambda F_R$ 后的压强割线。确实切掉带两端只需改变 $O(A)$ 条边并舍弃至多两层读数，横向切盒的每点代价为 $O_{R,\lambda}(1/L)$。再令 $\lambda\downarrow0$，用[方向压强上界](recolor.md)式 (3)，可取的上界为 $\max_e\nu_e(F_R)$。由[球面分类](../continuity/sphere.md)及纯态混合，棋盘子格上每个平方读数在大窗下的极限至多为 $(3\beta m)^2$，关于 $e$ 一致，因为只涉及旋转后二阶矩。无序时同样趋零。令 $R\to\infty$，即得
$$
                \limsup_L\sup_\gamma\mathbb E' B_0\le C_\beta m^2 .
$$

代回 (4)、(3)，并对另一种棋盘色重复。沿 $A\delta_L$ 有界且收敛的子列，(2) 给
$2\le C_\beta\sqrt{(\lim A\delta_L)m}$。这排除 $m=0$ 并给出 (1) 的下界。若进一步只读 $X$，下界由子空间包含成立，上界用的是同一试探函数。

## 五　变温时的必要损失

若 $\beta_1<\beta_2$ 且 $m_1>0=m_2$，则
$\delta_L(\beta_2)/\delta_L(\beta_1)\to\infty$。这给出一个无场、只有相邻两层的检验。下界的证明使用被忘掉的轴作转动，不能径直推广到读全部分量的慢模。

更具体地，在无序目标温度，若读整层的 $X$ 反射奇函数 $f_L$ 满足 $\mathbb E f_L^2=1$ 和 $A D(f_L)=O(1)$，则对每根固定的 $Y\perp X$ 必有
$$
      A\,\mathbb E\operatorname{Var}
            (f_L\mid\text{层内除 }Y\text{ 外的全部坐标})\to\infty .
$$
否则沿子列取可见坐标的条件期望，它仍为反射奇函数，范数趋一，且两层差的 $L^2$ 范数至多为原差加两倍投影误差，违反 (1)。尚未控制压缩后谱隙比随逆温的增长。
