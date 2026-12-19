# 同侧镜面行列式的最近邻反例

## 结论

左半图为 $H$，右半图为镜像 $H^*$，只在指定的 $x\in H$ 和对应的 $x^*$ 之间接同址镜边。所有边都是有限强度的铁磁 XY 边，零场、自由边界，记 $G_{ij}=\langle z_i\bar z_j\rangle$、$z_i=e^{\mathrm i\theta_i}$。同在左侧的 $a,b$ 满足[整面绝对通量界](wall.md#所有坐标面的绝对通量)
$$
\mathcal T(a,b)=
\sum_x J_x\left|\left\langle
\sin(\theta_a-\theta_b)\sin(\theta_x-\theta_{x^*})
\right\rangle\right|
\le G_{a b^*}.
$$
若能利用两端接近，再将右边换成下列镜像 Gram 行列式的平方根，就有希望在远处多获得一次离散差分，
$$
\mathcal D(a,b)=
G_{a a^*}G_{b b^*}-G_{a b^*}^2 .
$$

下文证明对每个固定 $0<\beta<\infty$，有一列三维最近邻格的有限镜像对称**子图**，所有已取的边强度均为 $\beta$，$a,b$ 是同侧相邻格点且相邻边也在图中，跨面仅有两条同址镜边，使
$$
\boxed{\qquad \mathcal D(a,b)>0,\qquad
  \mathcal T(a,b)/\sqrt{\mathcal D(a,b)}\longrightarrow\infty .\qquad}
\tag{1}
$$
这些是稀疏子图，允许相邻格点之间未选取某些边。没有给出三维全格自由极限的反例。此处的端头均在镜面**同侧**，也没有否定[对镜端头的角流强式](rail.md)。

反例的机制是使两个单自旋在镜边端角给定后具有几乎相同的条件均值，仍保留两自旋相对角的有向响应。先用任意二端网络构成四个循环排列的单元，最后把所有网络具体做成等耦合格路。

## 二端网络与四个单元

下文用大写字母 $A,B,C$ 同时表示顶点和对应的单位二维向量，$s_x$ 表示 $x$ 处自旋。积分掉某个二端网络的内部后，把角差核的零次 Fourier 系数归一为一。记其一次系数为 $p$，则核为
$$
1+2p\cos\theta+O(p^2) \qquad (p\to0)
\tag{2}
$$
且余项只含绝对频率至少二的模式。事实上由[二端角分解](../lee/phase/angle.md)和[傅里叶系数对数凹](../lee/spectrum.md#傅里叶系数与凸性)，第 $k$ 次系数在 $[0,p^k]$ 内，$k\ge1$。由此 (2) 在所有角度和网络上一致。下面所用串并联格路也可直接由 Bessel 系数和卷积得到这一估计。

令
$$
b_j=I_j(\beta)/I_0(\beta),\qquad t=b_1,\qquad 0<b_2<t^2<1 .
$$
$k$ 步无分支格路的各次谐波为 $b_j^k$，因为串接使谐波逐项相乘。单边严格不等式见[梯图的 Bessel 计算](injection/ladder.md#图和参数)。

左半图在镜面旁有两个点 $x,y$，右半相应为 $x^*,y^*$。跨面边 $xx^*,yy^*$ 各一条。左半内部的连接如下，右半全部复制。

* 直接用一条固定长度 $l_0$ 的格路连接 $x,y$。在内部放四个点 $A_i$，$i\in\mathbb Z/4$，相邻 $A_i,A_{i+1}$ 各接一条单边，构成单位正方形。取 $a=A_0,b=A_1$。
* 对每个 $i$，另置 $B_i,C_i$，从 $x$ 到 $B_i$、从 $y$ 到 $C_i$ 各接一条同长度 $l$ 的格路。取一条从 $B_i$ 到 $C_{i+1}$ 的较长格路，四条长度相同，记一次系数为 $\lambda$。这里的 $i+1$ 指定同一个绕环方向。先选定充分小的 $\lambda>0$，以后不再改变。
* 每个 $A_i$ 接到 $B_i,C_i$ 的两个二端网络称为弱连接。八个弱连接的一次系数均为 $\epsilon(1+o(1))$，$\epsilon\to0$。二端网络间只共用指定的端点。

## 条件角流的首项

固定左半的 $s_x,s_y$，令 $\phi=\theta_x-\theta_y$。在去掉八个弱连接后，四组 $(B_i,C_{i+1})$ 条件独立同分布。写 $m_B,m_C$ 为其中一组的两个均值，$M_\phi$ 为其交叉协方差矩阵，第一指标属 $B$。当 $\lambda=0$ 时，两自旋分别以 $x,y$ 为极轴，协方差为
$$
\Sigma_x=q\mathbf1+\Delta s_xs_x^{\mathsf T},\qquad
\Sigma_y=q\mathbf1+\Delta s_ys_y^{\mathsf T},\qquad
q=\tfrac12(1-b_2^l),\quad \Delta=b_2^l-t^{2l}<0 .
$$
由 (2) 和独立性，
$$
M_\phi=2\lambda\,\Sigma_x\Sigma_y+O(\lambda^2).
\tag{3}
$$
确实，求一阶时把两端先按未耦合均值中心化，接入 $2\lambda B\cdot C$ 后两侧二阶矩相乘。新的均值变化对该中心化协方差只贡献二次误差。

现在对给定的全体 $A$ 积掉每组 $(B_i,C_{i+1})$。先设八个一次系数都等于 $\epsilon$。每组在对数权中给出的两点项为
$$
4\epsilon^2 A_i^{\mathsf T}M_\phi A_{i+1}.
\tag{4}
$$
这是两个线性项的协方差。其余至二阶的各项都只依赖某个单点 $A_i$。若八个网络内核相同，则所有单点项在每个 $i$ 上都相同。若只保证一次系数为 $\epsilon(1+o(1))$，也可使用 (4) 并附加 $o(\epsilon^2)$ 误差。此外，一阶单点项为
$$
2\epsilon\sum_i A_i\cdot(m_B+m_C)+o(\epsilon).
$$
二阶单点项即使各不相同，也不会对环流至二阶的结果产生贡献。为见此点，记
$$
s_i=\sin(\theta_{A_i}-\theta_{A_{i+1}}),\qquad S=\sum_{i=0}^3s_i,
$$
令 $\langle\cdot\rangle_{\square}$ 表示只有四条环边的无场模型。给定任一个 $A_j$ 后，$\langle s_i\mid A_j\rangle_{\square}=0$，因整体旋转使其为常数，反射使常数为零。故任意单点项的一次插入均为零。两个一阶单点项的乘积只需保留共同的主项，主项的平方在反转环的方向下不变。取交换 $A_0,A_1$ 的环反射可知其与 $s_0$ 的配对为零。相同反射也消去 (4) 中的对称矩阵部分求和。有限点的一致有界展开保证这些误差都可在积分中使用。

对任意实二维矩阵 $M$，$A_i^{\mathsf T}(M-M^{\mathsf T})A_{i+1}/2$ 等于 $(M_{21}-M_{12})s_i/2$。由 (3)，
$$
\frac{(M_\phi)_{21}-(M_\phi)_{12}}2
=\tfrac12\lambda\Delta^2\sin(2\phi)+O(\lambda^2).
$$
由于 $\langle s_0 S\rangle_{\square}=\langle S^2\rangle_{\square}/4>0$，得到
$$
\langle s_0\mid\theta_x,\theta_y\rangle
=\epsilon^2\langle S^2\rangle_{\square}
\left[\tfrac12\lambda\Delta^2\sin(2\phi)+O(\lambda^2)\right]
+o(\epsilon^2).
\tag{5}
$$
严格正的方差可取绕环相差四分之一圈的一组角及其邻域验证。$O(\lambda^2)$ 与 $o(\epsilon^2)$ 对端角一致，先选 $\lambda$ 再让 $\epsilon$ 趋零。

## 跨面的读数不消失

在 (5) 中乘 $\sin(\theta_x-\theta_{x^*})$ 再取期望。首项只须在 $\lambda=\epsilon=0$ 的端角律下计算，带来的改动属于原来的误差。当两参数为零，$x,y$ 的同侧格路给出角核 $D(\phi)$，另一半串路 $x,x^*,\ldots,y^*,y$ 给出角核 $F(\phi)$。二者 Fourier 系数分别为 $b_j^{l_0}$ 和 $b_j^{l_0+2}$。对 $x$ 处第一条跨面边的端角求导，所需的未归一化期望等于
$$
-\frac1\beta\int\sin(2\phi)D(\phi)F'(\phi)\,\frac{d\phi}{2\pi}>0 .
$$
因为对每个 $j\ge1$，
$$
\int\sin(2\phi)\sin(j\phi)D(\phi)\,\frac{d\phi}{2\pi}
=\tfrac12(b_{|j-2|}^{l_0}-b_{j+2}^{l_0})>0.
$$
因此取固定足够小的正 $\lambda$ 后，在所有充分小的 $\epsilon$ 上第一条镜边已给出 $\mathcal T(a,b)\ge c\epsilon^2$。

## Gram 行列式

设 $f_i(\theta_x,\theta_y)=\langle z_{A_i}\mid \theta_x,\theta_y\rangle$，左右两半条件均值分别只依赖本侧的端角。若弱连接的网络完全相同，循环置换保持 $x,y$ 不动，故 $f_i$ 与 $i$ 无关，行列式直接为零。这个有限图例已经表明，即使 $a,b$ 间有一条直接边，单靠同址镜边和铁磁性不能给出所求估计。为保留立方格的二分性，再用下面的近似。

把 $m_B,m_C$ 也看作复数。仅 (2) 中的一次模对条件均值的一阶项有贡献。若来自 $A_j$ 的两条弱连接的一次系数分别为 $p_j,q_j$，则
$$
f_i=\sum_{j=0}^3 G^\square_{ij}(p_j m_B+q_j m_C)+O(\epsilon^2).
\tag{6}
$$
这是因为 $2\langle z_{A_i}(A_j\cdot m)\rangle_{\square}=G^\square_{ij}m$。故 $f_i=O(\epsilon)$、$f_0-f_1=o(\epsilon)$。

给本侧端角函数赋内积 $\langle f,g\rangle_* =\mathbb E[f(\theta_x,\theta_y)\overline{g(\theta_{x^*},\theta_{y^*})}]$。其严格正定性来自两条跨面边的严格正 Fourier 系数，具体地，把单侧有效权并入 $f,g$，所得 Fourier 分量按 $I_j(\beta)I_k(\beta)>0$ 加权求内积，再除以总配分函数。单侧有效权处处为正。由条件独立，$G_{A_i A_j^*}=\langle f_i,f_j\rangle_*$。于是
$$
\sqrt{\mathcal D(a,b)}\le\|f_0\|_*\|f_0-f_1\|_*=o(\epsilon^2).
$$

为使行列式严格正，取 $\rho\downarrow0$、$\epsilon=o(\rho)$，让 $p_0=\epsilon(1+\rho+o(\rho))$，其余七条为 $\epsilon(1+o(\rho))$。由 (6)，
$$
\frac{f_0}{\epsilon}\longrightarrow
\left(\sum_j G^\square_{0j}\right)(m_B+m_C),\qquad
\frac{f_0-f_1}{\epsilon\rho}\longrightarrow (1-G^\square_{01})m_B .
$$
极限在端角上一致，内积也趋向 $\epsilon=0$ 的相应内积。当 $\lambda=0$ 时，$m_B=t^l z_x,m_C=t^l z_y$，这两个函数线性无关。因此对固定充分小的 $\lambda>0$，极限的两个向量仍线性无关。得到 $\sqrt{\mathcal D(a,b)}\asymp\epsilon^2\rho>0$，结合 (5) 即得 (1) 的发散。

## 在三维格路中调整奇偶

固定 $\beta$。在一条单边旁并联一条长 $2L+1$ 的格路，记所得二端一次系数为 $t_L$。则 $t_L>t$ 且 $t_L\to t$。确实，长路的首项为 $2t^{2L+1}\cos\theta$，其余非常数项为 $O(t^{4L+2})$。用它乘单边角密度，归一化后的余弦均值增加
$$
2t^{2L+1}\operatorname{Var}_{\beta}(\cos\theta)+O(t^{4L+2}),
$$
对充分大 $L$ 严格为正。以下取这样的 $L$，记 $w_L=\log(t_L/t)>0$，$\rho=\sqrt{w_L}$。

八条弱连接的基本格路按各自端点的奇偶，取长度 $N$ 或 $N+1$，$N$ 为充分大的偶数。目标是 $\epsilon=t^N$。在每条较长路上，选取最接近 $\log(1/t)/w_L$ 的整数个不同单边，分别并联上述迂回路。串接使首谐波相乘，故这些连接都达到 $\epsilon(1+O(w_L))$。在 $A_0 B_0$ 链上再选取最接近 $1/\sqrt{w_L}$ 的整数个不同单边作同样处理，得到 $\epsilon(1+\rho+O(w_L))$。取 $N$ 大于所需单边数的十倍并使 $\epsilon=o(\rho)$ 即满足前节全部要求。

说明格路布置。镜面取第三坐标 $1/2$，左半为第三坐标不大于零的格点。$x,y$ 在第零层，取相同奇偶且充分远，各使用四条切向边与一条向内法向边接出，余下一条向外法向边通到各自镜像。$A_i$ 位于内部的一个单位正方形上，各预留一条向上和一条向下的半边接 $B_i,C_i$。$B_i,C_i$ 位于内部的不同格点，取全部同奇偶。因而 $x,y$ 到相应点的八条固定格路可取同一长度 $l$，四条 $B_i C_{i+1}$ 也可取同一长度。

具体可在有限厚度内先将各点沿不同坐标方向接出，正方形的向上和向下接线各沿四个互离方向向外散开。给八条弱连接分别安排一对通至底层的引线，出口分配在八个互不相同的第一坐标平面内。做这些连接和其余固定格路时只需嵌入有限条互不相交的细分路径。可先在实三维中用互不相交的有理折线连接已分开的端口，再放大偶数倍并在各自的互离细管内以格路近似，保留各顶点附近预设的格路。正方形本身保持单位边长，把相应的八条引出路径延长至外侧放大后的端口即可。各条需要调整长度的固定格路可预留互离的向下引线对，在各自的竖直窄条内往返，每多走一层增加两步。这些窄条的第一坐标与弱连接所用的八个平面不同。因此可先选定 $l_0,l$，再选定足够大的 $B_i C_{i+1}$ 路长。

在每个弱连接的专用平面上，两个出口的第二坐标可取为 $0$ 与 $-2$。从出口向下沿直线接到同一深度后用两条格边横接，深度可以逐条调整，故可达到上述给定的 $N$ 或 $N+1$。在第二坐标为零的下行段上，每隔至少两步可选一条边，向第二坐标正向伸出 $L$ 步、下降一步、返回 $L$ 步，即为指定的 $2L+1$ 步并联路。各次迂回的高度层互不重叠，各条弱连接又处在不同第一坐标平面，故没有共享内点。取整套图的镜像并添回两条跨面边即可。所有未画出的边始终不使用，故这里只断言最近邻子图的结论。
