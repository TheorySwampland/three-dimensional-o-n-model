# 有限正边界的轨道占据与扭转导数

取有限铁磁 XY 图，角积分点为 $D$，固定角的标签为 $L,R$，无标签间直接边。允许同一顶点同时连两标签。两标签角分别为 $t,0$，$Z(t)$ 是配分函数。写
$$
T=-\partial_t^2\log Z(0),\quad
M_i=\langle \cos\theta_i\rangle,\quad
G_{ij}=\langle\cos(\theta_i-\theta_j)\rangle,\quad
H_{ij}=\langle\cos(\theta_i+\theta_j)\rangle ,
$$
三种自旋读数都在两标签同向时取。目标是[双端柱体的曲率](../../os/vector/twist.md)。这里给出有限图的无条件恒等式与上界，未证柱体的统一有界性。

## 两个方向

每边选一个参考方向，净出量取出减入。按 $\exp(J_e\cos\nabla_e\theta)$ 的有向幂级数展开，仅要求内点净出量为零。以 $Z(0)$ 归一化，记单份流的净左标签出量为 $I$，有向净流为 $I_e$，重数为 $k_e$。则 $Z(t)/Z(0)=\mathbb E e^{itI}$，$T=\mathbb E I^2$。记
$$
j_e=\mathbb E I I_e .
$$
这就是把源和原图同时计边时的相位曲率交叉项。$j$ 在内部守恒，从 $L$ 到 $R$ 的净流为 $T$。

取**两份同样固定同向标签**的独立流，全部边按总重数 $m_e$ 逐边均匀编号。与[无限轨道的两个方向](../../continuity/current.md)一样，以 $A$ 记原方向，$D'$ 在第一份流上取 $A$，在第二份流上取 $-A$。这里标签边在两份里都有，因而给定 $m$ 后 $A,D'$ 是相互独立、内点守恒的均匀定向。记 $N_b(m)$ 为内点净出量 $b$ 的定向数，标签没有限制。每个指定编号的双向构形质量为
$$
W(m)=Z(0)^{-2}\prod_e\frac{(J_e/2)^{m_e}}{m_e!},
\qquad
\mathbb P(m)=W(m)N_0(m)^2 .
$$
本文所有矩与逐项微分均可用有限图指数级数的绝对收敛保证。内点把 $A$ 入箭头与出箭头独立均匀配对，标签处不配对。记 $\pi$ 为其无向半边配对，$I_A=I^{(1)}+I^{(2)}$。给定 $m,\pi$，各闭圈和各标签间开迹的定向分别是独立公平的。这包括从同一标签出发又回到该标签的开迹。

令 $N$ 计从 $L$ 到 $R$ 的开迹数，不区分方向。则
$$
\mathbb E N=2T,\qquad
\mathbb E (\cos t)^N=(Z(t)/Z(0))^2.
\tag{1}
$$

## 单副本方向与路径占据

对每一份有编号的边 $e,l$，写
$$
b_{e,l}(m)=\mathbb E[I_A A(e,l)\mid m],\quad
p_{e,l}(m)=\mathbb P(e,l\text{ 在到达标签的开迹上}\mid m).
$$
$b$ 是在真正跨标签的开迹上的有向通行概率差。确实，先给定 $\pi$，只要这条边所在轨道不从一个标签到另一个标签，乘积的条件均值即为零。若跨标签，均值就是把这条开迹按 $L$ 到 $R$ 定向后该副本的符号。因此 $|b_{e,l}|\le p_{e,l}$。同一边上各编号的条件值相同。

对于内边 $e=(i,j)$ 有
$$
\boxed{\begin{aligned}
\mathbb E\sum_{l\le m_e} p_{e,l}&=2J_e M_i M_j,\qquad
\mathbb E\sum_{l\le m_e} p_{e,l}^2=2J_e H_{ij},\\
\mathbb E\sum_{l\le m_e} b_{e,l}&=2 j_e,\qquad
\mathbb E\sum_{l\le m_e} b_{e,l}^2=2J_e\partial_{J_e} T .
\end{aligned}}
\tag{2}
$$

