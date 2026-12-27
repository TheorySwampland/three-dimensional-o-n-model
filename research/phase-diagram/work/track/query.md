# 读出被动坐标后另取较大的角场

研究推导，待复核。任意固定 $N\ge3$，[两块作用](cut.md)的齐次偶周期，参数在紧段，$\gamma$ 有正底，$\delta=\gamma-\kappa+u>0$。记 $\lambda_t$ 为加 $tX$ 后的被动坐标 $v=Q$ 的联合律，$r_i=(1-|v_i|^2)^{1/2}$。给定 $v$，在全周期取单位角图，键强 $\gamma r_i r_j$，在每个点给**单位角**加同一场 $s\cos\theta_i$。记该角期望为 $\langle\cdot\rangle_{r,s}$。$s$ 是另行试读的强度。

固定任意指标集 $A$ 和其上的角读数 $|f|\le1$。允许再乘 $[0,1]$ 中局部半径的单项式 $\prod_{i\in A}r_i^{l_i}$，令 $k=|A|+\sum_i l_i$，$l_i$ 是非负整数。写 $\phi(r)=\prod r_i^{l_i}\langle f\rangle_{r,s}$。则任意 $0<t,s\le1$，
$$
   \boxed{\qquad
          |(\lambda_t-\lambda_0)\phi|
                     \le C k s^{-1} (t/\delta^3)^{1/9}.
                   \qquad}                                         \tag{1}
$$
位置与体积均任意。局部直径可以和周期同阶，实际计算 $\phi$ 时需要整张半径表。

## 只用一阶导数的整表读数

对任意光滑半径函数 $\Phi$，$|\partial_{r_i}\Phi|\le D_i$，
$$
  \operatorname{Var}_{\lambda_q}\Phi
               \le C \delta^{-2/3}q^{-7/9}\sum_i D_i^2
                               \qquad(0<q\le1).                     \tag{2}
$$
在[被动坐标平方 (2)](cost.md#两次分部多留一项)取 $\alpha=0$，保留 $q m_i+B_i$ 乘 $|w_i|^2$，有
$$
           \operatorname{Var}\Phi\le
              E\sum_i \frac{m_i^2}{q m_i+B_i}|\nabla_{v_i}\Phi|^2 ,
       \qquad B_i=2u M_{ii}+(\gamma-\kappa)\sum_{j\sim i}M_{ij}.
$$
这里的 $m_i,M_{ij}$ 使用**原角场** $q r_i$。如引文末段，$B_i\ge c\delta M_{ii}\sum_{j\sim i} r_j^2$。另有 $m_i\le C r_i^2$，直接条件于其余角，在本点场模至多 $C r_i$ 的单圆周计算。用引文 (5) 得
$$
   r_i^{-2}\frac{m_i^2}{q m_i+B_i}
       \le C\min\left\{ q^{-1},\
          \frac{\delta^{-1}q^{-2/3}r_i^{-8/3}}
                                      {\sum_{j\sim i}r_j^2}\right\}.
$$
第二项取 $2/3$ 次、第一项取 $1/3$ 次。所得 $r_i^{-16/9}(\sum_{j\sim i}r_j^2)^{-2/3}$ 的期望有界，因为星形邻域的条件密度与乘积先验一致可比，$r^2$ 的先验在零处有界。先以 $\sqrt{(r_i^2+\epsilon)/(1+\epsilon)}$ 替换 $r_i$ 使 $\Phi$ 对 $v$ 光滑，偏导的费用仍至多 $D_i/r_i$，再送 $\epsilon\downarrow0$ 即得 (2)。

## 另取的角场

令 $\Phi=\sum_x \phi\circ\tau_x$ 为全部平移的和。对 $r_i$ 求导时，显式项至多 $\sum l_j$，其它项只需当前角图上 $f$ 的各平移与至多六条近邻余弦的协方差绝对值之和。由[任意两窗 (1)](first.md)，丢掉分母和回避后，每个协方差至多为两组点之间 $C\langle\sin\theta_j\sin\theta_l\rangle_{r,s}$ 之和。重叠时可用单点对角有正底。角图可不平移不变，逐行用共同转动仍有
$$
                s\sum_l\langle\sin\theta_j\sin\theta_l\rangle_{r,s}
                     =\langle\cos\theta_j\rangle_{r,s}\le1 .
$$
故每个 $D_i\le C k/s$，不要求任何半径有正下界。对 (2) 和原图的 $\operatorname{Var}\sum X_i\le V/q$ 用 Cauchy，得到
$$
    |\partial_q \lambda_q\phi|\le C k s^{-1}\delta^{-1/3}q^{-8/9}.
$$
这里平移平均使用的是原表的平移不变性。沿 $q$ 积到 $t$ 给 (1)。不曾要求 $\lambda_q$ 有序，也没有把 $q$ 当成试读角场。
