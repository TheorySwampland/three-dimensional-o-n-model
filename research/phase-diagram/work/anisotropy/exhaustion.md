# 充分多的同号腿耗尽每一个原零点

**研究推导，待复核。** 在[共同删根表示](activated.md)中，假设两根强轴的正边图连通，每点的 $a_i>0$，$b\ge0$ 非零。记这张有限图的直径为 $D$。常数以下可以依赖图和全部参数。仍用 $z_i=X_i+\mathrm iY_i$ 及
$$
     P(t,w)=\left\langle e^{t z_a+w z_b+\bar z_a}\right\rangle_0,
      \qquad F_k(t)=[w^k]P(t,w).
$$

## 结论

有
$$
       \boxed{\quad
         0\le\frac{F_k'(0)}{F_k(0)}
                       \le C k^{-2^{-D}}\qquad (k\ge1).
           \quad}                                                   \tag{1}
$$
更精确地，当 $b$ 仅在 $o$ 处有质量时，$F_k'(0)$ 中由插入 $a_j z_j$ 产生的项除以 $F_k(0)$ 后至多为 $C k^{-2^{-d(o,j)}}$。在一般情况下 $D$ 也可换成从 $\operatorname{supp} b$ 到全图各点的最大距离。

由 (1)，$F_k(t)/F_k(0)$ 在复紧集上一致以同一幂次趋于一。特别地，沿用所引[概率表 $\pi$](activated.md#删根与响应)，在每一固定 $h>0$ 上，
$$
  \boxed{\quad
          \sum_{k\ge1}\pi_{k,l}=1\quad(l\ge1),\qquad
          \sum_{k\ge1}(1-h\,\partial_h\log r_k)=h\langle X_a\rangle_{h a}.
         \quad}                                                     \tag{2}
$$
后一等式截到第 $k$ 项的余量非负，且至多 $C h^2 k^{-2^{-D}}$。所以固定场区间上的高阶比值最终都严格增加，包括首根以后的有界区间。这里没有图上一致的阶数。

## 指向负荷的整数流

固定各点的非负整数正荷 $d_i$。先考察
$$
             W(d)=\left\langle \prod_i z_i^{d_i}
                                      \exp(\bar z_a)\right\rangle_0 .
$$
把 $\exp(\bar z_a)$ 中每点负荷的份数记为 $m_i$。把普通强平面角作用逐边定向展开，$n_{ij}$ 指在 $i\to j$ 上使用 $\bar z_i z_j$ 的次数，正边系数记为 $c_{ij}>0$，即原来的平面点积边强的一半。常数归一因子对所有 $d$ 相同，可以略去。令
$$
       k_i=d_i+\sum_j n_{ji}=m_i+\sum_j n_{ij},
             \qquad \alpha=N/2.
$$
平衡使 $\sum m_i=\sum d_i$。给定整数表，权为
$$
     L(k)\prod_i\frac{a_i^{m_i}}{m_i!}
                \prod_{ij}\frac{c_{ij}^{n_{ij}}}{n_{ij}!},
        \qquad
        L(k)\asymp\prod_i\frac{k_i!}{(\alpha)_{k_i}} .                \tag{3}
$$
这里 $\prod_{ij}$ 按两个方向。$L(k)$ 是积分 $\prod_i |z_i|^{2k_i}$ 时保留强平面以外作用的结果。那些作用固定有限图上都有界，删去后即得到独立球面矩。因此比较常数与整数表无关。$N=2$ 时该积为一。以下 $\mathbb E_d$ 表示按 (3) 归一化的期望。每个 $W(d)$ 均严格正。

### 送出次数

对任意固定正整数 $p$，每个正方向满足
$$
              \mathbb E_d\left(\frac{n_{ij}}{m_i+1}\right)^p\le C_p .
                                                                    \tag{4}
$$
先说一次操作。把给定流分成从各 $d$ 出发到各 $m$ 停止的简单有向路及简单有向圈，可有零步路。可先添加一个外点，按 $d,m$ 的数目放入出弧得到平衡图，分成简单有向圈再删外点。若 $n_{ij}>0$，取一条含这条弧的路或圈。若是圈，整圈各减一份。若是路，从该次 $i\to j$ 开始删到终止点 $l$，将 $m_l$ 减一、$m_i$ 加一。$d$ 不变，各 $k$ 只会减小或保持。按 (3)，新权除以原权至少为 $c n_{ij}/(m_i+1)$。确实各被删弧提供原份数除以固定系数，移终止点还有因子 $a_i m_l/(a_l(m_i+1))$。所有可能的删段只依赖有限图，给定删段后操作可逆。

在 $n_{ij}\ge2p$ 时按固定选择规则重复 $p$ 次，每一步 $n_{ij}$ 至少仍为原来的一半，$m_i$ 至多增加 $p$。新旧总权之比至少为 $c_p(n_{ij}/(m_i+1))^p$，反像数有只依赖图及 $p$ 的上界。求和即得 (4)，小份数部分平凡。由平衡和有限度，还得到
$$
        \mathbb E_d\left(\frac{1+\sum_j n_{ji}+d_i}{m_i+1}\right)^p
                      \le C_p .                                    \tag{5}
$$

### 改变终止点

另有
$$
             \mathbb E_d\left[
                     \frac{m_i}{(m_j+1)(n_{ij}+1)}
                                  \right]^p\le C_p ,                \tag{6}
$$
方括号的幂在取期望以前计算。事实上将 $i$ 处一枚负荷沿 $i\to j$ 移到 $j$，多用这条弧一次。只有 $k_j$ 加一；其独立半径矩之比为 $(k_j+1)/(k_j+\alpha)$，有正下界。故在 $m_i\ge2p$ 时固定加 $p$ 次即得 (6)，其余部分直接控制。

令 $\eta_i=\mathbb E_d(1+m_i)^{-1}$。由 (5)、(6) 及 Cauchy，
$$
 \mathbb E_d\frac{m_i+1}{(m_j+1)^2}\le C,\qquad
        \eta_j\le C\eta_i^{1/2},\qquad
        \eta_i\le\frac{C}{1+d_i}.                                   \tag{7}
$$
第一项中有 $m_i$ 的部分，是 (6) 括号和 $(n_{ij}+1)/(m_j+1)$ 的乘积，分别用二次矩。第二个比较再用一次 Cauchy。若 $\sum d_i=k$，从某个 $d_i\ge k/|V|$ 的位置沿最短路传播，得到
$$
                   \eta_j\le C k^{-2^{-d(i,j)}} .
$$

## 恢复一枚额外正荷

比较 $W(d+e_j)$ 和 $W(d)$。在前者只要 $m_j\ge1$，同时删去本点一枚正负荷，$k_j$ 减一，其余不动。用 (3) 得
$$
    \frac{W(d+e_j)}{W(d)}\Pr_{d+e_j}(m_j\ge1)
                      \le C a_j\mathbb E_d\frac1{m_j+1}.
$$
(7) 在 $d+e_j$ 上也成立，因此左边概率至少为 $1/2$，只须 $k$ 充分大。小的 $k$ 只有有限多种 $d$，可放大常数。最后 $F_k(0)$ 是对 $\sum d_i=k$ 按 $\prod_i b_i^{d_i}/d_i!$ 加权的 $W(d)$ 之和，$F'_k(0)$ 仅须将其中 $W(d)$ 换成 $\sum_j a_jW(d+e_j)$。故 (1) 得证。

## 回到零点

由[两种荷的实稳定逼近](../center/product.md#二元行列式)，$F_k$ 是所有根都在负实轴的非负系数多项式的紧集极限。故归一化后各阶系数按 $\exp(t F_k'(0)/F_k(0))$ 上估，得到所称的复紧集结论，同时对 $t\ge0$ 有 $0\le F_k'(t)/F_k(t)\le F_k'(0)/F_k(0)$。

取 $t=h^2/4$，则 $Z(h)c_k(h)=(h/2)^k k! F_k(t)$。因而
$$
       h\langle X_a\rangle_{h a}
                -\sum_{i=1}^k(1-h\,\partial_h\log r_i)
                      =2t\,\frac{F_k'(t)}{F_k(t)} .
$$
由 (1) 得到余项上界，令 $k\to\infty$ 得 (2) 的第二式。再用[共同删根式 (3)](activated.md#删根与响应)，每个 $l$ 的权 $2h^2/(\rho_l^2+h^2)$ 都严格正，故每列也必须取满，得到第一式。
