# 中板上任意确定的稀疏删弱同时保留各固定荷点积

**研究推导，待复核。** 三维零场最近邻铁磁 XY，只用普通全格自由态。先允许两端一起移动，给普通有向流的各条开迹同时标记，得到删弱损失的平均上界。再利用删弱图和其镜像的真空配分比，控制两端各自移动时的解析性，将平均界搬回固定位置。位置和删弱强度均无需随机。

## 结论

取 $\beta_\chi\le\beta\le\beta_c$ 和[全格严格幂](../xy/endpoint.md#结论)中的 $1<p<3/2$。固定正整数 $k$、$A<\infty$。记 $R\ge2$ 为整数，$x=0,\ y=4R e_1$。令 $v_e\in[0,1]$，只许在 $Q_{AR}$ 内两端第一坐标均在 $[R,2R]$ 的键上不同于一。普通键强 $\beta$ 乘 $v_e$ 后的全格自由态记作下标 $v$，$G_k(x,y)=\langle e^{\mathrm i k(\theta_x-\theta_y)}\rangle$，未改动的轴值写作 $g_k(l)=G_k(0,le_1)$。置 $G=G_1$。有
$$
 \boxed{\quad
 0\le 1-\frac{G_{k,v}(x,y)}{G_k(x,y)}
       \le C_{\beta,k,A}\,\frac{\log^7(2R)}{R^p}
                                      \sum_e(1-v_e) .
 \quad}                                                             \tag{1}
$$
例如在这块板中任意删去 $O(R^d)$ 条键，$d<p$，则每个固定荷的相对损失都趋零。这里的幂来自一荷。证明不要求一列倍增半径。取有限原图时，可以每个 $R$ 先把自由盒取得足够大，不要求有限宽截面上的谱锥。全格下的有限改动由局部指数重权定义。

## 同一份普通流中标记整批开迹

先取有限自由盒，记 $G_k^\Lambda$ 为未删弱图的点积，$x,y$ 为盒内两点。按[普通多荷开迹](../solid/meeting.md#一张表上的相遇)，取一份物理流，散度为 $k(x-y)$，各点均匀配对入出半边，包含有标签的外腿。令 $B$ 为边长 $O_A(R)$ 盒中的任意一组键，$L_B$ 计 $k$ 条开迹在 $B$ 上走过的总步数，含重复。

对任意 $0\le t\le1$，
$$
   2^{-k}\,\mathbb E(1+t)^{L_B}
      \le \frac{1}{G_k^\Lambda(x,y)}
          \left\langle\exp\left(t\sum_{ij\in B}
                                \beta\cos(\theta_i+\theta_j)\right)
          \right\rangle_\Lambda .                                  \tag{2}
$$
这是[交替反转半边的标记](../../../ising-to-o-n/work/large-charge/trajectory.md#结论)在单份普通流上的用法。若一条迹有 $l$ 个可标步，只标记偶数个的总因子为 $[(1+t)^l+(1-t)^l]/2$。依次在第一、二枚所标记的边中点之间将全部半边正负互换，然后在第三、四枚之间互换，依此类推。每一对已配半边同时反号或同时不动。标记边恰变成两端同号的角和键，强度 $t\beta$；原边副本与新增副本共用编号展开。保留配对后可从外腿恢复步列，标记位置由边型读出，逆变换唯一。余下闭迹不动。所得权不超过带原外腿的两种键混合配分。再用原角积分中插入的相位模为一，去掉原外腿，即得 (2)。

令 $B_0$ 为 $B$ 上的对称矩阵，$B_0(i,j)=\beta/2$ 于所选相邻点，其余为零。取协方差为 $(G^\Lambda(i,j))$ 的圆对称复高斯列 $Z$，只读所用顶点。普通[带标签复 Wick 比较](../../../ising-to-o-n/work/loop/overlap.md#极点以内)逐项将 (2) 中的角期望放大到
$$
       \mathbb E\exp(t\Re Z^{\mathsf T}B_0 Z)
        =\det(1-t^2 K^2)^{-1/2},\qquad
         K=(G^\Lambda)^{1/2}B_0(G^\Lambda)^{1/2},
                  \quad t\|K\|<1.
$$
确实角和余弦的每个单项式都是非负系数的 Fourier 展开。高斯积分将实部和虚部分开作两个实二次型即可。由有限图点积被全格控制，
$$
        \operatorname{Tr}K^2\le C_A R^3
              \sum_{d\le C_A R}(1+d)^{2-2p}
                  \le C'_A R^{6-2p}.
$$
所以 $t=c_A R^{p-3}$ 时行列式因子有固定上界。取 $|x-y|_\infty=4R$ 且在充分大的自由盒中，$G_k^\Lambda(x,y)\ge R^{-C_k}$，由[固定荷的下幂](../solid/meeting.md#三维中部)及自由穷竭即可，必要时增大常数。用 Jensen 得
$$
                       \mathbb E L_B\le C_{k,A} R^{3-p}\log(2R).
                                                                    \tag{3}
$$

## 先在一批同移位置上求和

令 $\delta_e=1-v_e$，$T=\sum_e\delta_e$。对一条给定的 $k$ 开迹组，步权中删弱只损失 $\prod_e v_e^{L_e}$，其中 $L_e$ 为在该键上的步数。余图真空比则只增不减。确实给定逐点剩余平方半径 $t$ 时，原图中这一因子是 $Z(J^t)/Z(J)$，其中 $J^t_{ij}=J_{ij}\sqrt{t_i t_j}$。其对 $J_e$ 的对数导数非正，由 Ginibre 单调性及点积非负即得。可先用[逐段删迹的单纯形积分](../solid/seed.md#给带反射的图加一条键)同时取出全部 $k$ 条有标签的开迹，按每点总访问次数分配耗时。故在有限盒上
$$
       0\le 1-\frac{G^\Lambda_{k,v}(x,y)}{G^\Lambda_k(x,y)}
            \le\mathbb E\Big(1-\prod_e v_e^{L_e}\Big)
            \le\sum_e\delta_e\mathbb E L_e .
$$
先在同一有限盒中把 $x,y$ 固定，只平移删弱表。由 (3)，在 $|h|_\infty\le R/8$ 的全部平移上求和，至多为 $T$ 乘 $B$ 取作 $Q_{(A+1)R}$ 内诸键时的总访问均值。送盒极限，利用原全格的平移不变性，得到
$$
   \sum_{|h|_\infty\le R/8}
          \left[1-\frac{G_{k,v}(x+h,y+h)}{g_k(4R)}\right]
                 \le C_{\beta,k,A} T R^{3-p}\log(2R).              \tag{4}
$$
这里只用到有限个点积的极限，不用给整个开迹组指定无限图律。

## 删弱图的镜像配分

以下可设 $T\le R^p$，否则 (1) 直接成立。记原全格下
$$
   L=\exp\left(-\sum_e\beta\delta_e\cos\nabla_e\theta\right),\qquad
   Z(v)=\langle L\rangle .
$$
在第一坐标为 $\lfloor R/2\rfloor$ 或 $3R$ 的平面作镜射 $\vartheta$，则
$$
      1\le\frac{\langle L\,\vartheta L\rangle}{Z(v)^2}
             \le \exp(C T^2 R^{-2p})\le C'.                        \tag{5}
$$
对两批删弱量各乘独立参数，从零到一作对数配分的二重积分。两批键相距 $\gtrsim R$，中间图都只作删弱。任意一对这样的键，其余弦协方差在零与 $C R^{-2p}$ 之间，由[两键的普通配对](../solid/tube.md#两条线的真空费用)和全格严格幂即得。先取有限图再送极限，证 (5)。

为保留 $T$ 很小时的线性因子，用
$$
           \left\|\frac{L}{Z(v)}-1\right\|_{\rm RP}^2
               =\frac{\langle L\,\vartheta L\rangle}{Z(v)^2}-1
                  \le C T^2 R^{-2p}.
$$
这里 $\|F\|_{\rm RP}^2=\langle \overline{\vartheta F}\,F\rangle$。还需在 $L$ 所在半侧保留另一枚源，不能直接把它在反射范数中按模一去掉。若 $w$ 在该半侧距镜面 $\gtrsim R$，则
$$
        \left\|e^{\mathrm i k\theta_w}\frac{L}{Z(v)}\right\|_{\rm RP}^2
          =\frac{\langle L\,\vartheta L\rangle}{Z(v)^2}
                         G_{k,v\,\vartheta v}(w,\vartheta w)
          \le C'.
$$
对含 $L/Z(v)-1$ 的同一向量，也有粗界 $C\min(1,T)$，这是**范数**的界。$T\le1$ 时只须用 $e^{-\beta T}\le L,Z(v)\le e^{\beta T}$ 作逐样本估计；$T\ge1$ 时用上一式和三角不等式。

## 分别移动两端

写
$$
      F(h,h')=G_k(x+h,y+h')-G_{k,v}(x+h,y+h').
$$
固定 $|h'|_\infty\le R/8$，在第一张镜面上作反射内积。一侧是 $x+h$ 上的单枚 $k$ 荷，另一侧是 $y+h'$ 上的反号荷乘 $1-L/Z(v)$。后一侧的范数至多 $C\min(1,T)$。沿用[联合转移谱锥](../../../ising-to-o-n/work/ward/flux/cone.md#联合谱的下界)，前一侧的位移 $h$ 在中心半径 $c_0R$ 的复多圆盘内有全纯延拓且范数至多一。确实第一方向的时间间隙至少为 $R/3$，足以吸收两个横动量乘以虚部的增长。故 $F$ 在此盘内的上界为 $C\min(1,T)$。改用第二张镜面，同理得到对 $h'$ 的延拓。这里只声称另一端在真实格点时对一端成立。

在 $[-l,l]^6$ 的整数点，$l=\lfloor c_1 R\rfloor$，取 $c_1>0$ 充分小。对上述六个坐标各用 $m+1$ 个近等距格点做 Lagrange 插值。每个一维插值算子在实区间的上确界范数至多 $C_1^m$，$1\le m\ll l$。事实上节点间距至少 $l/m$，基多项式绝对值之和至多
$$
                \sum_{j=0}^m\frac{(2m)^m}{j!(m-j)!}\le C_1^m .
$$
对单个坐标，其余坐标固定在实格点，用半径 $c_0R$ 内的 Taylor 截断再插值，误差至多 $C\min(1,T)(C_1 c_1/c_0)^m$。六个插值算子逐个望远镜相减，其余至多贡献 $C_1^{5m}$，所以先选小 $c_1$ 便使总误差至多 $C\min(1,T)2^{-m}$。无需混合复变量的解析性。

取 $m=C_k'\lceil\log(2R)\rceil$ 足够大，将多项式限制在 $h=h'$ 上并除以 $g_k(4R)$。由于固定荷下幂，所得多项式以误差 $\le C T R^{-10}$ 逼近 (4) 中的非负函数，每坐标次数至多 $2m$。三维实盒中这种多项式的最大模至多为格点平均绝对值的 $C m^6$ 倍。确实从最大点沿每坐标留出长 $c l/m^2$ 的单侧区间，Markov 不等式保证其积上模至少为最大模一半，且有 $\gtrsim(l/m^2)^3$ 个格点。代回 (4) 即得 (1)，有界的 $R$ 用单键改动的有限能量界吸收。
