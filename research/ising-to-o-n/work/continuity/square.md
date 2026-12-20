# 单色终点概率的全格平方和

在[局部终点概率](road.md)的同一假设和记号下，存在 $C<\infty,\gamma>0$ 使
$$
       \boxed{\qquad
             \sum_{i\in\mathbb Z^3}\mu(v_i u_i^2)
                      \le C R^3\delta^{1+\gamma}
                       \qquad (0<\delta=hR^2\le1).
              \qquad}                                                \tag{1}
$$
这里是同一个终点概率的平方。它与[两种颜色相乘](scalar-variance/visit.md)的量不同。证明使用每份角度环境中的可逆**终点核**。途中角度的运动仍按原来的单向演化处理。

## 每份环境中的总量

写 $x_i=a_iM_i$，$y_i=b_i N_i$，$v_i=M_iN_i$，$u_i=M_i[\ell f]/M_i$，$f=\mathbf1_{Q_R}$。由[终点核的对称性](scalar-variance/transport.md#一带终点标签的-ising-符号)，逐环境有
$$
              \sum_i x_i u_i=\ell\sum_{j\in Q_R}\sum_i K^1_{ij}
                        =\sum_{j\in Q_R}x_j\le C R^3 .              \tag{2}
$$
在固定 $h>0$ 下，每步停下概率有统一正下界，故行和可以从有限图传到全格。另由[平均核与单点角速度](scalar-variance/transport.md#四单点输运的平均速度)，
$$
        \mu(v_i u_i)\le C\mu(x_i u_i),\qquad
        \mu(x_i u_i)=\ell\sum_{j\in Q_R} K_h(i-j).
$$
[任意阶位移矩](displacement.md)因而给每个固定 $p>0$
$$
       \sum_i (1+\sqrt h\,|i|)^p\mu\big((x_i+v_i)u_i\big)
                                      \le C_p R^3 .                \tag{3}
$$
用到了 $\sqrt h R\le1$。以下只需考虑充分小 $\delta$。

记 $\mathcal E$ 为该文 [空间能量 (4)](road.md#一全格参数与能量)，$\theta>0$ 为其中 (7) 的指数。除了 $\mu\mathcal E(u)\le C R\delta^{1+\theta}$，对每个 $0<b\le1$ 还有
$$
          \mu\mathcal E(u\wedge b)
                    \le C R\delta\min(\delta^\theta,b).             \tag{4}
$$
事实上第一项由截断收缩。先在有限图上取凸函数 $\Psi(t)=\int_0^t(w\wedge b)\,dw$，$t\ge0$。对[互伴随算子](scalar-variance/adjoint.md)有
$$
 \Psi'(u_i)(Bu)_i-(B\Psi(u))_i
    \ge\tfrac12\sum_j A_{ij}|(u_i\wedge b)-(u_j\wedge b)|^2 ,
$$
因为导数项相消，跳动项是凸函数减去切线且 $\Psi'$ 一阶 Lipschitz，吸收项非负。求和取期望，由 $B'1=q'\ge0$ 及 $Bu=qf$，上界为 $C b h R^3$。取有限图极限即得。

## 保留集合上的层集估计

取[保留集合与代表点](road.md#三保留集合上的空间能量) $\mathscr G,\pi$，用 $\pi(i)$ 表示 $i$ 的代表点。对格边 $e$ 取该页 (11) 的代价 $D_e$。在 $\mathscr G$ 上 $x_i,y_i\ge\lambda$，$\lambda>0$ 是固定常数。记
$$
    S_b=\{i\in\mathscr G:u_i>b\},\qquad
    W_i=\sum_{x:\pi(x)=i}\sum_{e\ni x}D_e^{3/2}.
$$
由 (2) 有 $|S_b|\le C R^3/b$。$W_i$ 有一致的全部正矩。确实任一代表点的原像至多附带其六个邻点所在的填满块，直径有拉伸指数尾；与 $D_e$ 的矩界合并，沿可能的原位置求和即可。例如在每个原位置用两倍阶矩及其属于原像的概率的平方根，再用 Minkowski。

对任一整数 $p\ge1$，由确定性基数上界，
$$
 \begin{aligned}
  \mu\left[\left(\frac b{R^3}\sum_{S_b}W_i\right)^p\right]
    &\le C_p\,\frac b{R^3}\sum_i
                   \mu(W_i^p\mathbf1_{\{i\in S_b\}})\\
    &\le C'_p\,\frac b{R^3}\sum_i
                   \left(\frac{\mu(x_i u_i)}{\lambda b}\right)^{1/2}
       \le C''_p\,\delta^{-3/4}.
 \end{aligned}                                                       \tag{5}
$$
末步用 (3) 与 $\sum_i(1+\sqrt h |i|)^{-4}\le C h^{-3/2}$。因此对任意固定 $\epsilon>0$，事件
$$
                  \sum_{S_b}W_i>\delta^{-\epsilon}R^3/b
$$
的概率至多 $C_\epsilon\delta^3$，对 $b$ 一致。无需不同 $b$ 使用同一个好事件。

在补事件上，对有限支撑函数
$\varphi_i=(u_{\pi(i)}-b)_+\wedge b$ 用三维格点 Sobolev 不等式（$6/5$ 到 $2$），再用 (11) 的逐路径估计，
$$
 \begin{aligned}
   b^2 |S_{2b}|
    &\le \|\varphi\|_2^2
       \le C \left(\sum_e|\nabla_e\varphi|^{6/5}\right)^{5/3}\\
    &\le C\,\mathcal E(u\wedge(2b))
                    \left(\delta^{-\epsilon}R^3/b\right)^{2/3}.
 \end{aligned}
$$
这是因为每条有非零梯度的格边都有一个端点的代表在 $S_b$。例外事件上用 (2)。因此对 $b\le1/2$，
$$
       b^2 \mu |S_{2b}|\le
       C R^3\left[
          \delta^{1-2\epsilon/3} b^{-2/3}\min(\delta^\theta,b)
                 +C_\epsilon b\delta^3\right].
$$
取 $\epsilon=\theta/8$，对 $b=2^{-j},j\ge2$ 求和，第一项在 $b\asymp\delta^\theta$ 两侧都是几何级数。得到
$$
               \mu\sum_{\mathscr G}u_i^2
                        \le C R^3\delta^{1+\theta/4}.              \tag{6}
$$

## 走到保留集合

由 (3) 取足够大的固定 $p$，可先略去 $|i|>R\delta^{-2}$ 的起点，代价至多 $C R^3\delta^2$。对其余起点用[角度路径和到达规则](road.md#五到达保留集合)，仍取
$d=\lceil K\log^4(2/\delta)\rceil,\ T=2(2d+1)^3$。不需要 $d\le R$。跳入保留集合的代价至多为 (6) 乘 $C T$。走出距离 $d$ 尚未进入保留集合的代价至多
$$
             C R^3\delta^{-6}(2d+1)^3 T e^{-c d^{1/4}}
                  \le C R^3\delta^2 ,
$$
取足够大的 $K$ 即可。

剩下的吸收费用不能直接取全部吸收质量。按该页第四节的规则运动并将吸收后的值置零。在未停止的位置，$u_i^2$ 沿运动的瞬时平均变化率为
$$
  \partial_{t_i}u_i^2+\sum_j\frac{A_{ij}}{v_i}(u_j^2-u_i^2)
                           -\frac{q_i}{v_i}u_i^2
                  =-\frac{(B u^2)_i}{v_i}
                  \ge -2\,\frac{q_i f_i u_i}{v_i}.
$$
这里 $B$ 用[终点的互伴随式](scalar-variance/adjoint.md)，$B u^2$ 按函数平方后作用。故初值平方不超过前两类到达值的平方期望再加
$2 q_i f_i u_i/v_i$ 在停止前的累计时间积分的期望。也可直接在一次移动中，将存活概率乘 $u_i^2$ 求导，加入各个跳入值后对这一段角积分，再对至多 $k$ 次跳动迭代并令 $k$ 增大。末角的存活概率为零，未停路径质量趋零，用不到跳速的一致上界。

撤掉折扣后，停留测度在每点至多 $eT v_i\mu$。因此总积分至多
$$
          2 e T\sum_{Q_R}\mu(q_i u_i)
             \le C T h R^3\delta^\theta
             \le C T R^3\delta^{1+\theta}.
$$
这对 $R=1$ 也适用。合并后得 (1)，可取 $\gamma=\theta/8$。这个证明不使用有序态的严格零场振幅等式。
