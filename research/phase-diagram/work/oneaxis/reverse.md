# 自由盒中心异常要求局部磁化沿齐次场反向下降

**研究推导，待复核。** 三维最近邻铁磁，固定有限 $N\ge3$，$m_*(\beta)=0$。沿一列 $L\to\infty$，设普通自由立方体 $\Lambda_L=[-L,L]^3$ 的原点固定局部极限为 $\eta$，异于唯一平移不变态 $\pi$。在**同一立方体**上施加齐次场 $hY$，记
$$
                  m_x(h)=\langle Y_x\rangle_{L,h},\qquad
                 M(h)=\pi_h(Y_0).
$$
这里 $m_x$ 保留了体积依赖。$\pi_h$ 为齐次正场的平移不变参考态。下面不预先假设各点 $m_x$ 随齐次场不减。

## 必要条件

取充分大的固定 $A$，令
$$
        h_* = A(\log L/L)^{3/2},\qquad
        \theta_0=\frac7{135},\qquad
        \gamma_0=\frac{3\theta_0}{2+3\theta_0}=\frac7{97}.
$$
对每个固定 $x$ 和沿原列每个充分大的 $L$，
$$
     \boxed{\qquad
       \int_0^{h_*}m_x(h)\frac{dh}h\ge c_x>0,\qquad
       m_x(h_*)\le C_\theta h_*^\theta\quad(0<\theta<\theta_0).
              \qquad}                                               \tag{1}
$$
尤其 $m_x$ 在该段内的最大值至少是 $c'_x/\log L$。对于任意
$$
      0<\delta<\frac{3\theta_0/2}{3/2-\gamma_0}
                          =\frac{679}{12465},
