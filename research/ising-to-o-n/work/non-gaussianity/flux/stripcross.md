# 薄层内必有不同横向小盒之间的共同响应

**研究推导，待复核。** 使用[选定的一档幅度](stripband.md)的实验和记号，三维最近邻零场 $N=3,4$，原温度偶周期磁化率端点，$D/\tau\to0,\ \tau\to0$。下面消去同一横向小盒的内部费用。用的是每个薄层结束时那一份共同后验，不再需要未来点的实际振幅值。

## 结论

对每块 $B$，$C^B_{jk}$ 是块末给定全部报告后的振幅协方差。$j,k$ 取遍该块激活的位置，$j',k'$ 为它们的横向两坐标。令
$$
   P^B_{jk}=\sum_{P,i} x_{P i,j}x_{P i,k},\qquad
   \alpha=a-\tfrac12+6\eta,\qquad \alpha'=a-\tfrac12+13\eta .
$$
$P^B$ 是格点空间上的非负 Gram 矩阵，与磁读数 $P$ 区分。则
$$
   \boxed{\quad
        \frac1{nY_t}\sum_B\ \sum_{|j'-k'|_\infty\ge R t^{\alpha'}}
                    \mathbb E[P^B_{jk} C^B_{jk}]
                             \gtrsim_\eta \tau^{-1/2}t^{6\eta}.
        \quad}                                                       \tag{1}
$$
各块时长与 $tR$ 可比，且 $0<\alpha<\alpha'<1$。这是一份远点对的**一次**协方差要求，空间权允许依赖同一份报告。未将后验协方差的平方移到零场。

## 用独立小盒比较尾部

各块按横向边长 $R t^\alpha$ 划分为格柱 $b$，允许任意网格平移。固定一行，仍以块末记录条件化，写
$$
              w=\sum_b w_b,\qquad
      w_b=Y_t^{-1/2}\sum_{j\in b}x_{P i,j}(q_j-\widehat q_j).
$$
只在本节 $b$ 为小盒编号。$w_b$ 是相互正关联的中心化量，因为条件律有振幅 FKG 且 $x\ge0$。在这份条件律内另构造独立的 $w_b^\#\stackrel{\rm law}=w_b$，$w^\#=\sum_b w_b^\#$。对确定门槛 $H\ge0$，及 $\varphi(v)=(|v|-H)_+^2$，有
$$
   \mathbb E_{\rm 末}\varphi(w)
        \le\mathbb E_{\rm 末}\varphi(w^\#)
             +2\sum_{b<c}\operatorname{Cov}_{\rm 末}(w_b,w_c).
                                                                    \tag{2}
$$
每次把一项 $U$ 与后面一批之和 $V$ 拆开，已独立的项先固定为平移。拆开前后差为
$\iint \varphi''(x+y)\operatorname{Cov}(\mathbf1_{U>x},\mathbf1_{V>y})\,dx\,dy$，
其中平移可加进 $\varphi$。这由矩形上两次积分即得，也可先平滑。指示的协方差非负，二阶导数至多二，逐项拆开得到 (2)。

令 $\sigma^2=\mathbb E_{\rm 末}(w^\#)^2$，则 $\sigma^2\le\mathbb E_{\rm 末}w^2$，$\mathcal E_t\sigma^2\le C_\eta$ 由[向量值凸比较](stripvector.md#一份向量值的凸比较)。可在给定块末历史后选
$$
                       H=t^{-1/2+3\eta}(1+\sigma) .
$$
对于固定 $p\ge2$，按[系数的上界](stripband.md#结论)及标量凸比较，再用[薄层矩 (8)](../discovery/slab.md#预定方向的费用)，每一行、每一柱的无条件范数满足
$$
       \|w_b\|_p\lesssim_{p,\eta} t^{-a-\eta}t^\alpha
                                   =t^{-1/2+5\eta}.
$$
确实每柱格点数至多 $C n_t t^{2\alpha}$。中心化仍在后验中，整柱的矩用条件 Jensen 传回原图。

对任意固定偶整数 $p\ge4$，
$$
      \mathbb E_{\rm 末}|w^\#|^p
       \le C_p \left(\sigma^p+\sum_b\mathbb E_{\rm 末}|w_b|^p\right).
$$
例如展开左边，只剩每项至少出现两次的分拆，对各个幂次 $r$ 分别将 $\sum_b\mathbb E_{\rm 末}|w_b|^r$ 在二阶和 $p$ 阶间插值，再用加权算术平均。故
$$
   \mathcal E_t\varphi(w^\#)
      \lesssim_{p,\eta}
       t^{(p-2)(1/2-3\eta)}
          \left(1+t^{-2\alpha}t^{-p(1/2-5\eta)}\right).
$$
这里 $\mathcal E_t$ 也包括独立替身的积分，第一项用 $\sigma^p/(1+\sigma)^{p-2}\le\sigma^2$。可取 $p$ 只依赖 $\eta$ 使上式为 $O_\eta(t^2)$。

## 大值只能由跨盒协方差支付

因 $H$ 在块末已知，
$$
      \mathcal E_t z H=\mathcal E_t m H\lesssim t^{-1/2+3\eta},
                    \qquad m=\mathbb E_{\rm 末} z .
$$
而[幅度选择 (2)](stripband.md#结论)给 $|\mathcal E_t zw|\gtrsim_\eta\tau^{-1/4}t^{-1/2+2\eta}$。所以 $\mathcal E_t[z(|w|-H)_+]$ 也有后一量级的下界。用 $\|z\|_{2,\mathcal E_t}\lesssim_\eta t^{-1/2-\eta}$ 作 Cauchy，得到
$$
             \mathcal E_t\varphi(w)\gtrsim_\eta \tau^{-1/2}t^{6\eta}.
$$
代入 (2) 并展开 $w_b$，即得 (1) 以两点分属不同小盒取代距离条件。这里没有要求独立替身与 $z$ 构造在同一概率空间。

## 从跨盒到远处

取独立均匀的横向网格平移。横向距离 $d$ 的两点分属不同小盒的概率至多 $C\min(1,d/(R t^\alpha))$。$P^B_{jk}\le C_\eta$，$\mathbb E C^B_{jk}\le C_{jk}(0)$，后者由非负超鞅。略去横向距离小于 $R t^{\alpha'}$ 的部分，在 (1) 归一化下代价至多
$$
         C_\eta t^{\alpha'-\alpha}
             \frac1{nY_t}\sum_B\sum_{j,k\in B} C_{jk}(0)
                                     \lesssim_\eta t^{7\eta}.
$$
最后一步正是[薄层先验行和](../discovery/slab.md#预定方向的费用)。其余部分只需去掉网格筛选，得到 (1)。
