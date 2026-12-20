# 弱梯度淬火场选取随机纯态

## 结论

取[两种环境平均](channel.md)的 $Q,Q^*,P,\bar P,\gamma,\nu_\eta$，其中 $r=\sigma^2$，淬火条件自旋律 $\nu_\eta$ 的实际逆温度为 $\alpha+r$，场为 $h+\sqrt r\,\nabla^*\eta$。沿任意序列
$$
 L\to\infty,\qquad \alpha\to\beta>0,\qquad h\to0,\qquad
                  r\downarrow0,\qquad Lr\to\infty                  \tag{1}
$$
取偶周期格，$h$ 可以是向量。以下为研究推导，尚待复核。

**定理。** 有
$$
 \boxed{\quad
       \frac{D(Q\Vert Q^*)}{r^2 V}\longrightarrow a_\beta/4,\qquad
       \frac{D(\bar P\Vert P)}{r^2 V}\longrightarrow0 .
 \quad}                                                             \tag{2}
$$
其中 $a_\beta$ 是纯模型任一平移遍历态的梯度协方差平方和，$V=L^3$。此外，作为随机概率的 $\nu_\eta$ 的每个局部分布聚点都几乎必然是 $\beta$ 的**单个**平移不变纯态。特别
$$
 \boxed{\qquad
           \mathbb E_\gamma|\nu_\eta(s_0)|^2\longrightarrow m_*(\beta)^2 .
 \qquad}                                                            \tag{3}
$$
当 $h=0$ 时极限律唯一。若 $m_*(\beta)>0$，它是先均匀抽取方向 $e$，再取有此磁化方向的纯态 $\pi_e$。当 $m_*(\beta)=0$ 时极限是唯一平移不变零场态。

这与[淬火平均的磁化为零](quenched.md)相容。(3) 先固定每份环境取热均值，再求模平方，最后才对环境平均。(1) 也允许先对每个非零噪声取任意偶周期热力学聚点，再送噪声趋零，这可在随机概率律的弱拓扑上作对角逼近。这里没有断言固定正噪声时条件 Gibbs 态唯一。

## 一　熵与两个不同窗口的自旋平均

