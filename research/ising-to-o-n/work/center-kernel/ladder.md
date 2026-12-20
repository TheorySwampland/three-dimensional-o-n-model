# 沿同一半根柱比较不同尺度的能量

## 一　反向落差的指数矩

取[能带截断](band.md)的 $v_i,R_i,H_j$，约定本页 $R_0=V_0$。正侧写 $Z_i=v_i(X_i)$，负侧也可将 $X_i$ 都换成 $X_{-i}$。对 $0\le i<j\le L$ 定义
$$
       r(i,j)=\min\{j,\ \max(2i,1/2)\}.
$$
则对任意平方可积实函数 $f,g$，
$$
 \boxed{\qquad
   \big|\mathbb E[e^{r(i,j)(Z_i-Z_j)} f(X_i)g(X_j)]\big|
                         \le \|f\|_{L^2(p_i)}\|g\|_{L^2(p_j)} .
 \qquad}                                                            \tag{1}
$$
这只用关于真实层的 Schur 界，不需要先给谱测度选取能量带。

事实上令 $l_i=i$ 对 $i\ge1$，$l_0=1/2$。有
$$
      T^{2l_i}\preceq M_{\exp(-2l_i v_i)},\qquad
         \|T^s M_{\exp(sv_i)}\|\le1\quad(0\le s\le l_i).
$$
对任一 $i$，第一式见[联合保留区域](band.md#四联合保留区域只付固定的谱代价)。第二式由幂指数 $s/l_i$ 的算子单调性取出 $T^{2s}$ 的界，也可直接用[端面收缩](../center-time/contact.md#条带两个端面)。令 $r=r(i,j)$，于是 $0\le r-i\le l_i$ 且 $0\le j-r\le l_j$。按两层联合密度 $d_i(x)T^{j-i}(x,y)a_j(y)$，(1) 左侧就是
$$
  \left|\left\langle
       T^{r-i}e^{(r-i)v_i}\sqrt{p_i}\,f,\
       T^{j-r}e^{(j-r)v_j}\sqrt{p_j}\,g
                           \right\rangle\right|,
$$
其中指数因子先乘到各自的函数上。两侧分别用收缩即得。选择其它 $i\le r\le r(i,j)$ 也成立。

因此 $\mathbb E e^{r(Z_i-Z_j)}\le1$，反向落差满足
$$
 \Pr(Z_i-Z_j>s)\le e^{-rs},\qquad
        \mathbb E|Z_j-Z_i|\le R_j-R_i+2/r .                         \tag{2}
$$
事实上对正部还有
$$
                  \mathbb E(Z_i-Z_j-s)_+\le \frac{e^{-rs}}{2r},
                         \qquad s\ge0 .                              \tag{3}
$$
证明时将该正部表示为对 $h$ 的积分，事件为 $Z_i\ge h+s,\ Z_j<h$。在 (1) 中取
$$
 f=\mathbf1_{\{v_i\ge h+s\}}e^{-r(v_i-h-s)},\qquad
 g=\mathbf1_{\{v_j<h\}}e^{r(v_j-h)}.
$$
右端两个范数的平方对 $h$ 积分各为 $1/(2r)$，故得 (3)。(2) 第二式也可相应把 $2/r$ 换成 $1/r$。

## 二　整个半段只付一次增量

令 $1\le m<j\le L$。在同一真实半路径上有
$$
  \boxed{\qquad
   \mathbb E\left[\max_{m\le i\le j} Z_i-\min_{m\le i\le j}Z_i\right]
         \le R_j-R_m+C\frac{\log(2m)}m .
  \qquad}                                                           \tag{4}
$$
先用 (2) 证明整条半路径的最大反向落差。对每个 $l\ge m$ 只考虑 $l<i\le2l$，该对的参数 $r(l,i)=i$。故
$$
 \Pr\!\left(\max_{m\le l<i\le\min(2l,L)}(Z_l-Z_i)>s\right)
                 \le \sum_{l=m}^{L-1}l e^{-ls}.
$$
按 $s$ 积分，在 $s=4\log(2m)/m$ 分开并先用概率至多一，得最大正部的均值至多 $C\log(2m)/m$。任意一对 $m\le l<i$ 的落差可在 $l,2l,4l,\ldots$ 逐次相加，末段停在 $i$。第 $b$ 段的左端至少为 $2^b m$，所以上述估计按 $b$ 求和，得
$$
           \mathbb E\max_{m\le l<i\le L}(Z_l-Z_i)_+
                                  \le C'\log(2m)/m .
$$
现在最大值至多 $Z_j$ 加上该正部，最小值至少 $Z_m$ 减去该正部，证明 (4)。

特别地，以宽 $w$ 的平移等长带来读两侧的 $Z_i$，可选同一个平移使两条半段 $m\le i\le j$ 中至少一条内部出现不同带标的概率至多
$$
           \frac{2}{w}\left(R_j-R_m+C\frac{\log(2m)}m\right).
$$
对平移取均匀平均即得。但两条半段各自所在的带不必相同，此处也未将中心放进其中。对半径 $m$ 内各层用[原来的同带判据](band.md#三一批共用的频带)仍需支付 $R_m-V_0$。

## 三　多段同时定权

再取 $0\le i_0<\cdots<i_n\le L$，每段各取 $i_b\le r_b\le r(i_b,i_{b+1})$，不需按同一比例分割。则
$$
       \mathbb E\exp\left\{\sum_{b=0}^{n-1}
                         r_b(Z_{i_b}-Z_{i_{b+1}})\right\}\le1 .
$$
将每个 $T^{i_{b+1}-i_b}$ 按 $r_b$ 分成两幂，内部位置 $i_b$ 的乘子指数为 $r_b-r_{b-1}$，可以分成 $i_b-r_{b-1}$ 和 $r_b-i_b$ 两项分别与两旁的幂组合。各因子或其转置都是第一节的收缩，两端剩下的向量均为单位向量 $\sqrt p$。这证明多段的结论，使用的是同一条路径的联合密度。