**证明。** 将顶点用作电荷，删去一个选中的编号，所得图为 $k=m-\mathbf e$。记 $n_-=N_{-i+j}(k)$，$n_+=N_{-i-j}(k)$。先固定原箭头沿参考方向，则 $N_0(m)=2n_-$。把删去的箭头看成两条断头，仍留在 $i,j$ 参加配对。若它原属闭圈，则两断头沿其余部分相连。若原属开迹，则两断头分别到标签。第二种情形沿 $j$ 那一臂反转，包括断头，不改变合格无向配对和逐点阶乘。反转后两个断头同为向外，不可能彼此相连，故任一同号构形均能反向恢复。得
$$
p_{e,l}=n_+/n_- .
$$
当 $n_-=0$ 时还有 $n_+=0$，此类图没有质量。

对任意内点电荷 $a,b$ 同奇偶，和差双射给
$$
\sum_k W(k) N_a(k)N_b(k)
=\langle e^{-i(a+b)\cdot\theta/2}\rangle
 \langle e^{-i(a-b)\cdot\theta/2}\rangle .
$$
代入 $(a,b)=(-i-j,-i+j)$ 和 $(-i-j,-i-j)$，用 $m_eW(m)=(J_e/2)W(k)$ 得 (2) 第一行。第二行的左式来自独立两份净流的协方差。令 $I_{D'}=I^{(1)}-I^{(2)}$，则
$$
I_A I_{D'}=(I^{(1)})^2-(I^{(2)})^2,\qquad
\sum_{l\le m_e} A(e,l)D'(e,l)=k_e^{(1)}-k_e^{(2)} .
$$
两式相乘再取期望，先给定 $m$ 用两个定向独立性，得到左侧相应的条件平方。直接用两原流独立性则得 $2\operatorname{Cov}(I^2,k_e)=2J_e\partial_{J_e}T$。这是[单位流温度微分](../../infrared/sharpness/flow.md)在固定标签扭转上的对应式。证毕。

## 对角与端点分布

对于 $n_+>0$，在删边的同号扇区作均匀定向与断头配对。令 $d_e(k)$ 为 $i$ 断头臂到达 $L$ 的概率减去 $j$ 断头臂到达 $L$ 的概率。删边反向还给出 $b_{e,l}=p_{e,l}d_e(k)$，故
$$
\frac{j_e}{J_e}=\sum_k W(k)n_-n_+ d_e(k),\qquad
\partial_{J_e}T=\sum_k W(k)n_+^2 d_e(k)^2 .                         \tag{3}
$$
特别有
$$
0\le\partial_{J_e}T\le H_{ij}\le M_i M_j,\qquad
(j_e/J_e)^2\le G_{ij}\partial_{J_e}T.                               \tag{4}
$$
最后一步的权为 $G_{ij}$，不能直接换成 $H_{ij}$，因为 (3) 两处对端点偏向的平均并非同一个测度。单独的 $|j_e|\le J_e H_{ij}$ 见[带电容量](../../lee/phase/flow.md)。

还可区分一侧标签。写 $u,v$ 为 $L,R$ 在内点的边耦合总和向量，$U_i=\sum_a u_a\langle\sin\theta_i\sin\theta_a\rangle$。定义 $P_i$ 为按 $W(k)n_-n_+$ 对 $i$ 断头臂到达 $L$ 的概率求和，$P_j$ 同理。则
$$
P_i-P_j=j_e/J_e,\qquad P_i+P_j=U_iM_j+U_jM_i.                          \tag{5}
$$
第一式是 (3)。第二式在
$$
\frac{Z(t)^2}{Z(0)^2}\langle z_i\rangle_t\langle z_j\rangle_t
$$
中对 $t$ 微分并除以 $\mathrm i$。方向 $A$ 带 $-i-j$ 内点源，$D'$ 带 $-i+j$ 或相反内点源。只有两条断头臂贡献平均左标签出量，其余开迹定向公平。原自旋的微分则用 $Z'(0)=0$ 与 $\partial_t\langle z_i\rangle_t|_0=\mathrm i U_i$。

## 连续性与尺度代价

若统一改变一批内边的耦合 $J_e\mapsto e^s J_e$，在 $s=0$ 的导数为
$$
\frac12\mathbb E\sum_{e\text{ 在该批}}\sum_{l\le m_e} b_{e,l}^2
\le\sum_{e=(i,j)\text{ 在该批}} J_e H_{ij}.
$$
如果这些内边处于距边界 $r$ 的中央区域，后者至多是边数乘以 $\beta(m^+_{r-1})^2$，可用内含立方体上的正边界比较。由[齐向磁化连续性](../../continuity/current.md)，在磁化阈值此导数每条边的平均趋零。对于三维比例柱体，中央固定宽度截面仍有 $O(r^2)$ 条边，因而该结论本身没有给出 $T$ 的一致上界。
