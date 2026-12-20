# 若磁化率阈值提前，固定后验温度的球面方向律必须失去对数 Sobolev 界

## 结论

用[固定记录长度](radius.md)的 $N\ge3,d=3N,V=L^3,Z_{L,b}$。取任意一列偶周期格，每格分成边长 $\ell_L$ 的等大立方块 $B$，$\ell_L$ 整除 $L$，且 $\ell_L\to\infty$，允许只用整个环面一块。把每个实边坐标归到正方向边的起点所在的块。在每块取
$$
                         |y_B|^2=q_B|B|,\qquad q_B>0.
$$
以各块球面均匀概率的乘积为参考，写 $\omega_h$ 为按 $Z_{L,b}(\nabla^*y+h)$ 倾斜后的概率，$h$ 为沿第一轴的均匀场。定义
$$
   \mathcal I_L(b,(q_B),h)=
        \int\left|\nabla_{\rm tan}\log\frac{d\omega_h}{d\omega_0}\right|^2
                     d\omega_h .
$$
梯度是各块球面上用原欧氏距离诱导的切向梯度。对某个 $C$，若 $\omega_0$ 满足对数 Sobolev 不等式
$$
       D(f\omega_0\Vert\omega_0)
           \le C\int|\nabla_{\rm tan}\log f|^2 f\,d\omega_0
          \quad(f>0,\ \omega_0 f=1),
$$
则 $C\ge D(\omega_h\Vert\omega_0)/\mathcal I_L$。

**定理。** 假设 $\beta_*<\beta_{\rm ord}$。给定任意
$$
        0<a<\beta_*<c<b_1<b_2<\beta_{\rm ord},
$$
存在同一列 $h_n\downarrow0$ 和 $\alpha_n\in(a,c)$，对几乎每个 $b\in[b_1,b_2]$ 成立下述断言。置
$$
      t_n=b-\alpha_n,\qquad
      q_n=d t_n+t_n^2 c_{\alpha_n,h_n}.
$$
则
$$
 \boxed{\quad
 \lim_{n\to\infty}\sqrt{h_n}
 \lim_{\epsilon\downarrow0}\limsup_{L\to\infty}
 \ \sup_{\sum_B |B|\,|q_B-q_n|\le\epsilon V}
     \frac{D(\omega_{h_n}\Vert\omega_0)}
                 {\mathcal I_L(b,(q_B),h_n)}=+\infty .
 \quad}                                                             \tag{1}
$$
若分子、分母同为零，取比值为零。每个 $n$ 用于下界的壳上分子严格正。体积极限的列和分块方式预先固定，零测例外集可以依赖它们。

这里 $b$ 固定不随 $n$ 或 $L$ 改变。可把 $a,c,b_1,b_2$ 取在 $\beta_*$ 任意小的邻域内，故可事前把 $q_n$ 的统一上界取得任意小。这是一个仅测零场球面律和齐次小场似然比的必要条件。要排除间隙，只须在某个这样的温度区间内一个正测度的 $b$ 集合上，控制 (1) 所用的比值为 $O_b(h_n^{-1/2})$，无需所有正密度的对数 Sobolev 界。下文尚未取得该上界。

## 一　块长度一起固定

先说明[固定总长度定理](radius.md)中的极限公式 (7)、(8)、(10)、(11) 也适用于当前球面乘积，只要对每个固定参数组 $b,q,h$，长度表满足
$$
            V^{-1}\sum_B |B|\,|q_B-q|\longrightarrow0 .             \tag{2}
$$
跟随该文取 $0<u<b$，$q=q_u(h)=d u+u^2c_{b-u,h}$。高斯记录 $\rho_{u,h}$ 仍以 $Y=uG+\sqrt u\,\xi$ 定义。此时
$$
       V^{-1}\sum_B \left||Y_B|^2-q|B|\right|
                    \longrightarrow0\qquad\text{依概率}.            \tag{3}
$$
确实高斯平方及交叉项在每块上除块体积后的 $L^1$ 误差为 $O(\ell_L^{-3/2})$。对 $|G_B|^2/|B|$，先在每块内用平移的固定边长 $l$ 小块作平均，因局部量有界，边界误差为 $O(l/\ell_L)$。用 Jensen 和周期平移不变性，当前绝对偏差的均值由固定小块的绝对偏差均值加边界误差控制。固定 $l$ 取体极限，正场态遍历，零场各遍历分量的键能相同，故再送 $l\to\infty$ 均值趋零。这证明 (3)。

