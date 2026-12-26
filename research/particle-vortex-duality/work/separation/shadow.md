# 原格单磁层原子消失必在临界留下一枚一次以内的不可见带荷点

**条件推导，待复核。** 三维最近邻零场自由 XY，设临界标准柱曲率一致有界。令
$$
    0<b_R<\beta_\chi,\qquad 0<c_0\le R m_{\rm ax}(b_R)\le C_0,
    \qquad v_R^2=X_R/R^3,\qquad
    X_R=\sum_{x\in Q_R}G_{\beta_\chi}(x).
$$
记 $a(b)=\lim_{n\to\infty}e^{n m_{\rm ax}(b)}\sum_zG_b(n,z)$ 为原格整层的真实原子。这里只读一片上的一荷，不增加磁原子与下一段谱有隙的条件。

## 结论

若沿一列
$$
                         \frac{R a(b_R)}{X_R}\longrightarrow0 ,     \tag{1}
$$
则存在整数 $n\to\infty$，$n=o(R)$，以及只读时间零一张 $D_r=\{0\}\times[-r,r]^2$ 上真角的复函数 $A_n$，$r=o(n)$。它带荷一，内部角共轭使它取复共轭。沿一条子列，取 $\beta=b_R$，有
$$
 \boxed{\begin{aligned}
   t^\beta_n(A_n)&\longrightarrow1,\\
   \limsup_n \mathcal N_{\lfloor hn\rfloor}^{\beta}(A_n)
                 &\le C h^{-1}\qquad(0<h\le1),\\
    E_\beta\left[A_n\prod_{j=1}^k s^{i_j}_{x_j}/v_n^k\right]
                 &\longrightarrow0 .
 \end{aligned}}                                                       \tag{2}
$$
最后一行是 $\prod_j s_{x_j}^{i_j}$ 整体除以 $v_n^k$，对任意固定 $k$ 的互离磁点、与原点也分开，按 $1/n$ 重标后的互离紧集一致。$t$ 是全格正时间反射范数，$\mathcal N$ 是[四倍自由盒壳预测](retreat.md)的一阶范数。

若此外
$$
       (\beta_\chi-b_R)T_R\le L,\qquad T_R=R^3p_R,\quad d_0<2         \tag{3}
$$
用[热单标尺度](../thermal/block.md)，则同一 (2) **同时在 $\beta=\beta_\chi$ 成立**。不需要 $v_j$ 满足正则变化，也不需要限制 $\Delta_*<1$。可只在此处使用 (3)。临界结论中的 $A_n$ 可再投到空间立方群不变部分，保持 (2)，此时支撑为三张坐标片的并。

因此 (3) 下，只须在临界所有子列排除 (2) 的带荷点，就有
$$
            a(b_R)\asymp X_R/R,\qquad \chi(b_R)\asymp X_R .
                                                                    \tag{4}
