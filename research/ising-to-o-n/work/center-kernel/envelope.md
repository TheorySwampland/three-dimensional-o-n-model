# 在不同实层上读同一能量函数

## 一　同一读数的通量

沿用[能带截断](band.md)的 $a_i,d_i,p_i,v_i$。本页用 $F_i=i v_i=\tfrac12\log(a_i/d_i)$，符号与[条件反熵](../center-time/reverse.md)中的半柱对数比相反，且 $F_0=0$。写 $A_i$ 为第 $i$ 步的原层代价，$R_i=i^{-1}\sum_{l=1}^i A_l$，$H_i=R_i-V_0$。

**定理。** 对任意 $0\le t<i\le L$，
$$
 \boxed{\begin{aligned}
   (p_i-p_t)(F_i)
     &= \sum_{l=t+1}^i A_l
             -p_t\log(d_t/d_i)+\tfrac12D(p_t\Vert p_i)\\
     &\ge (i-t)H_i+\tfrac12D(p_t\Vert p_i),\\
   p_t(v_i)&\le V_0+\frac{t}{i}H_i
                                     -\frac{D(p_t\Vert p_i)}{2i}.
 \end{aligned}}                                                      \tag{1}
$$
注意这两层使用同一函数 $F_i$。相比之下，若在各自的层上读相应的 $v$，两层均值之差只是 $R_i-R_t$，按约定 $R_0=V_0$。

事实上由 $p_l=a_l d_l$ 得
$$
      F_i=F_t+\log(d_t/d_i)+\tfrac12\log(p_i/p_t).
$$
对 $p_t$ 积分，利用 $p_l(F_l)=lR_l$，即得等号。又
$$
 p_t\log(d_t/d_i)
    \le p_0\log(\psi/d_{i-t})
    \le V_{T^{i-t}}(p_0)\le(i-t)V_0 .
$$
第一步用 $d_i(X_t)/d_t(X_t)=\mathbb E[d_{i-t}(X_0)/\psi(X_0)\mid X_t]$ 及条件 Jensen，后两步用[自耦合检验](../center-time/concave.md#联合凸性)和重复一步自耦合。由 $R_t\le R_i$，给出 (1) 两个不等式。

在真实球面转移上，对任意两个单层构形 $x,y$，
$$
                |F_i(x)-F_i(y)|\le\beta\sum_{s\in\Lambda}|x_s-y_s|.
                                                                        \tag{2}
$$
因为从两份端向量中扣去相同的水平半权后，各自都是场 $\beta x$ 下的对数配分取指数，其对数的单点场梯度范数至多一。若一侧没有额外实层，对应的梯度取零即可。因此写 $W_1^{\rm sum}$ 为以 (2) 右侧去掉 $\beta$ 后的距离定义的输运，则
$$
       \beta W_1^{\rm sum}(p_t,p_i)
                    \ge(i-t) H_i+\tfrac12D(p_t\Vert p_i).            \tag{3}
$$
固定中心交换异常时，[能带结论 (1)](band.md#一结论)使 $H_i\ge c\log i$，尤其对每个充分大的 $i$，相邻一对 $p_{i-1},p_i$ 在这一距离上的输运至少有对数阶。这里未再给两层加噪声。

## 二　一个共同的单层势

取任意非空 $\mathcal I\subset\{m,\ldots,L\}$，$m\ge1$，置
$$
      W(x)=\max_{i\in\mathcal I}v_i(x),\qquad
                   b_m=\frac{\log|\mathcal I|}{2m}.
$$
则
$$
 \boxed{\begin{aligned}
     T&\preceq M_{\exp(b_m-W)},\\
     0\le p_i(W-v_i)&\le V_i-R_i+b_m\qquad(i\in\mathcal I).
 \end{aligned}}                                                      \tag{4}
$$
第一行是算子二次型次序，右端为一个乘法算子。证明时用[端面收缩](ladder.md#一反向落差的指数矩)给每个 $i\in\mathcal I$ 取 $T^{2m}\preceq M_{\exp(-2mv_i)}$。将整个层空间按最先取得最大值的指标分割，$f_i$ 为 $f$ 在第 $i$ 部分的限制。则
$$
       \|T^m f\|^2
             \le |\mathcal I|\sum_i\|T^m f_i\|^2
             \le |\mathcal I|\int e^{-2mW}|f|^2d\sigma .
$$
用 $1/(2m)$ 次幂的算子单调性即得第一行。令
$$
                 \widetilde T=e^{W/2} T e^{W/2}.
$$
则 $\log\|\widetilde T\|\le b_m$。对任意边缘 $p$，因单侧权在固定边缘下只改变已知期望，
$$
       0\le V_{\widetilde T}(p)=V_T(p)-p(W)+\log\|\widetilde T\|.
$$
由此得到第二行。特别 $i\ge2$ 时其右侧至多 $2\Delta_i+b_m$。在相邻的 $i-1,i$ 均属于 $\mathcal I$ 时，相应两端代价有
$$
  C_{\widetilde T}(p_{i-1},p_i)
       = A_i-\tfrac12(p_{i-1}+p_i)(W)+\log\|\widetilde T\|
             \le \Delta_i+b_m .
$$
这里配平的相邻联合律完全未改。

在球面模型上，$W$ 的单点 Lipschitz 常数至多 $\beta/m$。用 $\widetilde T$ 代替 $T$ 时，给定任意上下两层以及水平层内某固定窗的外部，窗内条件密度比的对数绝对值至多 $2\beta$ 乘窗点数再除以 $m$。故可同时降低许多层的指定边缘代价，同时使固定窗内的单次条件更新只发生小变化。这一局部比较没有直接给出整根柱的期望比较。

## 三　小平均增量时仍需不同的活跃尺度

例如取 $t=\lfloor i/2\rfloor$。若 $i$ 属于[共用层距](window.md#二所有长度共用同一批层距)中的良好位置，可先取偶数 $i$，令 $\epsilon\downarrow0$，则 $R_i-R_{i/2}=o(H_i)$。由 (1) 有
$$
        p_{i/2}(v_{i/2}-v_i)\ge(1/2-o(1))H_i .
$$
若 (4) 的集合含这两个层距，$p_i(W-v_i)$ 却至多为 $2\Delta_i+b_m$。因此对同一组层函数，即便实际路径的 $v_{i/2}(X_{i/2})$ 和 $v_i(X_i)$ 已经[接近到较小增量](ladder.md#二整个半段只付一次增量)，把两者放在同一张 $X_{i/2}$ 上仍可有很大的差。这里没有得到排除此种差异的上界。
