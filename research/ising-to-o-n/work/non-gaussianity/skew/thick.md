# 按不动的振幅厚度截断，累计真交多得一个固定幂

**研究推导，待复核。** 采用[开边运动的分割估计](../reconnect/clockmass.md)的模型与记号，三维最近邻周期磁化率端点 $\beta_*$、固定有限 $N\ge3$、W 和可积牛顿纪录。全程固定的振幅在速度下有两臂，在终时刻的一色磁团簇下只有一臂。以下仍未与[累计速度的上界](../reconnect/motion.md#正量的交换)取得矛盾。

## 结论

$X,Y$ 为运动的两色，$f,g$ 为两磁窗。有内点的紧盒 $K$ 距两窗支撑有正距，$\eta_l$ 为非负光滑紧支近似单位，母窗在原点附近严格正。令 $M_J=\int_J\Gamma_t\,dt$，取 $0<T\le T_0$，其中 $T_0$ 充分小。存在 $0<\kappa<1/2$，使得对 $[0,T]$ 的任意固定有限分割 $\mathcal J$，网长 $d$，所有充分小的 $l>0$ 都有
$$
   \boxed{\qquad
      \sum_{J\in\mathcal J}|J|^{-1}
               \mathbb E\int_K(\eta_l*M_J)^2
           \ \gtrsim\ \frac{T^2}{T l+d\,l^{1/2+\kappa}} .
                  \qquad}                                          \tag{1}
$$
特别地，取单段有
$$
         \mathbb E\int_K(\eta_l*M_{0,T})^2
                        \gtrsim T^2 l^{-1/2-\kappa}.
$$
若能在同一批运动上证明 $O(l^{-1/2-o(1)})$ 的上界，即得矛盾。

## 一臂在双臂高度上的指数尾

记 $P$ 为到 $X,Y$ 两轴的投影，令
$$
         D_R=\frac1{R^3 b_R}\sum_i
               (|P s_i|^2-2/N)\delta_{i/R},
           \qquad c=1-2/N>0 .
$$
这份振幅在整段运动中逐点不动。其零场极限为 $D$。在[零场取点公式 (1)](../thickness/shift.md#两种正测度)中，按 $X$ 或 $Y$ 色的磁端取点，$D$ 的分布改为 $D_0+cL_{x f}$ 或 $D_0+cL_{x g}$。按速度取点时改为 $D_0+cL_{x f}+c L'_{x g}$，$D_0$ 服从原律，$L,L'$ 为独立归一参考桥占用，并与 $D_0$ 独立。两根轴在这里都属于 $P$ 的像。这些公式仍可给定全部绝对值与 FK 开边作条件预测，因实际代入时只把 $D_R$ 的函数乘入，而后将块符号平均。

取光滑非减截断 $\chi$，在 $[0,1]$ 为零，在 $[2,\infty)$ 为一，置
$$
    V_{n,x}(y)=
       \frac{\chi(2^n|y-x|)-\chi(|y-x|)}
                                  {4\pi\log2\,|y-x|^2}.
$$
这是[振幅厚点](../thickness/point.md#三种取点)中 $n$ 份二进环窗的和，每份的牛顿势在中心为一，光滑母窗允许支撑碰到环的边界。

以 $\alpha$ 记磁链系数。由[指数界 (4)](../thickness/point.md#振幅场在对数多个尺度上的指数界)和[环窗的一访和二访](../thickness/point.md#各个尺度的一访和二访)，在固定紧盒上有
$$
 \begin{aligned}
       \mathbb E|D_0(V_{n,x})|^2+
             \mathbb E|L_{xf}(V_{n,x})-\alpha n|^2&\lesssim n,\\
       \Pr\{D_0(V_{n,x})>\alpha c n/4\}&\lesssim e^{-c_1 n}.
 \end{aligned}
$$
对 $g$ 同样成立。一臂还可用逆平方势给出
$$
        \Pr\{L_{x f}(V_{n,x})>3\alpha n/2\}
                                     \lesssim 2^{-n/64}.             \tag{2}
$$
写 $p=G*f$，$\beta=1/8,\ \theta=3\log2/(32\alpha)$。令
$$
        B(y)=C\min\{2^{\beta(n+1)},|x-y|^{-\beta}\}.
$$
在分布意义下 $-\Delta B\ge0$，因为在 $|x-y|=2^{-n-1}$ 处的外向一阶导数向下跳。在窗支撑上其密度为 $\beta(1-\beta)B(y)/|x-y|^2$。由 $\beta(1-\beta)=7/64>3/32$，$p$ 有界，$C$ 足够大时有
$$
          -\Delta B\ge4\pi\alpha\theta V_{n,x}(B+p).
$$
于是 $B+p\ge p+\alpha\theta G*(V_{n,x}(B+p))$，由牛顿表示或正核比较，因势在无穷远趋零。迭代到任意阶。由参考桥按时序的访问积分，
$$
        \mathbb E\exp(\theta L_{x f}(V_{n,x}))
           =\frac1{p(x)}\sum_{k\ge0}
                      [(\alpha\theta G V_{n,x})^k p](x)
           \le\frac{B(x)+p(x)}{p(x)}\lesssim 2^{n/8}.
$$
算子 $GV$ 表先逐点乘 $V$ 再用 $G$ 卷积。$p$ 在给定紧盒有正下界。指数 Markov 即得 (2)。

## 选择共同高度

取 $n=\lfloor\frac12\log_2(1/l)\rfloor$。取连续非减的 $\omega$，在 $7/4$ 以下为零、$15/8$ 以上为一，值在 $[0,1]$。令
$$
       W_R(x)=\omega\left(\frac{D_R(V_{n,x})}{\alpha c n}\right).
$$
记 $A_t(x),B_t(x)$ 为[两份单调量](../reconnect/clockmass.md#两份单调量)，即单色磁端正测度各自以 $\phi_{l,x}$ 平滑，且取 $F_t=\eta_l*\Gamma_{R,t}$。在先热力学后格距上极限下，存在 $a>0$ 使
$$
 \begin{aligned}
  \limsup_R\mathbb E\int_K W_R (A_T+B_0)&\lesssim l^a,\\
  \limsup_R\mathbb E\int_K (1-W_R)F_t&=o_l(1).
 \end{aligned}                                                       \tag{3}
$$
第二项在 $0\le t\le T$ 上一致。

先证零时刻。固定 $l$，用捎带 $D_R$ 的测度联合极限即可，测试在紧区连续且总质量有一致高矩。所用 $D_R(V_{n,x})$ 在 $x$ 上可取一致收敛拓扑，因固定 $n$ 后测试的导数仍有统一格点矩，按光滑窗的有限维收敛和紧性即可。记 $W$ 为换成 $D$ 后的截断。由[空间覆盖的梯度界](../thickness/point.md#空间覆盖)，在略大的紧盒上
$$
         \Pr\{\|\nabla_x D(V_{n,x})\|_\infty>2^{3n/2}\}
                                        \lesssim 2^{-n}
$$
取梯度的八阶界即够。该事件乘任一端点或速度在加厚盒的总质量，以 Cauchy 仅付 $O(2^{-n/2})$。余下时，若平滑中心 $x$ 和测度取点 $y$ 相距 $O(l)$，则两处 $D(V_{n,\cdot})$ 相差 $O(2^{-n/2})$。

所以 $W(x)>0$ 要求 $D(V_{n,y})\ge (7/4)\alpha c n-O(2^{-n/2})$。在一臂取点律中用 (2) 和零场指数尾，这仍是指数小事件。可把零场尾部的阈值从 $\alpha c n/4$ 降到 $\alpha c n/5$，只改常数。$1-W(x)>0$ 则要求 $D(V_{n,y})\le (15/8)\alpha c n+O(2^{-n/2})$，在双臂取点律中概率趋零，因两臂各有均值 $\alpha n+O(1)$ 且三项方差共 $O(n)$。两式把平滑窗按中心积分均只付常数。这样得到 (3) 的零时刻版本。

换至给定时刻时，由于 $D_R$ 在全程不动，(3) 左边仍是该时刻状态的函数。积分各自受端点或速度在固定加厚盒的总质量控制，不随 $l$ 增大。用[运动密度的高矩](../reconnect/rotation.md#密度及能量)、Cauchy 及高矩插值即可保留 (3)，只需将 $a$ 缩小。

## 两时刻的乘积

固定 $l$，下文矩上界均取格距上极限，积分限在 $K$，常数在 $t$ 上一致。按[两份单调量的矩证明](../reconnect/clockmass.md#两份单调量)把单轴取到八阶、两轴乘积取到四阶，有
$$
 \mathbb E\int(A_t^8+B_t^8)\lesssim l^{-7/2},
        \qquad
 \mathbb E\int(A_t B_t)^4\lesssim l^{-3}.
$$
第一项的多内腿一侧按奇数项法为十五根内腿，至多七条内核，另一侧没有内核，开根即得。第二项每色七根内腿，至多各三条内核。[速度的空间矩](../reconnect/motion.md#速度的空间矩)同样在每个时刻的格距上极限有 $\mathbb E\int F_t^2\lesssim l^{-1}$。由 (3) 和两次 Cauchy，
$$
        \mathbb E\int (1-W_R)F_t A_t B_t
             \le \left(\mathbb E\int (1-W_R)F_t\right)^{1/2}
                  \left(\mathbb E\int F_t A_t^2B_t^2\right)^{1/2}
             =o_l(1/l).
$$
于是[真交点下界 (4)](../reconnect/clockmass.md#真交点同时看两枚块)仍给
$$
               \liminf_R\,\mathbb E\int W_R F_t A_t B_t
                                                     \gtrsim l^{-1}.
$$
另一方面，(3) 首项和八次矩按 $4/7,3/7$ 插值，再用 Cauchy，得
$$
           \limsup_R\,\mathbb E\int W_R A_T^2 B_0^2
                         \lesssim l^{-3/2+\kappa},
        \qquad 0<\kappa<\min(4a/7,1/2).
$$

最后按[各段的两个端点](../reconnect/clockmass.md#使用各段的两个端点)作带权 Cauchy。$W_R$ 全留在两时刻磁乘积一边，用 $W_R^2\le W_R$。由于 $A_t$ 不减而 $B_t$ 不增，逐点有
$$
  W_R\sum_{J=[a',b']} |J| A_{b'}^2 B_{a'}^2
        \le \sum_{J=[a',b']} |J| A_{a'}^2 B_{a'}^2
                              +d W_R A_T^2 B_0^2 .
$$
首项积分期望的上极限为 $O(T/l)$。于是
$$
   T^2/l^2\lesssim
     \left(\sum_J |J|^{-1}
              \mathbb E\int_K(\eta_l*M_J)^2\right)
                    (T/l+d l^{-3/2+\kappa}),
$$
其中第一因子的收敛与原页相同，每一段边界无时间原子，平滑核连续，固定 $l$ 后的平方积分一致可积。整理即得 (1)。
