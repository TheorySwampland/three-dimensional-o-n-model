# 端口上的球面梯度与有符号四阶检验

固定 $N\ge2$，写 $n=N-1$。任取零场铁磁有限图，固定若干端点方向 $p_i$，积分其余自旋。所得对数配分记为 $F$，用[端点 Gram 延拓](angle-four.md#四分量下正交两平面的反号)记
$$
 \lambda_{ij}=\partial_{c_{ij}} F,\quad
 \mathcal D=-D^2_cF,\quad
 T(u,v)_{ij}=(u_i-u_j)(v_i-v_j),\qquad c_{ij}=p_i\cdot p_j .
$$
偏导均在全同向处求，$c$ 只用无序异点对。下文缩写 $\delta u=u_i-u_j$，令
$$
 \begin{aligned}
  \Lambda &=\sum_{i<j}\lambda_{ij}(\delta u)^2(\delta v)^2,\\
  B&=\sum_{i<j}\lambda_{ij}(u_i^2+u_j^2)(\delta v)^2,\\
  C&=\mathcal D(T(u,u),T(v,v)),\qquad
  D=\mathcal D(T(u,v),T(u,v)).
 \end{aligned}
$$

**必要条件。** 若这一维数所有图上均有[有符号四阶矩阵](variance-turn.md)非负，则对所有端口图及任意实列 $u,v$，
$$
       \boxed{\quad
           \mathcal R(u,v)=(n-2)B+2\Lambda-n C-2D\ge0 .
          \quad}                                                     \tag{1}
$$
允许两列支撑重叠。取 $u=\mathbf1$，左端为 $2(n-2)\sum\lambda_{ij}(\delta v)^2$。故该检验在 $N=2$ 时直接导出反例，在 $N=3$ 时给出恒等的零方向。这个临界维数与[球面热核环的差分](../../dimer-hit/cycle-limit.md)一致。以下证明 $N=3,4$ 时若 $v$ 只在一个点区别于共同常数，则 (1) 对所有 $u$ 无条件成立。

## 强短边读出的算子

写 $\nabla_i$ 为 $p_i$ 所在球面的切向梯度，视为 $\mathbb R^N$ 中的向量，$\Delta_i$ 为球面 Laplace 算子。定义
$$
     \mathcal L_u F=\sum_i u_i^2\Delta_i F
                   +\sum_{i\ne j}u_i u_j\nabla_i\cdot\nabla_j F .
$$
现在将原来的端点变成内自旋 $s_i$，每个另受强场 $L p_i$。记这张图中 $L\sum_i u_i s_i$ 的迹方差为 $V_L$，$\gamma_L$ 为单点强场 $L$ 下的轴向均值。则
$$
          V_L-L^2(1-\gamma_L^2)\sum_i u_i^2
                  \longrightarrow \mathcal L_u F .                  \tag{2}
$$
收敛连同任意固定阶端角导数成立。

为说明 (2)，先允许不同点有不同场长 $L_i$，令 $F_L$ 为对数配分去掉各点单点强场对数配分后的值，即对 $e^F$ 作独立单点归一化卷积后取对数。对任一光滑 $f$，单点卷积 $P_L$ 满足
$$
       P_L f=f+\frac1{2L}\Delta f+O(L^{-2}),\qquad
                 L^2\partial_L P_L f\longrightarrow-\tfrac12\Delta f .
$$
例如可用[单边强耦合的球面平均](../../dimer-hit/cycle-limit.md#从时间导数回到一条真键)。在固定坐标邻域，由携带场方向的光滑局部旋转把导数移到 $f$ 上即可连同固定阶导数取极限。不同点的卷积交换，所以同时有
$$
 F_L\longrightarrow F,\qquad
 L_i^2\partial_{L_i}F_L\longrightarrow
              -\tfrac12(\Delta_i F+|\nabla_i F|^2).
$$
不同点的一阶场长导数的乘积算子作用于配分或相应的对数混合导数，量级均为 $O(L_i^{-2}L_j^{-2})$。各个向量场的普通梯度算子是
$p_i\partial_{L_i}+L_i^{-1}\nabla_i$。故当 $i\ne j$，
$$
       L_iL_j\operatorname{trCov}(s_i,s_j)
                  \longrightarrow\nabla_i\cdot\nabla_j F .
$$
对角项用
$\mathbb E s_i=(\gamma_{L_i}+\partial_{L_i}F_L)p_i+L_i^{-1}\nabla_i F_L$
和 $|s_i|^2=1$。减去基准项后，极限中的 $|\nabla_i F|^2$ 抵消，余 $\Delta_i F$。取所有 $L_i=L$ 得 (2)。

## 球面微分

设 $p_i(t)$ 在同一平面中转角 $t v_i$。由[迹方差转角判据](variance-turn.md#三种检验等价)，假设给出
$(d/dt)^2\mathcal L_u F|_{t=0}\ge0$。为计算它，记 $A_u=\sum_i u_i\nabla_i$。球面梯度的各环境坐标分量平方算子之和是球面 Laplace 算子，故
$$
 \begin{aligned}
 A_u c_{ij}&=u_i(p_j-c_{ij}p_i)+u_j(p_i-c_{ij}p_j),\\
 \mathcal L_u c_{ij}
       &=-n(u_i^2+u_j^2)c_{ij}+2u_i u_j(n-1+c_{ij}^2),\\
 \mathcal L_u F
       &=\sum_e F_e\,\mathcal L_u c_e
                     +\sum_{e,f} F_{ef}\, A_u c_e\cdot A_u c_f .
 \end{aligned}
$$
这里 $e,f$ 走端点对，最后一式用所选延拓。第二式的交叉项来自两切平面投影之积的迹。沿上述转角，
$$
 \begin{gathered}
 c_{ij}=1-\tfrac12t^2(\delta v)^2+O(t^4),\qquad
 A_u c_{ij}=-t\,T(u,v)_{ij}Y+O(t^2),\\
 \mathcal L_u c_{ij}
 =-n(\delta u)^2+\tfrac12 t^2
       [\,2(\delta u)^2+(n-2)(u_i^2+u_j^2)\,](\delta v)^2+O(t^4).
 \end{gathered}
$$
其中 $Y$ 是单位转动方向。于是所求二阶导数为 (1) 左端。

当 $N=2$，只取两个端点、一条正边、$u=(1,1)$ 与 $v=(1,0)$ 已经使之严格负。按 (2)，取足够大的有限 $L$ 可在两点强场模型违反迹方差转角判据，再经[两组夹角的强边回归](variance-turn.md#从零场矩阵到两组场腿)得到有限四点环上的有符号违例。环上两条相对边一条固定正强度，另一条强度在选定 $L$ 后取充分大，其余两边强度均为 $L$。测试允许在环的四个点取任意实值。未由此得到普通两键协方差的违例。

## 单个活动端点

现在令 $N=3,4$，由缩放和平移 $v$ 可设 $v=e_k$。在 $u$ 上考虑两个二次型
$$
           P=\Lambda-C,\qquad S=\Lambda-C-2D .
$$
它们均半正定。对 $S$，这是[同平面四阶比较](angle-four.md#同一平面的四阶端角响应)，因为用转角列 $u,v$ 对 $F$ 作四阶导得到 $S$。对 $P$，先从 $u$ 减去常数 $u_k$，这不改变 $P$。此时 $u,v$ 的支撑不交。将两组端口分别朝两个正交切向转动，对端点 Gram 变量求导得到混合四阶导数恰为 $P$。确实每个 $c_{ij}$ 的一加一次混合导数为零，二加二次混合导数为 $(\delta u)^2(\delta v)^2$。每条内端场腿均取它所接端点的速度，第二组同号，故由[异切向式 (6)](transverse-four.md#一组速度同号)得非负。直连端点的边只是非负的 $\Lambda$ 项。

写 $\ell=\sum_{j\ne k}\lambda_{kj}(u_k-u_j)$，$s=\sum_{j\ne k}\lambda_{kj}$。还有
$$
                 0\le P(v)\le s,\qquad 0\le S(v)\le s .             \tag{3}
$$
只需 $C(v)=\mathcal D(T(v,v),T(v,v))\ge0$。将其余端点锁在共同方向，把第 $k$ 点在 $(X,Y)$ 平面内转角 $t$。若来自 $k$ 与其余端点的场强列分别为 $a,b$，在这两个方向的内积 $c=\cos t$ 处，对数配分对 $c$ 的导数等于两端直连强度加上 $\langle Z_a Z_b\rangle_t$，其中 $Z$ 垂直于该平面。这只须令两方向各朝 $Z$ 作一次角微分，内积的混合导数为一，单次导数为零。再对 $t$ 求二阶导，得到 $C(v)$，由[式 (5) 的 $T$ 逐项非负](transverse-four.md#一组速度同号)即证 (3)。

用 $P(u,v),S(u,v)$ 记在 $u$ 槽的对称极化。$C,D$ 在此极化后代入 $u,v$ 时相同，故
$$
       2\ell=3P(u,v)-S(u,v).
$$
若 $s>0$，由 (3) 及 Cauchy 不等式得到
$$
       4\ell^2\le s\left(\frac9{n-1}+1\right)((n-1)P(u)+S(u)).
$$
另一方面
$$
    B-\Lambda=2s u_k^2-2u_k\ell\ge-\ell^2/(2s).
$$
因此
$$
  \mathcal R=(n-1)P(u)+S(u)+(n-2)(B-\Lambda)
    \ge \left[1-\frac{n-2}{8}\left(\frac9{n-1}+1\right)\right]
                               ((n-1)P(u)+S(u))\ge0 .
$$
$s=0$ 时 $B=\Lambda=0$，直接用 $P,S$ 即可。这个数值论证也适用于 $n=4$，前提是给定图上同平面与异切向的输入成立。

这里只证明了 (1) 的必要性及上述单点情形，尚未判定多端点变速下的符号。
