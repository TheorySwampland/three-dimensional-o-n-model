# 小方环重采样与每条实际键的净流热增益

研究推导，待复核。三维最近邻，有限整数 $N\ge2$，逆温度在正紧区间。用[单平面跳](jump.md)把热导数写成两个量之差。抽出真实点积源的一条开迹后，第一项是向剩余净流加上开迹**有向净数**所付的增量，第二项是剩余图相对于真空少掉的净流读数。在每条物理边，第一项一致控制开迹在两个端点访问的总次数期望。这里用到立方格的小方环，不要求开迹自避或有给定的净流方向。

## 逐键结论

可取边长至少四的偶周期盒，或各边长至少二的自由长方体，统一物理键 $\beta$。取两个格点 $x,y$，$G_{xy}=\langle s_x\cdot s_y\rangle$。以下都在有限图上，局部导数 $\partial_{t_e}$ 在所有物理 $t_e=\beta$ 处取。也允许同向场 $0<h\le1$ 接到同一个额外点，$x$ 是物理点而 $y$ 是额外点，则 $G_{xy}$ 就是磁化。常数对此场强一致。

按下节的无色点积展开抽一条从 $x$ 到 $y$ 的有向迹 $\gamma$，可反复经过边和点。$m_i$ 为它的顶点访问数，起终点均计。给定 $\gamma$，在位置 $i$ 取 $S^{N+2m_i-1}$ 上的均匀单位向量，只用其前 $N$ 个坐标参加原相互作用，所有点独立取此先验。所得零场模型称为剩余图，额外点若存在也作相同处理。记其一个内平面的无源净流期望为 $\mathbb E_m$，没有投影时记 $\mathbb E_0$。用[跳代价 (1)–(3)](jump.md#结论)定义
$$
       A_e(m)=\mathbb E_m a_\beta(n_e),\qquad
       A_e(0)=\beta\big(\langle s_i\cdot s_j\rangle-L_N(\beta)\big).
$$
注意 $A_e(m)$ 始终使用原来的 $a_\beta$。

对物理边 $e=ij$，写 $w_e=w_e(\gamma)$ 为有向通过数，反向取负。令
$$
    B_e(\gamma)=\frac2N\int(1-\cos(w_e\varphi))
                         \mathbb E_m\cos(n_e\varphi)\,dJ_\beta(\varphi).
$$
则存在 $c,C>0$ 使
$$
 \boxed{\quad
 \begin{aligned}
   \beta\partial_{t_e}\log G_{xy}
       &=\mathbb E_\gamma B_e(\gamma)
                      -\left[A_e(0)-\mathbb E_\gamma A_e(m)\right],\\
   c\,\mathbb E_\gamma(m_i+m_j)
       &\le\mathbb E_\gamma B_e(\gamma)
                  \le C\,\mathbb E_\gamma(m_i+m_j).
 \end{aligned}
 \quad}                                                             \tag{1}
$$
尤其全图求和时，若 $\beta\partial_\beta\log G_{xy}\le0$，则剩余图相对真空减少的净流代价至少为 $c'\mathbb E_\gamma\sum_{i\ {\rm 物理}} m_i$。对周期零场异点，后一项至少为格距加一。正场对物理温度求导时保持无量纲 $h$ 不变。

该结论也可对按 $G_{xy}$ 加权的端点求和，例如有限周期磁化率。下文允许 $x=y$，此时第一式的左边为零，右边的两项正好抵消。因而不能只证 $B_e$ 的严格下界就断言导数严格为正。

## 一条迹与余图

记 $D_N(m)=\prod_{j=0}^{m-1}(N+2j)$，$Z(m)$ 为剩余图的配分，$Z(0)$ 为原配分。则
$$
       G_{xy}=\sum_{\gamma:x\to y} W(\gamma),\qquad
       W(\gamma)=
          N\left(\prod_{e\ {\rm 按步}} t_e\right)
          \prod_i \frac1{D_N(m_i)}\frac{Z(m)}{Z(0)} .                \tag{2}
$$
$\mathbb E_\gamma$ 用 $W/G_{xy}$。展开每条边指数，把边副本编号，在各点按球面偶矩配对，沿起点的源腿走到终点的源腿。迹每次访问占一对，余下配对分母的维数移到 $N+2m_i$。每步选择一枚尚未用的编号，降阶乘正好消去指数分母中相应部分。源两端同色求和给 $N$。固定迹后其余副本的配对和为 $Z(m)$，这也可与[配对的单点分母](../../../ising-to-o-n/work/phase-diagram/loop.md#无色闭环)对照。

在 $e$ 的指数内把一端转过固定平面角 $\varphi$。配对时闭环给相应矩阵乘积的迹，开迹因两源用同一标量积相连也给迹。后者从 $N$ 变成 $N-2+2\cos(w_e\varphi)$。剩余图的配分比正是 $\mathbb E_m\cos(n_e\varphi)$。因此
$$
   \mathbb E_{s_x\cdot s_y}\cos(n_e\varphi)
     =\mathbb E_\gamma
        \left[(1-2/N+(2/N)\cos(w_e\varphi))\,
                           \mathbb E_m\cos(n_e\varphi)\right].
$$
用跳代价公式即证 (1) 的等式。配分比至多一，又由 Jensen 和剩余图的共同旋转对称性，
$$
  1\ge\mathbb E_m\cos(n_e\varphi)\ge
       \exp\left[-\frac{2\beta}{N}(1-\cos\varphi)
                             \langle s_i\cdot s_j\rangle_m\right]
                     \ge e^{-4\beta/N}.
$$
所以逐迹有
$$
        \frac2N e^{-4\beta/N}a_\beta(w_e)
                    \le B_e(\gamma)\le\frac2N a_\beta(w_e).         \tag{3}
$$
据此只须证明每条物理边两端的访问期望受 $\Pr_\gamma(w_e\ne0)$ 控制。

## 反复访问的一致局部尾

对每个物理点 $v$，存在 $c_0,C_0>0$，使
$$
      \mathbb E_\gamma[\mathbf1_{m_v>0} e^{c_0m_v}]
                  \le C_0\Pr_\gamma(m_v>0).                         \tag{4}
$$
确实把到达 $v$ 的迹从首次到达至末次到达的闭段擦去，所得骨架 $\gamma^0$ 在 $v$ 恰好一次。固定骨架，所有原迹由插回任意 $v\to v$ 的闭段 $\eta$ 得到，包括长度零。用 $m^0$ 表示骨架的访问数，令 $N_i'=N+2m_i^0$。在维数 $N_i'$ 的剩余模型中，插入 $v$ 处前 $N$ 分量的平方和 $|s_v|^2$，照 (2) 展开闭段。

具体比较闭段及其余配对固定后的两种权。若 $n_v$ 为含闭段的整个边表在 $v$ 的半度数，则同点源展开在 $v$ 用 $D_{N_v'}(n_v+1)$，而插回骨架时只用 $D_{N_v'}(n_v)$。其它因子相同，除同点源的额外色数 $N$。故两者的比是 $(N_v'+2n_v)/N$。同时 $m_v\le 1+n_v$。若 $\mathcal Z^{v}(s)$ 表示这份剩余图带 $|s_v|^2$ 插入、将所有触及 $v$ 的边强乘 $s$ 后的未归一化积分，则
$$
    \sum_{\eta:v\to v}
       e^{c_0m_v}\frac{W(\gamma^0\oplus\eta)}{W(\gamma^0)}
                   \le C\,\frac{\mathcal Z^{v}(e^{c_0})}{Z(m^0)}
                   \le C' .
$$
这里 $N_v'=N+2$，将线性因子和 $e^{c_0(1+n_v)}$ 吸收到 $C e^{2c_0n_v}$，最后一步只改变有界总强度的邻边且 $|s_v|^2\le1$。骨架本身也是一条合法迹，求和即得 (4)。有额外点时不要求对该点有相同估计。

## 重采样一个小方环

固定物理点 $v$。给 $\gamma$ 指定位置插入一段长至多四的物理闭走，若涉及的各点原访问数均不超过 $K$，则插后权至少为插前权的 $c_K>0$ 倍。事实上
$$
     \frac{Z(m+\ell)}{Z(m)}
          \ge \exp\left[-2\sum_{f:\, f\text{ 触及 }\operatorname{supp}\ell}t_f\right].
$$
先固定未变位置，再比较余下先验所积分的有界边因子即可。其余只用到有限个 $D_N$ 的比以及物理边强的下界。

记 $p_v=\Pr_\gamma(m_v>0)$。若 $u\sim v$ 是物理邻点，则 $p_u\le C p_v$。取 $K$ 使 $\Pr(m_u>K)\le p_u/2$。对访问 $u$ 但未访问 $v$、且 $m_u\le K$ 的迹，在首次到达 $u$ 后插入 $u,v,u$。这是一一映射，像迹经过 $v$，权有固定比例下界。加上原先经过 $v$ 和高访问的两类，移项即得所述比较。因而距离至多二的点，访问概率互为常数倍。

对物理边 $e=vu$ 取含它的一个格点小方环。由 (4) 及上述访问概率比较，取固定的 $K'$ 足够大，使访问 $v$ 且方环四点访问数都不超过 $K'$ 的迹，总概率至少为 $p_v/2$。其中 $w_e=0$ 的部分，在首次到达 $v$ 后插入这个方环的一趟固定绕行。像迹满足 $|w_e|=1$，且从首次到达 $v$ 之后删去规定四步即可还原。因此
$$
   \Pr_\gamma(w_e\ne0)\ge c p_v
            \ge c'\mathbb E_\gamma(m_v+m_u).
$$
再由 $|w_e|\le m_v+m_u$、(3) 和[线性双边界](jump.md#结论)即证 (1)。

这一步只重采样开迹上一段实际格点路径。还缺少足够强的上界来控制 $A_e(0)-\mathbb E_\gamma A_e(m)$ 的总和。
