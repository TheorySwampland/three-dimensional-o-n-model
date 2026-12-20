# 磁化路径的连续时钟和穿越代价

取[闭路判据](detour.md)的三维有序零场平移遍历态 $\nu$，$N\ge5$，磁化 $m e_X$，$m>0$。固定纵向长波泛函 $L=L_X$。在[单腿路径](share.md)上，用每个访问消耗的半径平方作为逗留时间。这给出一对互逆的跳率，鞅在跳时的增量只需两个局部相对响应之差。下文还给出每点带权总时间的精确 Green 公式。

## 跳率

记 $q_i=p_i^2\in(0,1]$，只有有限多个分量不等于一。用
$$
 \begin{aligned}
 Z_p&=\nu W_p,\qquad b_i=p_i\nu_p X_i,\qquad
             F(q)=Z_p\prod_v q_v^{N/2-1},\qquad U_i(q)=b_i F(q),\\
 d(q)&=L(W_p)/Z_p,\qquad
 H_i(q)=\frac{L(W_pX_i)}{\nu(W_pX_i)}-d(q),\qquad
 M_i(q)=d(q)+H_i(q).
 \end{aligned}
$$
$W_p$ 将每条边 $uv$ 的强度改为 $\beta p_up_v$。所有 $b_i>0$，且由[单步界 (1)](share.md#单步界)，$|H_i|\le c=I a_T/m$，$I$ 是单位窗的牛顿积分。

起点为 $o$，初始 $q=\mathbf1$。过程在点 $i$ 时，$q_i$ 以速度一递减，其余坐标不变。此时向相邻 $j$ 的瞬时跳率为
$$
      \lambda_{ij}(q)=\frac{\beta}{2}\frac{b_j}{b_i},
      \qquad \lambda_{ij}(q)\lambda_{ji}(q)=\frac{\beta^2}{4}.         \tag{1}
$$
第二式比较的是同一阵列上的两个方向。跳时不另改变 $q$。以 $I_t$ 记当前位置，有
$$
              q_v(t)=1-\int_0^t\mathbf1_{\{I_s=v\}}\,ds .
$$

事实上[单标号积分](../../continuity/return.md#带标号的球面积分)在参数 $s=q_i(1-u^2)$ 下给下一跳等待时间与去向的联合分布
$$
            \frac{\beta}{2}
             \frac{U_j(q-s\delta_i)}{U_i(q)}\,ds,\qquad
             0<s<q_i,\quad j\sim i .
$$
将该式积分，对任意起始 $q$ 都等于总概率一。故在等待时间 $s$ 尚未跳的概率是 $U_i(q-s\delta_i)/U_i(q)$，剩余过程从当前参数重新开始。这也给出
$$
                 \partial_i U_i=\frac{\beta}{2}\sum_{j\sim i}U_j .
$$
同一公式对 $U_i M_i$ 成立，只需在远处插入纵向标号、中心化后取长波。故 $M_{I_t}(q(t))$ 在跳时读出正是原单腿导数鞅，跳间则是已知尚未跳时下一步读数的条件均值。

### 时间不会在有限处累积

前 $n$ 跳时刻记作 $T_n$。有
$$
       T_n/n\longrightarrow v>0\qquad\mathbb P_m\text{ 几乎处处}.    \tag{2}
$$
用[份额表示 (4)–(6)](share.md#按访问分配份额)。从原点先均匀走一步再走一条单腿，以后每步报告本页的时间份额。报告序列在单侧上对定向无穷路径计数概率绝对连续，因为后者相对前者的有限前缀密度趋于严格正的值，见该文 (6)。也可直接先用柱集上一致绝对连续，再由事件的柱逼近传至整条序列。定向计数概率下位移与份额平稳遍历。首步不报告时间不影响平均。平均份额的均值 $v$ 严格正，因每个访问份额几乎处处为正。将起步后的点平移回原点即得 (2)。特别是过程可以定义到一切有限时间，各点剩余半径在有限时刻严格正。

## 穿越任一固定阈值

下文在时间积分内省略 $(q(t))$，$i=I_t$，$\partial_i$ 是对 $q_i$ 的偏导数，$M_n$ 仍表示第 $n$ 跳后的读数。固定 $a\in\mathbb R$，令
$$
 D_a(s,t)=(t-a)_+-(s-a)_+-\mathbf1_{\{s>a\}}(t-s).
$$
这是非负数，只有从一个阈值侧跳到另一个阈值侧或触及阈值才可能非零。则
$$
 \begin{aligned}
 \mathbb E_m(M_n-a)_+-(M_0-a)_+
   &=\mathbb E_m\int_0^{T_n}\sum_{j\sim i}\lambda_{ij}D_a(M_i,M_j)\,dt,\\
 \operatorname{Var}_m M_n
   &=\mathbb E_m\int_0^{T_n}\sum_{j\sim i}\lambda_{ij}(H_j-H_i)^2\,dt
     =o(n).
 \end{aligned}                                                        \tag{3}
$$
确实，跳间的时间导数为
$$
       -\partial_i M_i=-\sum_{j\sim i}\lambda_{ij}(M_j-M_i).
$$
每次等待内对下一跳的显式密度积分，跳变函数的期望等于先乘相应跳率再沿逗留时间积分的期望。特别是到 $T_n$ 为止总跳率的时间积分期望等于 $n$。由 $|H|\le c$，跳幅至多 $2c$。又由[单步界](share.md#单步界)沿一次逗留 $d$ 的总变差一致有界，故前 $n$ 跳内各读数有确定界。对 $(s-a)_+$ 和 $s^2$ 在跳间逐段用绝对连续函数链式法则，再补上跳变，即得两式。等于阈值的时刻导数选零即可。末项用[次线性方差](step.md)。

由[一阶矩判据](detour.md)及 (2)，若 $a_L>0$，则对**每个** $a$，(3) 的第一行右侧随 $n$ 趋于无穷。特别有
$$
  \mathbb E_m\int_0^\infty
   \mathbf1_{\{|d-a|\le3c\}}\sum_{j\sim i}\lambda_{ij}(H_j-H_i)^2\,dt
                   =\infty .                                          \tag{4}
$$
事实上将第一行的阈值在 $[a-2c,a+2c]$ 上积分。非零时必有 $|d-a|\le3c$，而 $D_u(s,t)$ 对全实轴的 $u$ 积分是 $(s-t)^2/2$。

## 任意窄的响应区间

还可把 (4) 的固定宽度改成任意开区间，同时把跳变换成一个星形的连续响应。任取非负、非零、紧支连续函数 $w$，令
$$
     G(s)=\int_{\mathbb R}(s-u)_+ w(u)\,du,\qquad
     \mathcal A_n(w)=
        -\mathbb E_m\int_0^{T_n} w(d)\,H_i\,\partial_i d\,dt .
$$
则
$$
 \left|\mathcal A_n(w)-\big(\mathbb E_m G(M_n)-G(M_0)\big)\right|
                \le 4c\|w\|_1 .                                      \tag{5}
$$
事实上在逐段光滑的过程中用
$$
     \mathrm d\big[G(d)+G'(d)H_i\big]
      =G'(d)\,\mathrm dM - w(d)H_i\,\partial_i d\,\mathrm dt .
$$
此处左侧取过程微分，$M=M_{I_t}(q(t))$。因 $d(q(t))$ 连续且在有限跳内总变差有界，这个公式也可按跳间求导和跳时求差直接理解。第一项期望积分为零，由 (3) 的同一补偿即可。方括号内函数和 $G(M)$ 相差至多 $2c\|w\|_1$，证得 (5)。

若 $a_L>0$，则由 (3) 和一阶矩判据，**每个这样的 $w$ 都有 $\mathcal A_n(w)\to+\infty$**。更精确地，
$$
        \mathcal A_n(w)=\|w\|_1\,\mathbb E_m(M_n)_+ + O_w(1).
$$
因 $\int_0^{T_n}w(d)\partial_i d\,dt$ 为 $-G'(d(q(T_n)))+G'(0)$，可把 $H_i$ 换成 $H_i-h$，任取固定常数 $h$。故只要对某一个 $w,h$ 沿一列 $n$ 有对应的有符号积分上界，便能推出 $a_L=0$。这里的局部量是
$$
    \partial_i d=\frac{\beta}{2p_i}
       \sum_{j\sim i}p_j\,\ell_p(s_i\cdot s_j),\qquad
    |b_i\partial_i d|\le C                                             \tag{6}
$$
由[单步界 (1)](share.md#单步界)得出。

## 横向二点是占用时间

任意固定点 $z$，$K_{iz}^p=\nu_p(Y_iY_z)$，$K_{iz}=K_{iz}^{\mathbf1}$。有
$$
 \boxed{\qquad
 \mathbb E_m\int_0^\infty\frac{\mathbf1_{\{I_t=z\}}}{b_z(q(t))}\,dt
                            =\frac{2K_{oz}}m .
 \qquad}                                                              \tag{7}
$$
令 $V_{iz}=F p_i p_z K_{iz}^p$。按[带标号球面积分](../../continuity/return.md#带标号的球面积分)保留第二个标号，得
$$
    \partial_i V_{iz}=\frac{\beta}{2}\sum_{j\sim i} V_{jz}
                     +\frac12\mathbf1_{\{i=z\}}F .
$$
将等式从 $q_i=0$ 积到当前位置，零端项为零，除以 $U_i$。第一项是下一跳后 $V_{jz}/U_j$ 的条件均值，第二项是下一跳之前 (7) 左侧积分的一半的条件均值。迭代 $n$ 次，余项是第 $n$ 跳后
$$
                V_{iz}/U_i=p_z K_{iz}^p/\nu_p X_i
$$
的期望，由[横向余项消失 (5)](splice.md#在一条磁化路径上)趋零。

由 (7) 可定义一份从 $o$ 到 $z$ 的桥概率 $\mathfrak B_{oz}$。对走过 $k$ 条有向边的任意最近邻串 $x_0=o,\ldots,x_k=z$，给 $k+1$ 个逗留时间 $t_0,\ldots,t_k>0$，最后一份只算至读出时刻。令 $q_v=1-\sum_{l:x_l=v}t_l>0$。密度为
$$
       d\mathfrak B_{oz}=
          \frac{(\beta/2)^k}{2K_{oz}}\ F(q)\prod_{l=0}^k dt_l .           \tag{8}
$$
事实上按 (1) 前的等待公式逐项相乘，最后一份只乘未跳概率，所有中间的 $U$ 消去，剩下 $(\beta/2)^k U_z(q)/m$。乘 $m/(2K_{oz}b_z)$ 即为 (8)。这也是从两横向标号出发到配完的路径律，且包括最后一份时间后对反向完全对称。$K_{oz}>0$ 同样由任一固定串的正权可见。

任取 $h$，写 $J_z=(H_z-h)b_z\partial_z d$。由 (5) 和 (8) 得
$$
  -\frac2m\sum_z K_{oz}\,
      \mathfrak B_{oz}\big[\mathbf1_{\{k<n\}}w(d) J_z\big]
          =\|w\|_1\,\mathbb E_m(M_n)_+ +O_{w,h}(1).                      \tag{9}
$$
由于将路径反转、平移回原点再对 $z$ 求和不改变左侧，也可把 $J_z$ 换成 $J_o$ 或两者的平均。计数截断 $k<n$ 必须保留到求和以后。尤其，若 $a_L>0$，则任意非空开区间 $D\subset\mathbb R$ 都有
$$
 \sum_z K_{oz}\mathfrak B_{oz}
       [\mathbf1_{\{d\in D\}}(-J_z)_+]=\infty,\qquad
 \sum_z K_{oz}\mathfrak B_{oz}\{d\in D\}=\infty .                         \tag{10}
$$
第一式选支在 $D$ 中的 $w$，第二式用 (6)。分别置 $h=c,-c$，还得到每个这样的区间内 $b_z\partial_z d$ 的正部及负部在同一带权和下各自发散。反之，只要在某一开区间控制住其中一侧即可排除纵向振幅。这里没有得到这项估计。
