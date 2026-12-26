# 多尺度估计高角谐波和两样本的重叠

三维零场最近邻 XY，$\beta_\chi$。假设[非零全格距极限](../normalization.md)及标准柱曲率一致有界。用[严格端点](../endpoint/strict.md)取 $1/2<\Delta<3/4$，固定 $1/2<b<\Delta$。由[软场一臂 (1)](../charge/soft.md)，边界全对齐时边长 $2r+1$ 盒的中心磁化满足 $W_r\le C r^{-b}$。以下只用这个上界，乘积与重叠各取独立的零场样本。也允许自由子图，只须包含所用尺度的邻域。

## 一个局部和的引理

设 $F_i$ 依赖格点 $i$ 周围固定步数内的自旋，可取固定有限个样本的局部函数，$\|F_i\|_\infty\le C$。设对于所有 $i$，给定半径 $s$ 盒外全部自旋后的条件均值模至多 $Cs^{-\alpha}$。取一边长至多 $l$ 的长方块 $B$，假设到 $s=l$ 为止此条件成立。令 $\|Z\|_{\psi_2}=\inf\{h>0:\mathbb E e^{|Z|^2/h^2}\le2\}$。则对任意 $I\subset B$、任意确定权 $|c_i|\le1$，

$$
 \boxed{\quad
    \left\|\sum_{i\in I}c_i F_i\right\|_{\psi_2}
         \le C' l^{3/2}
              \sum_{2^j\le l,\ j\ge0}2^{j(3/2-\alpha)} .
         \quad}                                                     \tag{1}
$$

特别地，$\alpha>3/2$ 时是 $O(l^{3/2})$，无需平移不变。复值时分实虚部。若支撑的固定步数大于一，从相应固定尺度开始，改变常数即可。

记 $F_{i,s}$ 为给定半径 $s$ 盒外后的预测。按 DLR，它仅依赖盒外相邻一层。对相邻两档取差 $F_{i,s}-F_{i,2s}$，模至多 $C's^{-\alpha}$。把 $B$ 划成边长 $s$ 的小格，按三个坐标的格序号模十着色。对一种颜色的各小格向四周扩张 $3s$，新盒互相不相邻。给定这些新盒的公共外部后，不同小格的差之和相互独立，每个小格之和条件均值为零。确实对单点差，先给定半径 $2s$ 盒外，用塔式公式得到零。小格内差之和模至多 $C's^{3-\alpha}$，故由有界变量的指数矩界，该色全部差之和的 $\psi_2$ 范数至多 $C'(l/s)^{3/2}s^{3-\alpha}$。取最外档 $s$ 在 $l/16$ 与 $l/4$ 间，余下的预测直接按 $C l^{3-\alpha}$ 控制。内端第一档可从 $F_i$ 本身开始。对颜色和档数用三角不等式得 (1)。在有限图上扩张小格可与图相交，所用单点盒和其邻层须保留。

## 偶点的真角密度

给定所有奇子格自旋，偶点条件独立。偶点 $i$ 的条件角密度相对于归一 Haar 概率 $d\omega$ 为
$$
 p_i(\theta)=\frac{\exp(h_i\cdot e(\theta))}{I_0(|h_i|)},\qquad
 h_i=\beta_\chi\sum_{j\sim i}s_j,\qquad
 e(\theta)=(\cos\theta,\sin\theta).
$$
写 $m_i=\int e\,p_i\,d\omega$，$u_i=p_i-1$，$v_i=u_i-2m_i\cdot e$。所有密度有固定正上下界和固定的一阶导数界。

令 $\mathcal G_{i,s}$ 给出半径 $s$ 盒外真角。对每个 $k\ge1$，由[全对齐比较 (3)](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)及[相对角谐波](../risk/binary.md#二值磁窗)，

$$
       |\mathbb E[e^{ik\theta_i}\mid\mathcal G_{i,s}]|
                             \le W_s^k .
$$

后一步是把对齐边界接成一个外端，二端角密度的 Fourier 系数非负对数凹，零阶系数为一。对 $p_i$ 的谐波先给定其余所有自旋，再用塔式公式即得同一界。大的 $s$ 有 $W_s\le1/2$，小 $s$ 用密度的固定界。故

$$
 \sup_\theta|\mathbb E[u_i(\theta)\mid\mathcal G_{i,s}]|\le C s^{-b},
 \qquad
 \sup_\theta|\mathbb E[v_i(\theta)\mid\mathcal G_{i,s}]|\le C s^{-2b}.
                                                                    \tag{2}
$$

以下撇号表示独立样本，条件时把两份样本的盒外记录同时给出。对固定 $\theta$，$u_i(\theta)u'_i(\theta)$ 的预测至多 $C s^{-2b}$。尤其

$$
              H_i=\int v_i(\theta)v'_i(\theta)\,d\omega(\theta)
$$

的盒外预测模至多 $C s^{-4b}$，而 $4b>3/2$。将 (1) 用在 $n\asymp l^3$ 个偶点上，约定 $\overline f=n^{-1}\sum_{i\in I}f_i$，即有

$$
 \begin{aligned}
    \|\overline m\|_{\psi_2}
          +\sup_\theta\|\overline u(\theta)\|_{\psi_2}
            &\le C l^{-b},\\
    \sup_\theta\big(\|\overline v(\theta)\|_{\psi_2}
              +\|\overline{u u'}(\theta)\|_{\psi_2}\big)
            &\le C l^{-2b},\\
    \left\|\sum_{i\in I}H_i\right\|_{\psi_2}
            &\le C l^{3/2}.                                          \tag{3}
 \end{aligned}
$$

向量范数对两个实分量分别取界。末式不要求 $n$ 的下界。前两式中若把角上确界移入 $\psi_2$ 范数，允许多乘 $C\sqrt{\log(2l)}$，在步长 $l^{-3}$ 的网格先用并集界，再用各密度的一阶导数界即可。

于是格距 $L^{-1}$ 时，取 $c_a=L^3 b(a)^2=L^{3-2\Delta+o(1)}$，$b(a)$ 是方差单位，与上面固定指数 $b$ 区分。完整角度的二副本重叠满足
$$
 \boxed{\quad
   \left\|\frac1{c_a}\sum_{i\in I}
       \left(\int u_i u'_i\,d\omega-2m_i\cdot m'_i\right)
      \right\|_{\psi_2}
        \le C L^{-3/2+2\Delta+o(1)} ,
          \quad}                                                     \tag{4}
$$
这里 $I$ 在边长 $O(L)$ 的盒中。指数严格为负。该量是高谐波的总和，(1) 允许在同一个格点表上一次估计全部这些谐波。它可用于[随机保留完整真角](angle.md)的强度增长比较。
