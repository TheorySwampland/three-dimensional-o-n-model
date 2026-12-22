# 三层零场模型的实接缝压强判据

## 结论

取三维最近邻单位球面铁磁，$3\le N<\infty$，固定 $\beta>0$ 且 $m_*(\beta)=0$。以 $\pi$ 记此时唯一的平移不变态，$X$ 为第一坐标。取三份相同的周期格，$L$ 偶，单层体积 $V=L^3$，各层内部权重不变。加上竖边指数
$$
 t\sum_i\big(s_i^1\cdot s_i^3+X_i^1 X_i^2+\varepsilon X_i^2 X_i^3\big),
 \qquad \varepsilon\in\{+1,-1\},\quad t>0.
$$
上标 $1,2,3$ 标层。$13$ 之间保留全部坐标，接触第二层的两组竖边只用第一坐标。以 $Z_\varepsilon(t)$ 表示配分函数，定义
$$
                F_\beta(t)=\lim_{L\to\infty}
                     \frac1V\log\frac{Z_+(t)}{Z_-(t)} .
$$
两个压强都有有限程热力学极限。写 $K(x)=\pi(X_0X_x)$，$\chi=N\sum_xK(x)$。

**定理。** 有
$$
 \boxed{\qquad
      \lim_{t\downarrow0}\frac{F_\beta(t)}{t^3}
                  =2\sum_{x,y}K(x)K(y)K(x-y)
         \quad\text{允许 }+\infty ,
 \qquad}                                                           \tag{1}
$$
其中右侧无穷当且仅当 $\chi=\infty$。特别地，
$$
 \boxed{\qquad
        \chi<\infty\qquad\Longleftrightarrow\qquad
        \liminf_{t\downarrow0}\frac{F_\beta(t)}{t^3}<\infty .
 \qquad}                                                           \tag{2}
$$
因此 $\beta_*=\beta_{\rm ord}$ 等价于对每个 $\beta<\beta_{\rm ord}$、$\beta>0$，有一列 $t\downarrow0$ 使这条实接缝的压强差不超过 $C_\beta t^3$。这项检验没有外场，体积极限在竖边减弱之前。下文不假定在两个阈值之间没有重入。

## 一　给定第一坐标振幅后删边

给定每点除第一坐标外的全部坐标，令 $r_i^a=|X_i^a|$。符号是 Ising 自旋，边强模长是原边强乘两端振幅，只在 $23$ 接缝有变号。两种配分函数在给定这些数据后，其余不含符号的权完全相同。

对任意有限 Ising 图，以非负 $J$ 与任意符号表 $\tau$ 比较 $Z(J),Z(\tau J)$。则
$$
        \log Z(J)-\log Z(\tau J)