在 $\gamma_u=\mathcal N(0,u I)$ 下，(3) 左边不超过 $\epsilon$ 的事件的指数率，当先送 $L\to\infty$ 再送 $\epsilon\downarrow0$，与只限制总平方和的相同。上界直接用总平方和。下界要求每块的 $|Y_B|^2/|B|$ 都落在 $(q-\epsilon,q+\epsilon)$，独立相乘，取对数除以 $V$ 恰为在一块上除以 $|B|$ 的量。用[单个球面的密度计算](radius.md#一先按长度积分)并令 $\ell_L\to\infty$ 即得。

若两个长度表各自与 $q$ 的平均绝对差至多 $\epsilon$，沿每块径向对应，两个记录之差的欧氏范数至多 $\sqrt{2\epsilon V}$，因为 $(\sqrt x-\sqrt y)^2\le|x-y|$。故所有对数配分的改变量至多 $C\sqrt\epsilon V$。结合 (3) 和上一段的指数率，就得到与单个球面完全相同的极限公式 (7)。对 $h$ 的邻域中各场分别选相应的 $u$，长度表保持不变，故同样由凸性传递导数。非负配分比的指数矩按[确定长度比较](radius.md#三从高斯长度转到确定长度)传递，径向改动对所有因子和归一化对数的代价仍为 $C\sqrt\epsilon V$，得该文 (10)、(11)。所用公式要求在零场和所考察的小场均能选到 $u\in(0,b)$。下面 $\alpha=b-u$ 与 $u$ 都在正紧区间内，由该文 (6) 满足此条件。

特别地，取 $t=b-\alpha$，按**正场**选长度 $q=q_t(h)$，在极小式 (7) 中正场的极小参数恰为 $t$，零场的极小参数记为 $t_0'$。令
$$
       J_\alpha(h)=h M_\alpha(h)-P_\alpha(h),\qquad
       e_\alpha(h)=\partial_\alpha P_\alpha(h)
                    =(c_{\alpha,0}-c_{\alpha,h})/2 .
$$
则 $|t_0'-t|\le2t^2|e_\alpha(h)|/d$。对 $\Psi(u,0)$ 在 $t_0'$ 与 $t$ 之间积分，其导数分子 $q_u(0)-q$ 的绝对值在全段至多 $2t^2|e_\alpha(h)|$。由 (8)、(11) 的分块版本，
$$
 \liminf_L V^{-1}D(\omega_h\Vert\omega_0)
     \ge J_\alpha(h)-C t^2 e_\alpha(h)^2-C(1+t^{-3})h^2 .            \tag{4}
$$
这里 $\Psi(t,0)-\Psi(t_0',0)$ 是非负的，所以它增大球面增压，在正向熵中按减号计入。(4) 对满足 (2) 的任意长度表序列及子列成立。

## 二　同时控制齐次场和键能响应

在 $[a,c]$ 定义
$$
          W(h)=\max_{\alpha\in[a,c]}(c-\alpha)^4 P_\alpha(h).
$$
$W$ 凸，$W(h)/h\to0$。后一点由该紧区间全无自发磁化，且 $P_\alpha(h)/h$ 随 $h\downarrow0$ 单调趋零，连续函数在紧区间上的这个收敛一致。又
$$
                   W(h)/h^{3/2}\longrightarrow\infty
$$
由[不可和温度的盒压强下界](field.md)在 $\beta_*$ 处得到。对 $W$ 可微的 $h$，必有
$$
              \limsup_{h\downarrow0}
                    \frac{hW'(h)-W(h)}{h^{3/2}}=\infty .            \tag{5}
$$
否则 $(W(h)/h)'$ 几乎处处至多 $C h^{-1/2}$，在每个远离零的区间用绝对连续性积分再趋零，得到矛盾。

由 (5) 选 $h_n\downarrow0$，取任意最大点 $\alpha_n$。最大点在开区间，因为 $a$ 的磁化率有限，$P_a(h)=O(h^2)$，而 $c$ 端权为零。在可微点 $W'$ 与任一达到最大值的函数导数相同。将 (5) 的子列取足够稀，使
$$
                 J_{\alpha_n}(h_n)\ge n^4 h_n^{3/2}.               \tag{6}
$$
另外，最大点的温度导数和 $P_\alpha(h)\le h$ 给出
$$
       e_{\alpha_n}(h_n)=\frac{4P_{\alpha_n}(h_n)}{c-\alpha_n},
       \qquad c-\alpha_n\ge (W(h_n)/h_n)^{1/4}\ge h_n^{1/8}
$$
对充分大的 $n$ 成立。因此 $e_{\alpha_n}(h_n)^2=O(h_n^{7/4})$。在整个 $b$ 区间上 $t_n$ 有统一正下界，故 (4) 在每个固定 $n$ 先送体极限，给出对充分大的 $n$，
$$
        \liminf_L V^{-1}D(\omega_{h_n}\Vert\omega_0)
                         \ge \tfrac12 n^4 h_n^{3/2}                 \tag{7}
$$
对满足 (2) 且 $q=q_n$ 的全部长度表成立。这里用了 $c<b_1$。这一步没有假定在 $(\beta_*,c)$ 上各温度都不可和。

## 三　切向信息的温度积分

固定 $\alpha,h,L$，以 $F_0,F_h$ 分别记起点为 $\alpha$、均匀场 $0,h$ 的两种自旋概率。用高斯梯度通道 $Y=tG+\sqrt t\,\xi$，输出分别记 $\rho_t^0,\rho_t^h$，在此段中 $t$ 变化时起点 $\alpha$ 固定。令
$$
  R(t)=D(\rho_t^h\Vert\rho_t^0),\qquad
  w_a(t,y)=\langle G\rangle_{L,\alpha+t,\nabla^*y+a}\quad(a=0,h).
$$
有精确恒等式
$$
       R'(t)=\tfrac12\int |w_h(t,y)-w_0(t,y)|^2\,d\rho_t^h(y).      \tag{8}
$$
事实上对 Lebesgue 测度的输出密度 $f_a$ 是 $\mathcal N(tG,tI)$ 的混合，故
$$
     \nabla\log f_a=-y/t+w_a,\qquad
     \partial_t f_a=\tfrac12\Delta f_a-\operatorname{div}(w_a f_a).
$$
在 $\int f_h\log(f_h/f_0)$ 中微分并分部积分，扩散项给负的半倍对数比梯度平方，漂移项给 $w_h-w_0$ 与此梯度的内积，而此梯度即 $w_h-w_0$。固定有限图时移位有界，在 $t$ 的正紧区间有足够的高斯尾进行这些操作。这证明 (8)。

取 $\alpha=\alpha_n,h=h_n$，在 $t=b-\alpha_n$ 处记
$$
              I_{n,L}(b)=2R'(t)/V.
$$
由[记录相对熵损失](exponential.md#五均匀场)，在 $t=b_1-\alpha_n$ 已有
$0\le D(F_h\Vert F_0)-R(t)\le C V h_n^2$。由 (8) 和相对熵在取边缘后不增，
$$
                    \int_{b_1}^{b_2} I_{n,L}(b)\,db\le C h_n^2 .
$$
Fatou 及 $\sum n^{-2}<\infty$ 表明，对几乎每个 $b$，充分大的 $n$ 均满足
$$
                      \liminf_L I_{n,L}(b)\le n^2 h_n^2 .           \tag{9}
$$

固定这样的 $b,n$，选一列 $L$ 使 $I_{n,L}(b)\le2n^2 h_n^2$。在 $\rho_t^h$ 下条件于各块长度，方向律就是 $\omega_h$。同一长度表下两种方向律的对数比梯度，是 $w_h-w_0$ 向球面乘积切空间的正交投影。故 $\mathcal I_L$ 对随机长度取平均再除 $V$ 至多 $I_{n,L}(b)$。(3) 使随机长度表依概率满足 (2)，于是可在所选体积列上逐项选确定的长度表，满足 (2) 且
$$
                \mathcal I_L(b,(q_B),h_n)/V\le4n^2h_n^2 .
$$
精确地，取足够慢地趋零的容差使 (2) 左侧小于该容差的概率大于 $3/4$，再用 Markov 使信息上界成立的概率至少 $1/2$。将这些长度表用于 (7)，得到 (1) 内层两个极限的下界 $n^2/(8\sqrt{h_n})$。

这条必要条件允许造成上界失效的长度表依赖于 $L$。仅用几乎处处的固定半径上界，还需补上对附近壳的局部一致性。这里所证的切向信息小，指在正场方向律下对零场方向律的相对 Fisher 信息，不意味着给定每份记录后的全部协方差算子都小。