$$
取 $\gamma<\gamma_0$ 充分接近上端点。则
$$
  \boxed{\qquad
      \int_{c_\gamma L^{-3+\gamma}}^{h_*}
          \mathbf1_{\{h m_x'(h)\le-\delta m_x(h)\}}\frac{dh}h
                 \ge c_\delta\log L .
         \qquad}                                                     \tag{2}
$$
这里是**同一份均匀正场**下，某点对全部格点纵向截断二点的行和必须为负，而且相对于该点横向行和有固定比例。若对原点证明左边是 $o(\log L)$，对某个允许的 $\delta$ 和充分接近上端点的 $\gamma$ 成立即足以排除中心异常。只需排除该特定强度及持续时间的反向下降。

## 齐次场的有限图恒等式

横轴取 $X\perp Y$，记
$$
       T_{ij}=\langle X_i X_j\rangle_{L,h},\qquad
       P_{ij}=\operatorname{Cov}_{L,h}(Y_i,Y_j),\qquad D=T-P .
$$
由同时旋转的 Ward 恒等式及[实场协方差支配](../../../ising-to-o-n/work/continuity/last-axis.md#两个比较)，
$$
        h\sum_jT_{ij}=m_i>0,\quad m_i'=\sum_jP_{ij},\qquad
              |P_{ij}|\le T_{ij}.
$$
利用[同号两腿](../rootwave/window.md#同号两腿限制小体积)的有限图论证，
$D_{ij}=m_i m_j-\langle(Y_i+\mathrm i X_i)(Y_j+\mathrm i X_j)\rangle_{L,h}\le m_i m_j$。故
$$
    \boxed{\quad
        |h m_i'|\le m_i,\qquad
            h m_i'\ge m_i\big(1-h\sum_j m_j\big) .
           \quad}                                                   \tag{3}
$$
对任意实列 $a$，由 $2|a_i a_j|\le a_i^2+a_j^2$ 有
$0\preceq hP\preceq U=\operatorname{diag}(m_i)$，从而
$h^2 P U^{-1}P\preceq hP$。两端代入全一列并按 $dh/h$ 积分，得到对所有 $h_0>0$ 都成立的总量界
$$
        \boxed{\quad
         \int_0^{h_0}\sum_i
             |h\partial_h\sqrt{m_i(h)}|^2\frac{dh}h
                    \le\frac14\sum_i m_i(h_0) .
              \quad}                                                \tag{4}
$$
这里没有使用各点导数的符号。总磁化 $\sum_i m_i$ 则由方差非负而不减。

## 一段正场已足以隔离外壁

给定任意固定的 $0<\gamma<1$。设点 $x$ 到外部距离至少为 $l$，其中
$L^{1-\gamma}\le l\le L$。取
$$
                  h=A(\log L/l)^{3/2}.
$$
对全部这样的 $x,l$，用充分大的固定 $A$ 可得
$$
      m_x(h)\le M(h)+O(L^{-5}).                                    \tag{5}
$$
另外对 $l=L$ 附近的固定位置，可以取 $h=h_*$。对任意固定有限支撑的 $b_i\perp X$，给立方体律和参考态再各乘一份 $\exp\sum_i b_i\cdot s_i$ 归一，记两份二点为 $T^{L}_{h,b}$ 及 $T_{h,b}$。则在固定 $x$ 处
$$
                       T^{L}_{h_*,b}(x,x)=T_{h_*,b}(x,x)+o(1).     \tag{6}
$$

为说明 $h$ 的选择，按[实际二阶矩的指数尾 (5)](../response/scale.md#截面的宽度取实际二阶矩的立方根)及[正场刚度上界 (4)](../response/rooted.md#取实际尺度)，有
$$
       \sum_z(1+|z|_\infty)^2 e^{c|z|_\infty/d}T_h(z)\le C d^3,
              \qquad d\le C h^{-2/3}.
$$
故在 $|z|_\infty\ge l/3$ 时，取 $A$ 足够大可把 $T_h(z)$ 压到 $L^{-300}$ 以下。$T_{h,b}$ 只多常数倍，因为给定垂直于 $X$ 的投影后，$X$ 符号二点非负，局部重权只付 $\exp(2\sum|b_i|)$。下文对 (5) 取 $b=0$。

以原立方体的最外一层为壁 $S$，在该层另加 $H Y$，$H=L^{40}$。把立方体放在一个足够大的周期盒中，先选周期使尚未加壁的参考盒二点在全部所用位置上与 $T_{h,b}$ 相差至多 $L^{-300}$。加壁后由[平方根比较 (1)](../sign/julia.md)，从 $x$ 到立方体任一点的二点平方根改变至多
$C H |S| L^{-150}$。特别到 $S$ 仍有任意所需的固定高幂小量。

比较已有壁的周期盒和已有壁的自由立方体，在原立方体中二者的边缘密度比除去归一化常数后只读 $S$。两律均以至少 $1-Ce^{-c L^8}$ 的概率满足
$\max_{i\in S}|s_i-e_Y|\le L^{-16}$，由单点场的球面积分及其它邻场有界即得。在此集合内，两份对数密度之差的振幅为 $O(L^{-14})$，因为只有 $O(L^2)$ 条外接边。用集合概率归一后，密度比为 $1+O(L^{-14})$。于是二点加性误差至多 $O(L^{-14})$。

到壁的二点还须保持更小的量级。给定垂直投影及 $X$ 符号后，在立方体内按对应符号开边核加边。由[强壁下的到壁事件](../response/insulate.md#同一面上的强场)，周期图中 $x$ 在立方体内连到 $S$ 的概率至多为
$C\sqrt H\sum_{j\in S} T^{\rm wall}(x,j)$。这一步补回 $|X_j|$ 时只需 $\sqrt H$，而 $x$ 处的邻场一致有界。条件开边核在两图相同，因此上述密度比将这个事件的概率传给自由柱，坏集只加指数小量。已有壁的周期图到壁二点平方根至多为 $C L^{-108}$，平方后再乘 $C\sqrt H|S|$，故已有壁的自由柱中到壁二点至多为 $O(L^{-194})$。最后对自由图再次应用平方根比较撤去 $H$，每个从 $x$ 出发的二点平方根变化至多 $C H |S| L^{-90}$。因此得 (6)，且 $b=0$ 时对全部二点求和乘 $h$，由 Ward 及参考核非负得到 (5)。固定 $x$ 时外壁距离大于 $L/2$，直接在 $h=h_*$ 用同一证明即可。

## 低场段的必要积分

由[一根坐标的对角识别](../response/diagonal.md)，存在固定的 $x_0$ 和上述有限场 $b$，使
$\eta_b(X_{x_0}^2)\ne\pi_b(X_{x_0}^2)$。零场的立方体律沿所取列趋于 $\eta$，而 $h_*\downarrow0$ 时 $\pi_{h_*}\to\pi$。故由 (6)，在原自由盒上
$\sqrt{T^L_{h,b}(x_0,x_0)}$ 从零至 $h_*$ 的改变量绝对值有统一正下界。另一方面，按[真实场平方根比较](../sign/julia.md)取无穷小场差，对每个 $h>0$ 有
$$
   \left|\frac{d}{dh}\sqrt{T^L_{h,b}(x_0,x_0)}\right|
        \le\sum_z T^L_{h,b}(x_0,z)
        \le e^{2\sum_i |b_i|}\,m_{x_0}(h)/h .
$$
积分给出 (1) 的第一式。按[相邻根的移动](../response/rooted.md#把一处的条件传给所有固定点)，任意相邻 $x,y$ 对所有 $0<h\le1$ 有 $T_{xz}\le C T_{yz}$，$C$ 只依赖于 $\beta,N$。故同一积分下界对每个固定 $x$ 都成立。第二式由 (5) 及[各向同性磁化上界](../anisotropy/combine.md#终点横向磁化率与两种稀疏记录)得出。

## 反向斜率的时长

取 $0<\theta<\theta_0$，$\gamma<3\theta/(2+3\theta)$ 且 $\gamma>0$，另置
$$
          h_0=A\left(\frac{\log L}{L^{1-\gamma}}\right)^{3/2}.
$$
在外层厚度 $L^{1-\gamma}$ 以外用 (5)，其余处用 $m_i\le1$。由 $\frac32\theta(1-\gamma)>\gamma$，
$$
           \sum_i m_i(h)\le\sum_i m_i(h_0)
                              \le C_\gamma L^{3-\gamma}
                            \qquad (0\le h\le h_0).
$$
由 (3)，在 $h\le h_b=c_\gamma L^{-3+\gamma}$ 且 $c_\gamma$ 充分小时，各点 $h m_i'\ge m_i/2$。故
$$
     \int_0^{h_b}m_x(h)\frac{dh}h\le2m_x(h_b).
$$
由 (1)，在 $[h_b,h_*]$ 内有一点 $h_p$ 满足 $m_x(h_p)\ge c'_x/\log L$。在 $[h_p,h_*]$ 积分负对数斜率
$w_x(h)=-h m_x'(h)/m_x(h)$，得
$$
       \int_{h_p}^{h_*}w_x(h)\frac{dh}h
           \ge \frac32\theta\log L-O_x(\log\log L) .
$$
整段长度至多 $(3/2-\gamma)\log L+O_\gamma(\log\log L)$。由 $w_x\le1$，只要
$\delta(3/2-\gamma)<3\theta/2$ 就得 (2)。所取端点允许先选 $\theta$ 再选 $\gamma$ 充分接近各自上限。
