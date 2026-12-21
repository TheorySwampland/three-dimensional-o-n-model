# 密度趋零时的共同电荷方向

取[大窗方向](charge-order.md)的模型、转移和荷生成元，$N\ge4$，至少两个内部平面，横截面为二进周期正方形，$A=L^2$。令 $0<\mu=\mu_L\downarrow0$，取 $q\ge1$ 为有限截面上的任一最优荷，
$$
       g_L(\mu)=\mu x-E_q/A,\qquad x=q/A .
$$
由[单步能量界](density-energy.md#一扇区和横截面的拼接)，$x\le C_\beta\mu$。令 $l$ 为二的幂，$2l\le L$，设
$$
 \begin{aligned}
        M&=l^2\mu x\longrightarrow\infty,\\
        \lim_{\delta\downarrow0}\limsup_{L\to\infty}
         \frac{g_L((1+\delta)\mu)+g_L((1-\delta)\mu)-2g_L(\mu)}
                                       {\delta\mu x}&=0 .
 \end{aligned}                                                        \tag{1}
$$
极限可只沿指定列。第二条是凸函数在该列上两侧割线之差的要求。以下为研究证明，待复核。

## 结论

对任意边长 $l$ 的格点正方形 $D$，取表 $f_D$，在宽度
$r=\lceil l M^{-1/4}\rceil$ 的边条外为一，在最外一圈为零，边条上取距离除以 $r$ 再截于一。不同窗可各自选择满足 (1) 的 $l$。令 $q_i\ge0,\ \sum_i q_i=q,\ q_i/q\to p_i$。在这组荷的单位首态 $\psi_{\mathbf q}$ 上，对任意有限组固定 Hermite 矩阵 $H_j$，
$$
 \boxed{\quad
  \left\langle\psi_{\mathbf q},
     \prod_j \exp\!\left(\mathrm i\,
                       \frac{J_{f_{D_j}}(H_j)}{x |D_j|}\right)
                                      \psi_{\mathbf q}\right\rangle
   \longrightarrow
        \mathbb E_\theta\exp\!\left(\mathrm i\sum_j w^*H_jw\right),
       \qquad w_a=\sqrt{p_a}e^{\mathrm i\theta_a}.
 \quad}                                                              \tag{2}
$$
这里 $J_f$ 表示把各点生成元按 $f$ 加权求和，$\theta_a$ 是共同的一组独立均匀相位。仍允许在相邻因子之间插入任意非负整数幂 $(K/\lambda_q)^{n_j}$。不需要给 $q$ 态先取热力学极限。窗的位置可任意，边条宽度为 $o(l)$；这里保留边条，未换成整个正方形的示性函数。

在 $\beta_{\rm ord}$ 或 $\beta_*$，若每个方差规范自旋场极限都满足四点 Wick 公式，则必有一列这样的荷和化学势，使
$$
           \mu\asymp L^{-1/3},\qquad
           L^{4/3}=o(q),\qquad q\le C_\beta L^{5/3} .               \tag{3}
$$
特别，(2) 中所有窗可取 $l\asymp\sqrt L$。这给出一个由零场 Wick 反设产生的稀疏定荷序列。它没有在零荷真空中产生方向序。

## 一　连续过渡的窗

取第一平面荷 $q$ 的首态 $\psi$，记 $Z_D=Q_1(f_D)-Q_2(f_D)$，各 $Q_a(f_D)$ 只在本块加权。用全截面的同宽方块平铺。对 $0<u_D\le1/2$，$0<b\le1/4$，
$$
  \log\left\langle e^{\sum_D u_D Z_D}\right\rangle_\psi
      \le E_q+
        \sum_D\left\{l^2(1-b)g_L\left(\frac{1+b}{1-b}u_D\right)
                            + C_\beta l/(b^2r)\right\}.             \tag{4}
$$
注意这里的 $Z_D$ 相当于[块荷界 (4)](charge-window-trace.md#一横向块的化学势代价)的两倍。各块参数可以不同。

确实，按该文的时间核与横向反射，逐块铺满后只须估计参数 $u$ 相同、符号交替的偏移。取 $\eta=(1+b)u$。在正号块上用
$$
                 \theta(y)=\arccos
                    \left(\frac{\tanh(u f_D(y))}{\tanh\eta}\right),
$$
负号块用 $\pi-\theta$，在两个复坐标上作角度为 $\theta/2$ 的实旋转。在共轭后的反向双荷偏移 $\eta$ 上作[几何平均](smooth-charge.md#二消去混合平面项)，即得参数恰为 $\pm u f_D$ 的表。取 $\eta$ 略大于 $u$ 保证 $\arccos$ 的实自变量不超过 $1-c b$，所以角度关于 $f_D$ 的导数模至多 $C/\sqrt b$。每块角度差的格边平方和至多 $C l/(b r)$，跨块的角差为零。再用[层内插值 (4)](smooth-charge.md#三过渡的代价)，权重为 $1-b,b$，得到 (4)。连续表值在每个有限截面只产生有限个铺满选项。

## 二　切线给出标量集中

取 $b=M^{-1/4}$。对每个 $0<\delta<1/4$，在块上分别取 $u_D=(1\pm\delta)\mu$。在 (4) 中把 $u_D x l^2$ 从两侧同时减去。因 $x$ 是 $\mu$ 处次梯度，定义
$$
       G_L(v)=\frac{g_L(v\mu)-g_L(\mu)-(v-1)\mu x}{\mu x}
$$
则 $G_L\ge0$，$G_L(1)=0$。由 $E_q=A(\mu x-g_L(\mu))$，每块右侧配平后的压强项除以 $M$ 为
$$
     (1-b)G_L\left(\frac{1+b}{1-b}\frac{u_D}{\mu}\right)
                + b\frac{u_D}{\mu}+ b\frac{E_q}{A\mu x}.
$$
最后两项至多 $3b$，过渡代价除以 $M$ 为 $O_\beta(M^{-1/4})$。对每个固定 $\delta$，充分大时第一项至多 $G_L(1+2\delta)+G_L(1-2\delta)$。

把上述减去确定性项后的左边恢复为指数，在逐样本的所有符号中取最大，以 $2^{A/l^2}$ 项的和放大。随后用 Jensen 及平移不变性，得到
$$
 \frac{\langle Z_D\rangle_\psi}{x l^2}-1+
     \delta\left\langle\left|\frac{Z_D}{x l^2}-1\right|\right\rangle_\psi
         \le G_L(1+2\delta)+G_L(1-2\delta)+C_\beta M^{-1/4}.
$$
第一项减一为 $O(r/l)=o(1)$，因为 $\langle Z_D\rangle_\psi=x\sum f_D$。先送 $L\to\infty$，再由 (1) 送 $\delta\downarrow0$，即得
$$
              \left\langle\left|\frac{Z_D}{x l^2}-1\right|
                                   \right\rangle_\psi\longrightarrow0 . \tag{5}
$$

## 三　转动和所有权空间

记 $T_f=\sum_a Q_a(f)$，$f=f_D$，$V=l^2$。由[大窗估计 (6)](charge-order.md#三把方向读数移到全层)的同一双重交换子，对 $\operatorname{Tr} H^2=1$ 有
$$
       \left\|(J_f(H)-H_{11}T_f)\psi\right\|^2
             \le C_{\beta,N}(x V+\mu^{-1}\mathcal E(f)).
$$
这里使用 $d_{q+1}\ge\mu$，不取固定的密度下界。右边除以 $(xV)^2$ 是 $o(1)$，因为 $xV=M/\mu$、$\mathcal E(f)\le C M^{1/4}$。取 $H=\operatorname{diag}(1,-1,0,\ldots)$，适当归一，即知 (5) 对 $T_f$ 也成立。这一总荷标量读数的律在[总荷首空间](charge-order.md#一总荷空间) $\mathcal V_q$ 上与单位向量无关。

令 $\Pi=\mathbf1_{\{|T_f|\le2xV\}}$。对全层 $f=\mathbf1$，同一估计右端为 $C q$。因此对迹内积正交归一基 $H_b$，二次型
$$
      \sum_b\left\|\Pi\left(
           \frac{J_f(H_b)}{xV}-\frac{T_f}{xV}
                           \frac{J_\Lambda(H_b)}q\right)v\right\|^2
$$
在 $v=\psi$ 趋零，且按全层幺正作用不变，在 $\mathcal V_q$ 的单位球面上恒定。截断外的概率趋零，故 (5) 和强对易性允许将 (2) 的每个因子换成 $\exp(\mathrm i J_\Lambda(H_j)/q)$，在首空间单位球上误差一致趋零。全层转动保持首空间，时间幂在总荷 $q$ 内是压缩，所以可从右向左逐个替换。最后由[对称张量的固定阶约化](charge-order.md#四同一个方向出现在每个窗)得到 (2)。

## 四　从 Wick 反设选取尺度

在[临界超界频率](volume-frequency.md)中取 $L=2^{3i}$，$u=2^{-i}$。按[一次增长的计数 (8)](charge-window-trace.md#四有足够多的可用尺度)取固定充分大的 $D$，可选一列 $i$ 使
$$
   Lg(u)\longrightarrow\infty,\qquad g(4u)\le Dg(u).
$$
事实上门槛可取任意大，坏增长的指标上密度可预先压到 $\sigma/2$ 以下。由有限截面 $|g_L-g|\le C_\beta/L$，$Lg_L(u)\to\infty$ 且 $g_L(4u)\le 2D g_L(u)$ 最终成立。

于是凸函数 $g_L(vu)/g_L(u)$ 在 $[0,4]$ 一致有界，取子列在内部紧集一致趋于凸函数 $G$。它满足 $G(1)=1$ 和 $G(v)\ge v$ 于 $1\le v<4$，后一点由过零的凸性。任选 $v_0\in(1,2)$ 为 $G$ 的可微点，$G'(v_0)\ge1$。取 $\mu=v_0 u$，则每个最优 $q$ 都有
$$
                     \frac{ux}{g_L(u)}\longrightarrow G'(v_0),
$$
因为导数被两侧割线夹住。同样的割线给出 (1) 第二式。于是 $L\mu x\to\infty$，得到 (3)，且 $l=2^{\lfloor3i/2\rfloor}$ 满足第一式。这个应用尚未对实际模型排除共同方向的出现。
