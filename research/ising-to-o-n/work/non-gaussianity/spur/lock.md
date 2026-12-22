# 单腿交错的首根缺口与所有前缀的亏损

**研究推导，待复核。** 取 $2\le N\le4$，使用[换场比较](change.md)的无场桥记号，真实桥从任意非负 $w$ 到同一非负窗 $f$，响应可任意弱。对任意前缀 $\tau$，包括实际停留内部以及读完时，
$$
 \boxed{\quad
        d_{q_\tau}\le
             82\,\mathbb E_0[d_{q_*}\mid\mathcal H_\tau] .
 \quad}                                                             \tag{1}
$$
这只比较未归一负四阶量，不需假设 $\mathbb E_0 V_{q_*}^2$ 集中。假定初窗方差为一且 $d\to0$。若仅知 $\mathbb E_0(V_{q_*}-1)_+\to0$，则虽未直接控制此前的任何上冲，也有
$$
 \sup_\tau d_{q_\tau}
       +\sup_\tau |V_{q_\tau}-1|\longrightarrow0
                                 \quad\text{依概率}.                 \tag{2}
$$
进而[换场比较 (3)–(4)](change.md#全部前缀)把任意固定受控探针的横向二点转回无场普通桥上的无场读数，初态只需同窗四点亏损，没有多窗 Wick 的另加假设。这里还有一个实质前提是末态的方差上冲很小。

## 第一枚根不能单独消失

固定任一当前图，省略下标 $q$，以 $u$ 表当前非负外腿。用 $s=t^2/2$，
$$
 P(s)=\langle e^{t X_f}\rangle,\qquad
 Q(s)=\frac{\langle X_u e^{t X_f}\rangle}{t\langle X_u X_f\rangle}.
$$
按[同一方向的交错 (3)](../traceaxis/tilt.md#与普通源相同的交错)，
$$
  P(s)=e^{a s}\prod_i(1+\lambda_i s),\qquad
  Q(s)=e^{a s}\prod_i(1+\mu_i s),\qquad
              \lambda_i\ge\mu_i\ge\lambda_{i+1}\ge0 .
$$
沿用该文的实场磁化比较，这里在**整个三、四分量图**上也可以用到
$$
                       tQ(s)/P(s)\ \text{不减}.                     \tag{3}
$$
的确，这只需要同一实轴的正场磁化随场强不减，不涉及增点积键。把系统分成两块，每块至多二维，纵轴在第一块。给定振幅，第一块是带同轴场的 Ising 或 XY。条件期望 $\langle X_u\rangle,\langle X_f\rangle$ 均随第一块振幅递增，且两者所对应的磁窗协方差非负。对 XY，把场写成与共同幽灵点的键，两个磁窗的余弦项用圆周 Ginibre，Ising 用 Griffiths。振幅密度在有场时仍有格条件，第一块配分就是加幽灵点后所得的零场配分，边强随两端振幅增加，另一块随两端振幅减小。用[两块格条件](../../os/vector/cluster.md#振幅单调差与正链权)和全协方差公式即可。$N=2$ 时也可直接用平面比较。

对 (3) 取对数导数，得到
$$
        2s\sum_i\frac{\lambda_i-\mu_i}
                    {(1+s\lambda_i)(1+s\mu_i)}\le1 .
$$
每一项都非负。固定 $i$，若 $\mu_i>0$，取 $s=1/\sqrt{\lambda_i\mu_i}$，若 $\mu_i=0$ 则令 $s\to\infty$。从而
$$
      \lambda_i\le9\mu_i,\qquad
      \sum_i\lambda_i^2
           \le 81\mu_1^2+\sum_i\mu_i^2
           \le82\sum_i\mu_i^2 .                                      \tag{4}
$$
例如第一枚 $\mu_1$ 趋零时，$\lambda_1$ 也趋零。这里的根参数为负根绝对值的倒数，区别于首个虚场频率本身。

## 条件期望

给定未读完的前缀，$Q$ 恰是末态配分 $P_{q_*}$ 的条件平均，系数上有
$$
 \begin{aligned}
      Q'(0)&=\mathbb E_0[V_{q_*}\mid\mathcal H_\tau],\\
      \sum_i\mu_i^2
          &=Q'(0)^2-Q''(0)
            =\mathbb E_0[d_{q_*}\mid\mathcal H_\tau]
                         -\operatorname{Var}_0(V_{q_*}\mid\mathcal H_\tau).
 \end{aligned}
$$
左边非负。结合 (4) 与 $d_{q_\tau}=\sum_i\lambda_i^2$ 即得 (1)，且
$$
    0\le V_{q_\tau}-\mathbb E_0[V_{q_*}\mid\mathcal H_\tau]
       =\sum_i(\lambda_i-\mu_i)\le\lambda_1\le\sqrt{d_{q_\tau}} .
$$
读完时两项按同一公式取等或直接比较。在停留内使用[绝对时间平移](flow.md#恢复当前点的半径)，也可先取一列稠密的观测时刻再用半径连续性。因而对 $r>0$，
$$
  \begin{aligned}
    \mathbb P_0\{\sup_\tau d_{q_\tau}>r\}
             &\le 82\,\mathbb E_0 d_{q_*}/r,\\
    \mathbb P_0\{\sup_\tau|V_{q_\tau}-1|>r\}
             &\le 2\mathbb E_0|V_{q_*}-1|/r+328\,\mathbb E_0 d_{q_*}/r^2.
  \end{aligned}
$$
由[末态上冲 (1)](change.md#只用末态的证明)推出 (2)。

反向，若初始亏损趋零，且所有前缀的二点均依概率恢复同窗值，当然末态也如此，末态的统一指数尾给出 $\mathbb E_0(V_{q_*}-1)_+\to0$。故在这些分量数上，固定正窗的全部前缀问题等价于该末态的单面条件。
