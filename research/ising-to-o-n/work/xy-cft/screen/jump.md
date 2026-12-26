# 两张平行格层之差的带符号高矩

**研究推导，待复核。** 取三维最近邻自由 XY 在 $\beta_\chi$ 的全格态。取 $0<\epsilon<1$ 使其第一色二点 $G(z)\le C(1+|z|)^{-1-\epsilon}$，见[严格原格幂次](../../large-charge/magneticpower.md#结论)。对任一坐标面上有限支撑的实向量格表 $a_x$、任意法向步长 $b\ge1$、$2\le p<\infty$，有
$$
   \boxed{\quad
    \Big\|\sum_{x\in\mathbb Z^2} a_x\cdot(s_{(x,b)}-s_{(x,0)})\Big\|_p
                        \le C_p b^{(1-\epsilon)/2}\|a\|_{\ell^2}.
     \quad}                                                         \tag{1}
$$
没有尺度对数。可将面上的自旋替换为同位置两层的固定有界线性组合。仅用全格态的真实转移和谱锥，不要求柱曲率界。

## 高阶法向差分在切向上的预测

分别处理颜色，记 $F=\sum_x a_x s_{(x,0)}^1$，$T$ 是沿第三轴移一格，$D_b=1-T^b$。先证任意足够大的整数 $d=d(p)$ 时 $D_b^d F$ 有 (1) 的界。以第一轴为时间，第二、三轴为横向。将 $a$ 沿时间分为宽 $b$ 的条带 $a_j$，第 $j$ 带的第一轴坐标在 $jb,\ldots,(j+1)b-1$。置
$$
                   F_j=\sum_x(a_j)_x s_{(x,0)}^1,\qquad
                   Y_j=D_b^d F_j,\qquad
                   B_j=b^{(1-\epsilon)/2}\|a_j\|_2 .
$$
在单条带上，任一行的二点绝对和至多为 $C b^{1-\epsilon}$。半径 $r$ 的二进环带内点数至多 $Cr\min(b,r)$，分别在 $r\le b$ 和 $r>b$ 用严格二点幂并求和即可。由正包络的同色 Wick，
$$
                         \|Y_j\|_{2p}\le C_{p,d} B_j .               \tag{2}
$$

令 $\mathcal F_i$ 为截至第一坐标 $ib$ 的全部过去。对 $k\ge1$，有
$$
                    \|E[Y_j\mid\mathcal F_{j-k}]\|_2
                                \le C_d k^{-d} B_j .                 \tag{3}
$$
具体以第一坐标 $jb$ 为时间零，以 $v$ 表 $F_j$ 的反射空间向量，$A$ 表正的一步转移，$T$ 在该空间是横向平移。由[整平面 Markov 性](../../ising-ii/plane.md)，左侧等于
$$
                          \|A^{kb}(1-T^b)^d v\|_{\rm RP}.
$$
确实给定该面后，两侧独立且同反射律，所以条件二阶范数的平方就是读数与镜像的乘积期望。$v$ 的反射范数至多为普通二阶范数，按上面的条带界至多 $C B_j$。由[联合谱锥](../../ward/flux/cone.md#联合谱的下界)，在转移谱参数 $e^{-E}$、第三轴动量 $p_3$ 上有
$$
      e^{-kbE}|1-e^{ib p_3}|^d
                 \le C_d e^{-kbE}(bE)^d\le C_d' k^{-d}.
$$
零转移谱点直接消失。这证明 (3)。

按 (2) 和 (3) 在 $L^p$ 插值，取 $d>2(p-1)$，得到
$$
              \|E[Y_j\mid\mathcal F_{j-k}]\|_p
                           \le C_{p,d}(1+k)^{-2} B_j,\qquad k\ge0 .
$$
写 $\Delta_i$ 为从 $\mathcal F_{i-1}$ 到 $\mathcal F_i$ 的条件均值增量，则 $Y_j=\sum_{k\ge-1}\Delta_{j-k}Y_j$ 在 $L^p$ 成立。每个固定 $k$ 在 $j$ 上为鞅差，按[二阶平方和估计](khintchine.md#按时间顺序求和)，
$$
          \left\|\sum_j\Delta_{j-k} Y_j\right\|_p
             \le C_{p,d}(2+k)^{-2}\left(\sum_j B_j^2\right)^{1/2}.
$$
对 $k$ 求和即得高阶式。

## 逐阶降回一次差分

对任意整数 $h\ge1$，有多项式恒等式
$$
         D_b^h=2^{-h} D_{2b}^h+
                 D_b^{h+1} Q_h(T^b),\qquad
                    Q_h(z)=\frac{1-2^{-h}(1+z)^h}{1-z}.
$$
若已得 $h+1$ 阶的界，按此式反复将第一项的步长加倍。全格平移不变，$Q_h$ 的费用至多其系数绝对值和。第 $j$ 次的费用至多 $C_{p,h} 2^{-hj}(2^j b)^{(1-\epsilon)/2}\|a\|_2$，可求和。末项由固定 $F$ 的有限 $p$ 阶矩乘 $2^{-hj}2^h$ 限制，趋于零。由归纳即得 (1)。