$$
若 $R m_{\rm ax}(b_R)\to\mu>0$，则任一同列热磁极限的二阶矩 $B$ 严格正，且**可见磁质量 $M=\mu$**，在 $\mu$ 有原子。由[层谱 (4)](../mass/limit.md#一个二阶矩与一个层谱检验)，原格原子贡献的归一权为 $a(b_R)\coth(m_{\rm ax}(b_R)/2)/X_R$，正下界即足够，其上界也给 (4) 的反向。这里的排除是对允许任意增长的原格读数而说，其要求只到次数一，低于原键流的次数二。不限制热态中高维插入的可见性。

## 取原格真原子的条件平均

先固定 $R,b_R$，记 $m=m_{\rm ax}(b_R)$，$a=a(b_R)$，$Z=e^{i\theta}$，$H_N=\sum_zG_{b_R}(N,z)$。沿用[小片的真原子向量](../mass/patch.md#把平面命中读成一个强极限)，将片宽改为 $2r+1$，
$$
    W_r=\lim_{N\to\infty}
       \frac{\sum_z E_{b_R}[Z_{(N,z)}\mid D_r]}{\sqrt{H_{2N}}},
               \qquad F=W_r/\|W_r\|_2 .
$$
以下所有给出集合的条件均指已给出其上的全部真角。极限在普通二阶范数，$\|W_r\|_2\ge 2r+1$。对 $1\le r\le R$，由[一次全对齐 (5)](../mass/fixed.md#一个固定向量同时控制所有时间)和任意角上盖，把 $D_r$ 放大到 $Q_R$ 使用固定壳，
$$
              \|W_r\|_\infty\le C R,\qquad
              \|F\|_\infty\le C R/r .
$$
而且[零动量投影 (5)](../mass/patch.md#把平面命中读成一个强极限)给
$$
              \sum_zE_{b_R}[\bar F\,\tau_{(2R,z)}F]
                                      \ge c r^2.
$$
每项至多 $(t_R^{b_R}(F))^2$，由时间转移和平移酉性。当 $|z|_\infty>4R$，另有上界 $e^{-m(|z|_\infty-2r)}$，由沿相应坐标转移、普通范数一和零均值。置 $s=r/R$，在 $C R\log(e/s)$ 以外尾和不超过下界的一半，故
$$
                      t_R^{b_R}(F)\ge c s/\log(e/s).                \tag{5}
$$
这里对后一步关键的是用 $W_r$ 本身作探针，而非仅使用上面的全对齐估计。

## 任意实磁窗对这个小片只读到原格单磁权

给定尺度 $r\ll n\le R$，令
$$
   V=\sum_x h_x\cdot s_x,\qquad
     |h_x|\le C/(n^3v_n),\qquad
     c n\le |x|_\infty\le Cn
                   \quad\text{在非零处}.
$$
$h_x$ 为任意实二分量。写 $E=E_{b_R}$。则
$$
 \boxed{\qquad
        |E[F e^V]|\le C'\frac{\sqrt a}{r v_n} .
        \qquad}                                                      \tag{6}
$$
先作固定格距估计。对平面以外的点 $y$，有
$$
             \left|E\{E[s_y\mid D_r]e^V\}\right|
                            \le C'\sum_x |h_x|G_{b_R}(y-x).          \tag{7}
$$
为证此式，先在有限自由图内写 $E_\xi$ 为给出 $D_r$ 后的条件律，$E_{\xi,w}$ 为再乘 $e^{wV}$ 归一的律。对 $0\le w\le1$ 有
$$
                   c'\le E_\xi e^{wV}\le C'.
$$
事实上[任意外角 (1)](../../../ising-to-o-n/work/xy-cft/separated/outer.md#首次到达共同外点)在窗内各单点给 $C v_n$，由[固定距离的正壁磁化](../insertion/energy.md#磁板的实场比较)。对二点配对，$\sum_{x,x'}|h_x h_{x'}|G_c(x-x')\le C'$，求和级数给上界，下界用 Jensen。图取足够大使磁窗附近的固定比例内盒完整。

对实场 $w h$，由[实向量协方差的一条路 (1)](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)，
$$
    |E_{\xi,1}s_y-E_\xi s_y|
          \le \int_0^1\sum_x |h_x| K^\circ_{yx}(\xi,w)\,dw .
$$
将两边乘 $E_\xi e^V$ 再对 $\xi$ 的零场真边缘积分。因 $E_\xi e^V/E_\xi e^{wV}\le C$，可改用 $C E_\xi e^{wV}$。这样每条标记路的条件分母消掉，补回给出 $D_r$ 以前的全图，求和仅限不碰 $D_r$ 的路，正如[任意共同观测集 (1)](../../../ising-to-o-n/work/continuity/predict-ward.md#一任意共同的观测集)。在每条路的剩余图中，实源变成 $w d_x h_x$，$0\le d_x\le1$ 是相应削弱。这个实指数相对削弱后零场的期望至多 $C'$，只须同一 Wick 估计，增边至全格临界即可。故求和至多 $C'G_{b_R}(y-x)$。无条件的 $|E[s_y e^V]|$ 本身用相同的空记录或直接用 Wick 作一次配对，给 (7) 右端。两者相加即为 (7)，有限图送自由耗尽即可。这里没有对任意角条件下的协方差逐角使用无场比较。

沿 $y=(N,z)$ 整层求和，除以 $\sqrt{H_{2N}}$。对窗内每个 $x$，
$$
                    H_{N-x_t}/\sqrt{H_{2N}}\to e^{m x_t}\sqrt a ,
$$
指数一致有界。再除以 $\|W_r\|_2\ge 2r+1$，便得 (6)。

## 在中间尺度读出不可见点

令 $\lambda_R=\sqrt{a}/(R v_R)\to0$，选 $r=\lceil R\lambda_R^{1/4}\rceil$，故 $s\asymp\lambda_R^{1/4}$。这里 $a\ge1,\ v_R\le C$ 确保取整不影响。先固定 $p>1$ 充分靠近一。在 (3) 下用[小片退回临界 (1)–(2)](retreat.md)，取该页的 $n=u$ 和 $A=u^p F/U$。于是
$$
               r\ll n\ll R,\qquad
               u^p/U\le C s^{-1}\log(e/s),
$$
并有 $t_n^{b_R}(A)\to1$，$\mathcal N_{\lfloor hn\rfloor}^{b_R}(A)$ 的上极限至多 $C h^{-p}$。若无 (3)，只在 $b_R$ 取最大值，取精确最大，直接使用该页[统一的归一化](retreat.md#统一的归一化)中关于本温度的证明即可，此时普通二阶范数本来为一，完全不用热比较。

由 $v_R\lesssim v_n$ 的[滑动红外比较](../../../ising-to-o-n/work/infrared/scale.md)和 (6)，
$$
                 |E_{b_R}[A e^V]|
                         \le C'\lambda_R s^{-2}\log(e/s)\to0 .
$$
对固定有限组互离的光滑磁窗以任意复系数相加，$E_{b_R}[A e^V]$ 构成局部有界整函数族。具体在 $A$ 处用固定小比例 $n$ 的一阶预测，切四倍盒后外部指数用普通 Wick 任意实指数矩上盖，切口只付固定常数。实参数的消失因而传至所有磁窗矩。由[分离解析图](../../../ising-to-o-n/work/ward/flux/chart.md#整组平移的解析延拓)，点值无穷范数虽不一致，分离核仍有局部一致的解析子列，用前述预测及磁点的正壁上盖即可控制每个空隙中的反射平方。由磁窗读数唯一确定，互离磁点词的配对全部趋于零。若有 (3)，[分离磁点的温度比较](retreat.md#将平面测试改成分离磁点)和同页 (2) 把三项结论都传给 $\beta_\chi$。

最后令 $p\downarrow1$。每个固定 $p$ 在二进 $h$ 的预测上界有不依赖 $p$ 的常数，见[两次单镜比较](retreat.md#统一的归一化)。作缓慢对角列，保留两份反射范数、依次更多二进半径和任意多个互离紧集上的收敛。二进半径之间用壳预测的固定倍率比较，得 (2)。从临界的 $A_n$ 减去空间立方群平均，差在空间立方群无不变分量。且原片读数在经过时间零的反射下不变，所以行列式符号表示本来也为零。各向小镜面由预测上界给 $O(h^{-1})$，由[镜奇传播的第一级](../../../ising-to-o-n/work/ward/gap-parity.md#定理)在单位镜面至多 $C h^{3/2-1}$，令 $h\downarrow0$ 即消失。群平均自身保留 (2) 的其它项。

此处所得一次上界是原格壳预测的次数，尚未宣称有一份伸缩本征值为一的新初级，也没有证明所需的临界不可见点排除。
