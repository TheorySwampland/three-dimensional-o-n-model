# 重新抽出的路径必有线性多个位置落在删去的路径上

沿用[单条无限路径的删除](single.md)中的 $G,n,P,\gamma_l,Y_l,b_l$，有序点 $s$ 和 $2\le N<\infty$ 固定。对游走 $\eta$ 用 $\mathcal R(\eta)$ 记其访问过的格点集，重访只记一次。以下为研究证明，待复核。

## 两个条件分布

* 给定 $b_l,Y_l$ 后，取一条条件独立的前缀副本 $\eta$，即以 $W_{b_l}(\eta)$ 为权取长 $l$、从零走到 $Y_l$ 的路。用 $A_l=\mathcal R(\gamma_l)$。
* 或者给定删去整条路径所得的 $b=n-n(P)$，按权 $W_b(\eta)$ 取从零出发的长 $l$ 返回路，$l$ 沿偶数。用 $A_l=\mathcal R(P)$。

记 $\mathbf P_l$ 为相应给定原图和根后的抽样概率，置 $m_l=n-b_l$ 或 $n-b$。存在 $K<\infty,\ c>0$，$\mathbb P^\circ$ 几乎必然，充分大的相应 $l$ 上
$$
 \boxed{\quad
  \mathbf P_l\!\left\{
      \#\{x\in A_l:\ 1\le v_x(\eta)\le K,\ n_x\le K\}<c l
                        \right\}\le e^{-c l}.
      \quad}                                                         \tag{1}
$$
两份路不必在相同的时刻到同一点。第二项中只给出 $b$，并没有给出路径的方向或终点。对 $b$ 上从零出发的任意终点路，长度可取每个充分大的整数，相同结论成立，因为 $b\le b_l$ 且[固定终点下界 (2)](single.md#结论)已经给出配分下界。

## 格点集上的度数

几乎必然
$$
              \limsup_l l^{-1}\log U_l(n)\le0 ,
      \qquad U_l(n)=\sum_y Z_l(n,y).
$$
在原平衡图上每个终点的期望至多为一，由[两枚标签](../../phase-diagram/return.md#抽掉一条带标签的路)或直接用有限环面再取局部极限。终点数只有多项式阶，用 Markov 和 Borel–Cantelli 即可，再用取根边缘的绝对连续性。

对任意 $\epsilon>0$ 可取固定 $K_0<\infty$，使几乎必然在所有充分大的 $l$ 上，对每个含零且至多有 $l+1$ 个点的最近邻连通集 $D$，
$$
                   \sum_{x\in D} n_x\mathbf1_{\{n_x>K_0\}}\le\epsilon l .
                                                                    \tag{2}
$$
事实上对任意集合 $S$ 和固定 $t>0$ 有
$\mathbb E_{\Pi_s}\exp((t+1)\sum_{x\in S} n_x)\le e^{C_t |S|}$，只须增大触及 $S$ 的耦合。若 $S\subset D$ 每个点都超过 $K_0$，且总和超过 $\epsilon l$，概率至多为 $\exp[-t\epsilon l+(C_t-K_0)|S|]$。$D$ 的个数至多为 $C^l$，因为可沿一棵树往返编码，$S$ 另有至多 $2^{l+1}$ 种。先取 $t$ 大，再取 $K_0>C_t$，得到可和的尾。取根不影响几乎必然结论。

## 相交的收益

把两种删去后的表都记作 $\widetilde b=n-m_l$。因 $N\ge2$，用升阶乘 $(a)_j$ 及 $a=N/2+\widetilde b_x\ge1$，有
$$
   \log\frac{(a+u)_v}{(a)_v}
       \le\log\binom{u+v}{u}
       \le u\log(1+v/u)+v\log(1+u/v)
       \le C\sqrt{uv}
$$
对整数 $u,v\ge0$ 成立，任一为零时按零计算。于是
$$
 \log\frac{W_{\widetilde b}(\eta)}{W_n(\eta)}
 \le C\sum_{x\in A_l\cap\mathcal R(\eta)}\sqrt{m_l(x)v_x(\eta)}
 \le C\sqrt{(l+1)
         \left[\epsilon l+K_0\,|A_l\cap\mathcal R(\eta)|\right]} .      \tag{3}
$$
末步取 $D=\mathcal R(\eta)$，用 (2) 及 $m_l(x)\le n_x$。

[逐图指数下界](single.md)给 $\mathbf P_l$ 的分母至少为 $e^{a_s l}$，某个 $a_s>0$。先取 $\epsilon$ 小，再取相应 $K_0$ 和充分小的 $\delta>0$。若交点数小于 $\delta l$，(3) 右端至多为 $a_s l/2$。故此类路径的条件概率至多为 $e^{-a_s l/2}U_l(n)$。其余路径至少有 $\delta l$ 个不同交点。取确定的 $K$ 充分大，按 (2) 及 $\sum_x v_x=l+1$，$n_x>K$ 或 $v_x>K$ 的交点合计至多为 $\delta l/2$。得到 (1)。

## 只读删除后的配对数

在整条删去的情形，对每个 $x$ 用
$$
     p_x(b)=\mathbb P^\circ\{n_x(P)>0\mid b\}
$$
记路径经过的条件概率。令 $P'$ 是给定 $b$ 后另一份独立样本中的被删路径。几乎每份 $b$ 都有
$$
 \boxed{\quad
    \liminf_{l\to\infty}\frac1l
       \mathbb E\!\left[
           |\mathcal R(P)\cap\mathcal R(P')\cap\mathcal R(\eta_l)|
                                      \ \middle|\ b\right]\ge c^2 ,
        \quad}                                                       \tag{4}
$$
其中 $\eta_l$ 是另按 $W_b$ 独立抽的任意终点路。确实对 (1) 的任意终点版本先按 $P\mid b$ 积分，条件有界收敛给
$$
        \liminf_l l^{-1}\sum_x p_x(b)
                    \mathbf P_l\{x\in\mathcal R(\eta_l)\}\ge c .
$$
对上式用 Cauchy 及 $|\mathcal R(\eta_l)|\le l+1$ 即得 (4)。特别地，给定 $b$ 的两份候选无限路径以正概率有无穷多个公共位置。事实上若交点只有有限个，三重交量除以 $l$ 必趋零，且总是至多 $1+1/l$。这里没有证明单凭 $b$ 就能唯一恢复原路径。