记 $d_L=D(\bar P\Vert P)/V$。由熵在取边缘后不增及[四阶上界](channel.md#约定与目标)，$d_L=O(r^2)$。取 $1\le l\le R\le L/10$，记
$$
         S_l(x)=|Q_l|^{-1}\sum_{y\in x+Q_l}s_y.
$$
对全部 $|x|_\infty\le R$ 有
$$
       \boxed{\quad
       \bar P|S_l(x)-S_l(0)|^2\le C_\beta(l^{-1}+R^2 d_L).
       \quad}                                                       \tag{4}
$$
为证明，令 $T$ 是把自旋场送到 $S_l(\cdot+x)-S_l(\cdot)$ 的线性算子，$D$ 是计数内积下的正格点 Laplace，逆算子去掉常数模。由[周期高斯支配](weak.md#二含均匀场的周期高斯支配)，$Ts$ 在纯先验 $P$ 下的指数矩由协方差 $C=\alpha^{-1}T D^{-1}T^*$ 的高斯控制。这里对一般零和测试 $v$ 用边流 $\nabla D^{-1}v$ 即可。由 Fourier 表示
$$
                   \|C\|_{\rm op}\le C_\beta R^2,\qquad
                   V^{-1}\operatorname{Tr} C\le C_\beta/l.
$$
第一式由 $|e^{\mathrm i p\cdot x}-1|\le C R |p|$。第二式在 $0<|p|\le1/l$ 用格点平方倒数求和，其余频率用 $C l^2$ 乘盒平均乘子的平方和，归一化后由 Parseval 至多 $C l^2/|Q_l|$。以独立标准高斯 $z$ 表示 $e^{b|Ts|^2}$ 为 $e^{\sqrt{2b} z\cdot Ts}$ 的平均，取 $b=c_\beta/R^2$ 使 $2b\|C\|\le1/2$。故
$$
 \log P e^{b|Ts|^2}\le-\tfrac12\log\det(I-2bC)\le 2b\operatorname{Tr} C .
$$
对 $\bar P$ 用相对熵试验并按平移不变性除以 $bV$ 得 (4)。

沿固定分布收敛子列，记随机极限为 $\lambda$。由[混合分解 (5)](channel.md#一精确的熵及局部极限)，
$$
                     \lambda=\int\pi_e\,d\theta_\lambda(e).
$$
若无磁化，$\lambda$ 已经确定。对任意固定连续局部读数 $F$，以 $f(v)$ 表示磁化向量为 $v$ 的纯态中的 $F$ 平均，在磁化向量球面外取任意有界连续延拓。这样的延拓存在，因态由方向旋转得到，例如 $m_*>0$ 时对 $v\ne0$ 取其方向的值再乘 $\min(|v|/m_*,1)$，在零点置零。若 $m_*=0$ 则取常数。置 $F_l=|Q_l|^{-1}\sum_{x\in Q_l} F\circ\tau_x$。遍历定理及局部收敛给
$$
        \lim_{l\to\infty}\lim_{(1)}
                       \bar P|F_l-f(S_l(0))|^2=0                      \tag{5}
$$
其中内层极限沿所取的子列。

假设 $R\to\infty,\ R\le L/10,\ R^2 d_L\to0$。则
$$
      \lim_{l\to\infty}\limsup_{(1)}
                       \bar P|F_R-f(S_l(0))|^2=0 .                   \tag{6}
$$
事实上先把 $F_R$ 中各点的 $F$ 换成以该点为中心的 $F_l$，边界误差为 $O_F(l/R)$。由平移平均和 Jensen，用 (5) 替换各个 $F_l$，再由 (4) 和 $f$ 一致连续把各个 $S_l(x)$ 换成 $S_l(0)$。这里先固定 $l$，不对 (5) 的收敛速度作要求。

还将用到相应的条件均值比较，
$$
 \lim_{l\to\infty}\limsup_{(1)}\sup_{|x|_\infty\le R}
   \mathbb E_\gamma
      |\nu_\eta(F\circ\tau_x)-\nu_\eta(f(S_l(0)))|^2=0 .             \tag{7}
$$
先把最后一个 $S_l(0)$ 换成 $S_l(x)$，误差同样由 (4) 控制。此时平方均值与 $x$ 无关，按随机概率的局部收敛趋于
$\mathbb E|\lambda F-\lambda(f(S_l(0)))|^2$。由每个纯分量中的遍历定理，这是随 $l\to\infty$ 消失的量。(7) 不要求 $\lambda$ 此时已是单个纯态。

## 二　二阶环境多项式辨认全部梯度协方差

令 $F=G_i G_j$，$i,j$ 是任意两个固定实边标号。取 $R=\lfloor r^{-5/6}\rfloor$，则 $R^2 d_L\to0$，$R/L\to0$。令
$$
      H_R=|Q_R|^{-1}\sum_{x\in Q_R}
                       (\eta_{i+x}\eta_{j+x}-\delta_{ij}).
$$
固定标号后 $\mathbb E_\gamma H_R^2=O(R^{-3})$，因为每项只与有限项使用共同高斯。对 $\mathbb E_\gamma H_R\nu_\eta F_R$ 分部积分两次，得到
$$
     \mathbb E_\gamma H_R\nu_\eta F_R
        =r\,|Q_R|^{-1}\sum_{x\in Q_R}
              \mathbb E_\gamma\kappa_{\nu_\eta}(F_R,G_{i+x},G_{j+x}).
$$
三阶累积量等于 $\operatorname{Cov}(F_R,G_{i+x}G_{j+x})$ 减去两项，每项含一枚条件梯度均值。由[均方估计 (4)](weak.md#一第三阶的局部观测)，后两项平均后为 $O(\sqrt r)$。故
$$
   \mathbb E_\gamma\operatorname{Var}_{\nu_\eta} F_R
             \le C_{i,j}\left(\sqrt r+\frac1{rR^{3/2}}\right)\to0 .  \tag{8}
$$
结合 (6) 可知 $\lim_l\mathbb E\operatorname{Var}_{\lambda} f(S_l(0))=0$。确实先以 (6) 和 (8) 控制该读数在 $\nu_\eta$ 下的平均条件方差，再固定 $l$ 传局部极限并送 $l\to\infty$。由纯分量中的遍历定理，最后的量恰是
$$
                     \mathbb E\operatorname{Var}_{\theta_\lambda}
                                      [K_e(i,j)]=0 .                 \tag{9}
$$
对可数多个 $i,j$ 同时成立。这里 $K_e$ 为[梯度核](channel.md#约定与目标)。故同一随机极限 $\lambda$ 的几乎所有纯分量有相同的完整梯度协方差矩阵。特别
$$
       \sum_{i:\,{\rm 起点}=0}\sum_j
                 \mathbb E[\lambda(G_iG_j)^2]=a_\beta .
$$

## 三　全部四阶熵由给定自旋后的噪声承担

给定一个固定作用半径 $b$，取对称矩阵
$$
 B_{ij}(s)=\mathbf1_{\{|\operatorname{起点}(i)-\operatorname{起点}(j)|_\infty\le b\}}
           |Q_l|^{-1}\sum_{x\in Q_l}G_{i+x}G_{j+x}.
$$
用最短周期距离。$B$ 的算子范数至多 $C_b$，由绝对行和即得。给定 $s$，在 $Q^*$ 中
$W=\eta-\sqrt r\,G(s)$ 是标准高斯。对条件相对熵用测试
$$
                   T=\tfrac r2\left[\operatorname{Tr}B-W^{\mathsf T}B W\right].
$$
当 $r C_b<1/2$ 时，给定 $s$ 的对数指数矩为
$$
       \tfrac r2\operatorname{Tr}B-\tfrac12\log\det(I+rB)
              =\tfrac{r^2}4\operatorname{Tr}B^2+O_b(r^3 V).
$$
另一方面，给定任意不显含 $\eta$ 的有界自旋读数 $D$，有精确等式
$$
 \mathbb E_Q[D(s)(W_i W_j-\delta_{ij})]
   =-r\,\mathbb E_\gamma\big[(\nu_\eta D)
                   (\nu_\eta(G_iG_j)-2(\nu_\eta G_i)(\nu_\eta G_j))\big].
                                                                         \tag{10}
$$
为见此，在 $W_i W_j$ 中将 $\eta_i\eta_j-\delta_{ij}$ 一项作两次分部积分，给 $r\kappa(D,G_i,G_j)$。两个交叉项给 $-r\operatorname{Cov}(DG_i,G_j)$ 与 $-r\operatorname{Cov}(DG_j,G_i)$，最后一项为 $r\nu_\eta(DG_iG_j)$。展开并相加即得 (10)。

设 $D_{\rm cond}$ 为 $Q$ 相对 $Q^*$ 给定自旋后两种环境律的相对熵对 $\bar P$ 的平均。将 $D=B_{ij}$ 代入 (10)，并用 (4) 所引用的弱场梯度均值估计，得到
$$
 \frac{D_{\rm cond}}{r^2 V}
 \ge \frac1{2V}\sum_{ij}\mathbb E_\gamma[(\nu_\eta B_{ij})\nu_\eta(G_iG_j)]
       -\frac1{4V}\bar P(\operatorname{Tr}B^2)-O_b(\sqrt r).
$$
固定 $b,l$ 送 (1)，按平移不变性只保留 $i$ 起点为零的有限和。第一项由 $\lambda$ 的平移不变性趋于 $\frac12\sum\mathbb E[\lambda(G_iG_j)^2]$，只求 $b$ 以内的 $j$。第二项的正值部分在随后 $l\to\infty$ 时趋于 $\frac14\sum\mathbb E\int K_e(i,j)^2d\theta_\lambda(e)$，同样截到 $b$。由 (9)，这两个和去掉系数后相同。再送 $b\to\infty$ 得
$$
              \liminf D_{\rm cond}/(r^2V)\ge a_\beta/4 .
$$
因为 $D(Q\Vert Q^*)=D(\bar P\Vert P)+D_{\rm cond}$，配合[四阶上界 (2)](channel.md#约定与目标)即得 (2) 的两条结论。

## 四　超过 $r^{-1}$ 后辨认磁化向量

由 (2) 现在可取整数 $R$ 满足
$$
                   Rr\to\infty,\quad R/L\to0,\quad R^2 d_L\to0.
$$
例如 $R$ 取 $r^{-1}$ 乘 $(rL)^{1/2}$ 与 $(r^2/d_L)^{1/4}$ 中的较小者再下取整，零分母视为无穷。对任意固定 $i,j,k$ 令 $F=G_iG_jG_k$。用[三次 Hermite 多项式](weak.md#一第三阶的局部观测)的 $Q_R$ 平移平均替代 (8) 证明中的 $H_R$。同样二阶范数为 $O(R^{-3/2})$，对 $\nu_\eta F_R$ 分部积分三次，给出
$$
  \left||Q_R|^{-1}\sum_{x\in Q_R}
      \mathbb E_\gamma \kappa_{\nu_\eta}(F_R,G_{i+x},G_{j+x},G_{k+x})\right|
                   \le C_{i,j,k}(rR)^{-3/2}\to0 .                   \tag{11}
$$
展开四阶累积量，保留 $\operatorname{Cov}(F_R,G_{i+x}G_{j+x}G_{k+x})$。含有单独条件梯度均值的项均可按 $O(\sqrt r)$ 舍去。还须控制三种形如
$$
       |Q_R|^{-1}\sum_{x\in Q_R}
       \mathbb E_\gamma\big[\nu_\eta(G_{i+x}G_{j+x})
                          \operatorname{Cov}_{\nu_\eta}(F_R,G_{k+x})\big]
$$
的项。对二次读数用 (7)，以 $\nu_\eta f(S_l(0))$ 替换第一因子，先送 (1) 再送 $l\to\infty$ 的误差为零。替换后第一因子不依赖 $x$，而 $|Q_R|^{-1}\sum_{x\in Q_R}G_{k+x}$ 逐构形由望远镜至多 $C/R$。故此项也趋零。于是 (11) 给
$$
                      \mathbb E_\gamma\operatorname{Var}_{\nu_\eta}F_R\to0.
$$
与上节辨认二次读数相同，用 (6) 得到 $\theta_\lambda$ 下每个固定三次梯度矩 $\pi_e(G_iG_jG_k)$ 的方差都为零。

当 $m_*(\beta)>0$，取[三次读数 $T^{(l)}$](weak.md#三从第三矩提取零噪声态的磁化)，只需那里的一个固定有限 $l$。它由有限个三次梯度词线性组成，每个分量在 $\pi_e$ 下的平均恰为 $c_l m_* e$ 的对应分量，$c_l>0$ 与 $e$ 无关。因此 $\theta_\lambda$ 下的 $e$ 几乎必为常向量。这就排除了同一 $\lambda$ 内部还有多个方向的混合，证明定理及 (3)。$h=0$ 时随机极限律有全部内部正交对称，故该方向均匀。

证明中两次使用块平均的尺度不同。只凭 $d_L=O(r^2)$ 能处理二次读数，但不能同时满足三次分部积分所需的 $Rr\to\infty$ 和 (4) 所需的 $R^2d_L\to0$。这正是第三节必须保留四阶熵系数的原因。
