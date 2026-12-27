# 由同温盒和给出真键的扰动尺度

研究推导，待复核。三维最近邻铁磁单位球面模型，整数 $N\ge2$，固定逆温在正紧集。取 $m_*=0$ 时的零场偶周期极限 $\pi$。记 $S$ 为任意非空有限点集，$v=|S|$，$G_{ij}=\pi X_i X_j$ 是单色二点，$x=v^{-1}\sum_{i,j\in S} G_{ij}$。在两端属于 $S$ 的真键上，取实系数 $|f_e|\le1$，
$$
      F=\sum_{e=ij}f_e(s_i\cdot s_j-\pi(s_i\cdot s_j)),\qquad
      L(S)=\min\{\sqrt{v x},\
                 v^{2/3} x^{1/6}\}.
$$
则
$$
   \boxed{\quad
         |t|L(S)\le c
         \quad\Longrightarrow\quad
              \log\pi e^{tF}\le C t^2 L(S)^2 .
         \quad}                                                      \tag{1}
$$
系数和支撑无需平移或内部的空间对称。特别 $x\lesssim v^{2/3}$ 给 $L(S)\lesssim v^{7/9}$。在边长 $R$ 的盒内，对真键可取
$$
      L_R=\min\left\{\sqrt{R^3 X_R},\
            R^2 X_R^{1/6}\right\}
               \lesssim R^{7/3},                    \tag{2}
$$
其中 $X_R=\sum_{i\in Q_R}G_{0i}$，也可将 $G$ 换成点积。此处只在一处固定逆温的零场用原图盒和。

## 熵为常数量级的真实扰动

记 $D=D(\nu\Vert\pi)$。若 $D\le1$，则对 $\nu$ 下的二阶矩矩阵 $G^\nu_{ij}=\nu X_i X_j$ 有
$$
      G^\nu\preceq C(-\Delta)^{-1},\qquad
            \sum_{i,j\in S}G^\nu_{ij}\le C v x .                    \tag{3}
$$
矩阵只在有限支撑上测试。事实上[位移高斯支配](../anisotropy/even.md#保留零频的二点上界)在偶周期上给零和表 $w$ 的指数矩界
$\log\pi_L e^{X_w}\le w^{\mathsf T}(-\Delta_L)^{-1}w/(2\beta)$。任意固定实表在周期上先减均值，因 $m_*=0$，自旋平均的二阶矩趋零，指数中所减的项一致有界且趋零。右端按格频求和，三维原点奇性可积。因此体极限可用全格 Green 核。对 $w=\mathbf1_S$ 则直接用真实方差的次高斯上界，例如[一元锥源估计](../center/cycle.md#一个有限图的系数估计)在 $X$ 轴的零均值情形。两者均给 $\pi\exp(c X_w^2/B_w)\le C$，其中 $B_w$ 分别为 Green 二次型及 $v x$。用熵变分得 (3)。

由第一式取三份张量积再压缩到 $(i,i,i)$，给
$$
   \sum_{i,j\in S}(G^\nu_{ij})^3
       \le C\sum_{i,j\in S}[(-\Delta)^{-1}_{ij}]^3
       \lesssim v\log(2v).                                          \tag{4}
$$
最后用三维格点 Green 核 $\lesssim(1+|i-j|)^{-1}$，对每行按最近 $v$ 个位置求和。同法取一次幂就给 $x\lesssim v^{2/3}$。(4) 没有逐项比较不同温度下的二点。

## 回到变键后的图

取 $\nu$ 为 $e^{tF}$ 重权的 $\pi$，$p(t)=\log\pi e^{tF}$。对 $|t|\le c_0$，所有键仍在固定正紧集内，可由充分大偶周期上同样重权取极限。给定 $D\le1$，在新图上用[零场能量界 (2)](radius.md#高斯半径上的零场能量界)，另由[双窗式 (2)](../doubling/twin.md#结论)将每对真键的协方差绝对值估计成两边各选一个端点的四个二点之和乘常数。后者对 $s_i+s_j$ 取平方模即可。由 (3) 得
$$
       p''(t)\le C L(S)^2,\qquad
       D(t)=t p'(t)-p(t)=\int_0^t u p''(u)\,du .
$$
取 $|t|L(S)\le c$，因 $x\ge1/N$ 可令 $|t|\le c_0$。由 $D(0)=0$ 和上式，$c$ 足够小时 $D$ 在整个区间不超过 $1/2$。再积分一次即证 (1)。

对 $N=2,3,4$，另可取
$L(S)=v^{2/3}$。只需在 $D\le1$ 的重权图用[圆周比较](../../../ising-to-o-n/work/embedding/energy.md#精确比较)或[三、四分量的真键恒等式](../../../ising-to-o-n/work/non-gaussianity/newton/minor.md#两条正交桥)，再用[四腿上界](../../../ising-to-o-n/work/large-charge/labelexchange.md#三角不等式)，各边对协方差的绝对值由交叉的两种普通核乘积之和控制。总方差至多 $C\sum_{i,j\in S}(G^\nu_{ij})^2\lesssim v^{4/3}$，最后用两份张量积。

## 两条推论

在 $m_*=0$ 的零场，固定全部 $N\ge2$，对[整盒复窗 (1)](../targetclock/holder.md#结论)的真键族，可以取 (2) 所列 $L_R$。特别
$$
        \sum_{e\text{ 在盒内}}
             |\partial_{J_e}\pi(s_x\cdot s_y)|
             \ \lesssim\ \sqrt{a_d a_{\min(d,R)}}\, L_R ,
        \qquad a_d=X_d/d^3,\quad d=1+|x-y|_\infty .                 \tag{5}
$$
确实，边长 $s$ 的子盒有 (1) 的指数矩，$L_s/L_R\lesssim (s/R)^{3/2}$ 由 $X$ 不减。原文按对数键强的凸组合中先将整盒常数取小，使所有分组的指数矩均落在 (1) 的小区间。分组数的加权和及 $\ell^2$ 修正与该文相同。在 $\beta_*$ 的[二荷纪录多点式 (1)](../targetclock/plate.md#结论)也可用 (2)，这里须取充分小的固定 $C_1$。其各小组需要的两侧四阶密度界与二阶修正仍由同一缩小给出。

对两枚距离 $r$ 的真键，还得到
$$
        |\operatorname{Cov}_\pi(E_e,E_f)|
           \lesssim (1+r)^{-4/3}.                 \tag{6}
$$
在[轴向谱质量的证明](trace.md#标量与单边的上界)中，两间隔盒的能量均值的方差换成 (2) 的平方除以 $R^6$ 即可。异方向或键位错开时用同一处的平面反射。这里只控制局部改动，在整个晶格同时改温所需的系数和仍无一致上界。
