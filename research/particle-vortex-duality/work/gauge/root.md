# 单位荷活度的零点分布与平台门槛

**研究定理，推导待复核。** 使用[一张固定端表的活度](fugacity.md#一份固定的整函数)及同一连续单侧真空。实间隔 $L\to\infty$。$Z_L(0)=1$，$a_1(L)=S_1(L)/(e^\lambda-1)$，$S_1$ 为单位二点。令 $\zeta$ 遍历 $Z_L$ 的全部复零点，按重数计，$r_L$ 为最小模。它们是选取正反点对的**活度**零点，区别于[实质量改权的零点](zero.md)。

## 一份整函数的两个速率

有
$$
 \boxed{\begin{aligned}
      \lim_{L\to\infty}L^{-1}\log r_L &= h_*,\\
      \lim_{L\to\infty}\frac1L\#\{\zeta:\log|\zeta|\le uL\}
                   &=\frac{(u-h_*)_+}{\lambda}\quad(u\in\mathbb R),\\
      \lim_{L\to\infty}\frac1L\log
           \frac{\sum_\zeta |\zeta|^{-1}}{|\sum_\zeta \zeta^{-1}|}
                   &=m_1-h_* .
 \end{aligned}}                                                       \tag{1}
$$
特别 $h_*=0<m_1$ 将强迫倒数根的向量和比总长度小一个严格的指数。分子和分母皆在同一 $L$ 上读全部根。若要由这条路证明 $m_1>0\Rightarrow h_*>0$，足够在最小模次指数的情形排除指数抵消。

**证明。** 置 $h=h_*(t)$，$\mathcal N_L(r)=\#\{\zeta:|\zeta|\le r\}$。由[系数上界及 (4)](fugacity.md#一份固定的整函数)得绝对常量 $c>0$ 与 $C$，可依赖固定模型和权重，使
$$
          r_L\ge c e^{hL},\qquad
          \mathcal N_L(r)\le C\big(1+\log^+(r e^{-hL})\big).
$$
第一式在给定圆盘用 $|Z_L-1|<1$。第二式将 Jensen 公式用在 $r e^s$，$s=1+\log^+(r e^{-hL})$，利用 $s\mathcal N_L(r)\le\log Z_L(re^s)$。根数界使 $\sum|\zeta|^{-1}\le C'e^{-hL}$。零阶整函数的因子分解给 $Z_L(z)=\prod_\zeta(1-z/\zeta)$，且因它有全部正系数，必有无穷多个根。也可直接在 $|z|<R$ 内用圆盘 Green 公式。境界上的 $\log|Z_L|$ 正部平均至多 $O_L(1+\log^2 R)$，负部平均不超过正部；对固定 $z$ 与零的 Poisson 核差为 $O_z(1/R)$。每个圆盘内根的镜像项减去在零的值只付 $O_z(1/R)$，先避开过根半径再送 $R\to\infty$ 即得同一模长乘积，归一在零还原函数。

写
$$
                J_L(r)=\sum_\zeta\log^+(r/|\zeta|).
$$
一方面 Jensen 和系数非负给 $J_L(r)\le\log Z_L(r)$。另一方面由乘积，
$$
   0\le\log Z_L(r)-J_L(r)
      \le\sum_\zeta \min(r/|\zeta|,|\zeta|/r)
      \le C'(1+\log^+(r e^{-hL})).
$$
最后对盘内用计数，对盘外按二进环求和。故对任意固定 $u$，由[正活度公式 (2)](fugacity.md#一份固定的整函数)，
$$
             L^{-2}J_L(e^{uL})\to\frac{(u-h)_+^2}{2\lambda}.
$$
左右割线夹住右导数即得 (1) 第二行，特别任一 $u>h$ 最终有根在盘内，得到第一行。于是总长度上界和最小模下界夹出 $L^{-1}\log\sum|\zeta|^{-1}\to-h$。而 $-\sum\zeta^{-1}=a_1(L)$，故最后一行也成立。

## 有限张点表的角度

仅在一枚固定 $k$ 上，取
$$
          P_{k,L}(z)=
             \sum_{I\subset\{1,\ldots,k\}} S_I(L)
                                     \prod_{j\in I}(w_j z),
                       \qquad w_j>0
$$
其中位置互异，权及位置均固定，不要求来自上一节的几何序列。令 $r_j=m_j/j$，取使 $r_k<\min_{1\le j<k}r_j$ 的任意 $k$，约定 $k=1$ 也取。置
$$
          R_{k,L}=
              \left(S_{\{1,\ldots,k\}}(L)\prod_{j=1}^k w_j
                   \right)^{-1/k}.
$$
则
$$
       \frac1L\log R_{k,L}\to r_k,\qquad
       P_{k,L}(R_{k,L}z)=1+z^k+O(e^{-c_k L})
                                                                        \tag{2}
$$
在每个固定紧集上成立。这里 $c_k>0$ 可以取小于所有 $m_j-jr_k$ 的正数，$1\le j<k$。因为相应有限个系数的指数率由[逐表可见性](../current/visible.md#点词与谱底)给出。故全部 $k$ 个根分别是
$$
          R_{k,L}
           \left(e^{(2a+1)\pi i/k}+O(e^{-c_kL})\right),
                           \qquad a=0,\ldots,k-1 ,
$$
误差也可由各简单根小圆的 Rouché 定理直接得到。$k=2$ 时一对根的实部为负，但角度趋近 $\pm\pi/2$，不应由开右半平面无根排除。

因此只要有[弱电荷段严格结合](../mass/binding.md#结论)即有某个有限 $k\ge2$ 的复根实验，全部根最终都不在负实轴上。在这个模型族中不能一般要求每份单位荷端点配分都只有负实活度根。

## 零源端的扇形检验

取给定的 $v>0$ 和 $0<\alpha<\pi$。若对每个固定 $k$ 有一组固定互异位置、正权，使一切充分大 $L$ 上
$$
       P_{k,L}(z)\ne0
           \qquad(0<|z|<e^{vL},\ |\arg z|<\alpha),                  \tag{3}
$$
则
$$
   \boxed{\qquad
    h_*<v\quad\Longrightarrow\quad
                   h_*=\min_{1\le j\le\lfloor\pi/\alpha\rfloor}
                                     \frac{m_j}{j}.
       \qquad}                                                       \tag{4}
$$
事实上若有严格新低的 $k>\pi/\alpha$ 且 $r_k<v$，由 (2) 已经违反 (3)。若 $h_*<v$ 而前 $\lfloor\pi/\alpha\rfloor$ 项未达到下确界，则一定有这样的 $k$，矛盾。无需对不同 $k$ 统一选 $L$ 的门槛。这个检验仅限零源附近的指数尺度，允许较大模的任意零点。

特别当 $\alpha>\pi/2$ 时，(3) 使 $h_*\ge\min(v,m_1)$；任意 $\alpha>0$ 都足以在 $h_*=0$ 时强制一个有限的零隙荷。若恰好 $h_*=0$ 且全部非零荷都有隙，则有 $k\to\infty$ 的一列有限表，其根的最小辐角趋于零，同时根模的指数率趋于零。若最小零隙荷为 $l\ge2$，则 $k=l$ 已给出次指数模、角度趋于 $\pi/l$ 的根。全部这些是从真实点谱得到的必要现象。本页未证明 (3) 在有疑问的质量处成立。