$$
非负且随每个 $J_e$ 不减。事实上对两种图分别取独立符号 $\sigma,\sigma'$，令 $u=(\sigma+\sigma')/2,v=(\sigma-\sigma')/2$。给定每点 $u,v$ 哪一个为零，其余符号独立参考下权重为铁磁 Ising，因为正号边给 $2J(u_i u_j+v_i v_j)$，负号边给 $2J(u_i v_j+v_i u_j)$。所以 $\langle\sigma_i\sigma_j\rangle_J\pm\langle\sigma'_i\sigma'_j\rangle_{\tau J}$ 均非负，由两种组合的条件二点非负可知。对各边求导即得单调性，从零积分给非负性。

取边长 $l$ 的立方块 $B$，在各层相同位置平铺，取 $L$ 为 $2l$ 的倍数。将给定振幅下的符号配分比按上段删掉所有块间边，留下各块的比值。对总配分比用负号图的其余坐标边缘为平均律，再取对数作 Jensen，得到
$$
          V^{-1}\log[Z_+(t)/Z_-(t)]
             \ge |B|^{-1}\mathbb E_{-,t} L_B(t;r),                  \tag{3}
$$
其中 $L_B$ 是固定振幅的三层符号图在该块内的对数配分比，水平边用自由边界。只有给定振幅后的符号图删了边，振幅仍按完整负号模型测量。

给定一层振幅表，写
$$
 c_{B,a}(i,j)=r_i^a r_j^a
          \langle \sigma_i^a\sigma_j^a\rangle_{\beta r^a r^a,B}^{\rm free}.
$$
在 $t=0$ 展开有限块对数配分，三个竖边类型各取一次是有符号差的首项。因为每层符号有整体反号，$23$ 出现奇数次时其余两类也必须为奇数次。因此
$$
 L_B(t;r)=2 t^3\sum_{i,j,k\in B}
           c_{B,1}(i,k)c_{B,2}(i,j)c_{B,3}(j,k)+O_l(t^4).           \tag{4}
$$
这里使用两份符号配分共有的零阶归一，线性项为零，余项因固定有限块内指数有界而一致于全部振幅。$13$ 的非第一坐标在给定时是公共常数。

先取 $L\to\infty$，再送 $t\downarrow0$，负号模型的任何局部聚点都为 $\pi^{\otimes3}$。确实相互作用变为三层解耦，任一层边缘平移不变，故都是 $\pi$。给定其它层后本层仍是原规格的 Gibbs 态，$\pi$ 的极端性使条件律几乎必为 $\pi$，见[球面分类](../continuity/sphere.md)与[尾平凡](../continuity/glue.md)。因 (4) 的系数是固定窗连续读数，(3) 给出
$$
 \liminf_{t\downarrow0}\frac{F_\beta(t)}{t^3}
  \ge \frac{2}{|B|}\sum_{i,j,k\in B}
       \bar c_B(i,k)\bar c_B(i,j)\bar c_B(j,k),                    \tag{5}
$$
其中 $\bar c_B$ 对原单层 $\pi$ 的振幅取平均。

## 二　恢复原二点及三角和

给定 $\pi$ 中第一坐标以外的投影，条件符号律满足耦合 $\beta r_i r_j$ 的零场 Ising 规格。这里需要该条件模型的唯一性。令 $m_i^+(r)$ 为固定振幅下全正符号边界的无限体积极限。对立方块 $B$ 和 $h>0$，
$$
 h |B|\,\mathbb E_\pi[r_0m_0^+(r)]
 \le \mathbb E_\pi\log
       \left\langle e^{h\sum_{i\in B}r_i\sigma_i}\right\rangle^+_{B,r}
 \le C_\beta|\partial B|+\log\pi e^{h\sum_{i\in B}X_i}.
$$
第一步由 Jensen、正边界单调及平移不变性，第二步将正边界换回实际外符号，密度比至多为边界阶指数，再用 Jensen。普通 DLR 边界比较使最后一项除体积趋于 $P_\beta(h)$。先扩大盒子，再用 $P_\beta(h)/h\to0$，得 $\mathbb E_\pi[r_0m_0^+(r)]=0$。振幅几乎必正，所有点的全正和全负边界极限均值相同，单调耦合给出两态相等，故条件符号态唯一。

于是对任何固定相对位移 $x$，
$\bar c_B(i,i+x)\to K(x)$ 当 $i$ 离块边界趋于无穷。可先平移到根，逐份振幅用条件态唯一性，再有界收敛。对固定 $x,y$ 在 (5) 中令 $j=i+x,k=i+y$，除去有界厚度的边界，块平均趋于 $K(x)K(y)K(x-y)$。全部项非负，取任意有限对集再增大即得 (1) 的下界。

若 $\chi=\infty$，写 $Q_R=[-R,R]^3$，在 $\ell^2(Q_R)$ 上取半正定矩阵 $A_R(i,j)=K(i-j)$。令 $v$ 为归一常向量，则
$$
 \sum_{x,y}K(x)K(y)K(x-y)
 \ge |Q_R|^{-1}\operatorname{Tr} A_R^3
 \ge |Q_R|^{-1}(v^{\mathsf T}A_R v)^3
 \ge c_N\left(\frac{\sum_{x\in Q_R}K(x)}R\right)^3 .
$$
第一步把每个根的和扩至全空间，末步用每个位移在盒内至少出现 $(R+1)^3$ 次。由[短弦计数 (2)](chord.md#结论)，右端趋于无穷。这证明 (1) 中不可和情形，且避免将热力学压强直接在竖边零点求三次导数。

## 三　有限磁化率下两层的弱实场

现在假设 $\chi<\infty$。先只看 $1,3$ 两层，保留 $13$ 竖边的各向同性耦合 $t$，各点可有任意 $|H_i^a|\le t$ 的第一轴场。记 $Y,Z$ 为两根共同未受场轴，$K_{ij}^H=\langle Y_iY_j\rangle$，下标暂时含层号。以下证明对充分小的 $t$，
$$
 \sup_i\sum_j K_{ij}^H\le C_\beta,\qquad
 \sup_{i\in1}\sum_{j\in3}K_{ij}^H\le C_\beta t .                     \tag{6}
$$

和竖边全无、无场的两独立层作比较。在独立层中横向核 $K^0$ 由[局部切面收缩](../phase-diagram/susceptibility.md)一致指数衰减，跨层为零。对 $Y_iY_j$ 用[两图读数比较 (2)](transport.md#端点估计)，其中边改量只需 $t$。新的核先用平凡界一，旧核平方根仍有一致行和，每点只有一条新的边。因此
$$
                       |K_{ij}^H-K_{ij}^0|\le C_\beta t
$$
对所有标号一致。

对任一割 $D$ 和 $a\in D,b\notin D$ 还有
$$
 K_{ab}^H\le
       2\sum_{i\in D,j\notin D}J_{ij}
                  (K_{ai}^H K_{bj}^H+K_{aj}^H K_{bi}^H).             \tag{7}
$$
在 $D$ 内的 $Y,Z$ 平面旋转不改场项。对 $Y_a Z_b$ 作同一[切面分部积分](../continuity/cut.md#只用两种荷源的切面证明)，给每键两个非负四腿项之差。非负性由给定其余分量后展开剩余圆周模型得到。用和控制差，该和是
$\langle z_i z_j\bar z_a\bar z_b\rangle/4$，$z=Y+\mathrm i Z$。由[同号端点配对 (2)](../phase-diagram/slot.md#二切平面与重复度)取两荷，得到 (7)。

取 $D$ 为以 $a$ 空间位置为中心、半径 $R$ 的两层共同立方体。只有水平边跨割。先固定足够大的 $R$，令独立层的
$2\sum_{i\in D,j\notin D}J_{ij}(K_{ai}^0+K_{aj}^0)$ 小于 $1/4$，再取 $t$ 足够小使新核下该和至多 $1/2$。在 $L>4R+4$ 时反复用 (7)，每步根移动不超过 $R+1$，得两层的空间指数衰减。较小的有限多个格子用有界点数。得到 (6) 第一式。再取 $D$ 为整个第一层，只有耦合 $t$ 的竖边跨割，对第三层全部 $b$ 求和，两次使用第一式即得第二式。

## 四　切开中间层得到三次上界

固定第二层自旋。余下两层的对数配分记为 $p(f,g)$，$f,g$ 是各自第一轴实场，这里不除以体积。取 $f_i=g_i=t X_i^2$，要比较 $p(f,g)$ 与 $p(f,-g)$。整体反号给 $p(0,g)=p(0,-g)$，故
$$
 p(f,g)-p(f,-g)=
 \int_0^1 da\int_{-1}^1 db
       \sum_{i\in1,j\in3} f_i g_j\,
                \operatorname{Cov}_{a f,b g}(X_i,X_j).
$$
由于[同轴场纵横支配](../ising-ii/lorentz.md)，用 (6) 和 $|f_i|,|g_j|\le t$ 就有绝对值至多 $C_\beta V t^3$。给定第二层的界一致于其构形，取回第二层平均并归一化，即得 (2) 所需的有限上界。

## 五　有限磁化率下的精确系数

证明 (1) 还需保留三次系数。对固定的空间位移 $x$，在 $L\to\infty,t\downarrow0$ 的任意序列上，有
$$
 t^{-1}\operatorname{Cov}_{f,g}(X_0^1,X_x^3)
        \longrightarrow \sum_k K(k)K(x-k)                           \tag{8}
$$
一致于所有 $|f_i|,|g_j|\le t$。实际两层耦合仍为 $t$。固定场，将 $13$ 耦合从零增到 $t$。在初端协方差为零，导数是对空间点 $k$ 求和的三阶累积量
$$
     \kappa(X_0^1,X_x^3,s_k^1\cdot s_k^3).
$$
把它写成两个 $X$ 的乘积与点积的协方差，再减去两种单个 $X$ 与点积的协方差乘另一个 $X$ 的均值。[两窗分解](factor.md)和第三节的指数尾给上界 $C(e^{-c\,{\rm dist}(k,0)}+e^{-c\,{\rm dist}(k,x)})$，距离取最短周期距离。该节比较对 $13$ 耦合在 $[0,t]$ 中变化仍一致。对各固定 $k,x$ 以及出现的每个坐标词，用同一[两图读数比较](transport.md#端点估计)，与无场独立层的差为 $O_{\beta}(t)$。无场独立层的累积量趋于 $K(k)K(x-k)$，因为只有点积的第一坐标项留下。积分除以 $t$ 得 (8)。

而且 (8) 左边绝对值有一致于 $x$ 的 $C e^{-c'\,{\rm dist}(0,x)}$ 上界。事实上对第三节 (7) 用整层作割，除以 $t$，两项均由空间指数尾的卷积控制，再用纵横支配。故第四节的双积分除以 $Vt^3$ 后可以先截固定空间位移。写 $d=p(f,g)-p(f,-g)$，此处恢复 $f_i=g_i=t X_i^2$。在正号模型下对第二层取期望，$\mathbb E_{+,t}X_i^2 X_{i+x}^2$ 趋于 $K(x)$，因为同第一节的解耦极限，且正号图平移不变。由 (8) 和双积分的面积二，先送 $L\to\infty$ 再送 $t\downarrow0$ 的上下极限都给
$$
            \frac{\mathbb E_{+,t}d}{Vt^3}
                  \longrightarrow 2\sum_{x,k}K(x)K(k)K(x-k).
$$
最后 $\log(Z_+/Z_-)=-\log\mathbb E_{+,t}e^{-d}\le\mathbb E_{+,t}d$。结合第二节的下界完成证明。已知的有限上界用到了单层磁化率可和，在仅知单层无自发磁化的整个开温区内还缺少相应的三次上界。
