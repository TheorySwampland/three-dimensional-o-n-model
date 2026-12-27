# 一张真面同侧带二荷的磁矩

**研究推导，待复核。** 在[楔形的两次反射](wedge.md)中改用磁腿，把一枚二荷留在报告盒与第一面相同的一侧。平方和先在第一面展开，再用第二面分离二荷和任意长的磁词。这样每个格点位置只需在两个镜像处同时计费。[反侧预测](../matched/remote.md)只需在最初就给第一面时的条件独立，这里的二荷与报告给定第一面后仍可相关。

## 几何与矩列

三维最近邻零场单位球面，固定有限 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)先取该温度的周期热力学极限。用[宽纪录](../fock/cumulant.md#结论)的记号，
$$
  n=R^3,\qquad U_i=\sqrt{2/(ng_R)}\,s_i,\qquad X_i=\sqrt n\,U_i .
$$
取 $3/2<\rho<2$ 的二荷纪录 $R$。两张坐标面为 $x=0,y=0$，反射分别为 $\theta,\varsigma$，条件期望为 $\Pi,\Pi_y$。可将第一面的负侧全给出。读数盒 $D$ 位于 $x\ge aR,\ y\le-aR$，根 $o$ 在 $x,y\ge aR$，允许随 $R$ 变化，$a>0$ 固定。$D$ 是固定有界长方体的 $R$ 倍，根也只在有界的定标区域取。令
$$
  Q=b_R^{-1}s_o^\top Hs_o,\qquad H=H^\top,\quad
                   \operatorname{tr}H=0,\quad \|H\|_{\rm HS}\le1 .
$$
所有矩阵为实，$U=U_D$ 保留全部实轴，$A=\mathbb E UU^\top$。有
$$
 \boxed{\qquad
       F_k=\Pi\!\left[Q{:}U^{\otimes k}{:}_A\right],\qquad
                 \mathbb E\|F_k\|_{\rm HS}^2\le C^{k+1}k!
                   \quad(k\ge0).
       \qquad}                                                      \tag{1}
$$
冒号按 $\exp(z^\top U-z^\top Az/2)$ 取导。仅此式不需磁场 Wick 反设 W。把 $Q$ 换成 $X_o$ 的任一实轴也成立。

以下加 W，沿[分离磁链](../duplicate/mixed.md#混色的分离极限)的共同子列取极限。令
$$
 \begin{gathered}
        m=\Pi U,\quad p=\Pi X_o,\quad B=\mathbb E mm^\top,\quad
        C_0=A-B,\quad J=\mathbb E[X_oU^\top]-\mathbb E[p m^\top],\\
        Q_0=\Pi Q,\qquad
        \Theta=Q_0-\frac{\alpha}{2}p^\top H p .
 \end{gathered}
$$
用同一格距的协方差。$J$ 对应给定第一面后的高斯交叉协方差，在本几何一致有界于 Hilbert–Schmidt 范数。定义参照矩列为下式在 $z=0$ 的各阶导数，
$$
   F^*(z)=
   \left[\Theta+\frac\alpha2(p+J z)^\top H(p+J z)\right]
              \exp\{m^\top z-z^\top Bz/2\}.
$$
$Q$ 换成 $X_o$ 的一个分量时，方括号换成 $p+J z$ 的相应分量。则
$$
 \boxed{\qquad
           \mathbb E\|F_k-F_k^*\|_{\rm HS}^2\longrightarrow0
                               \qquad(k\text{ 固定}).
       \qquad}                                                      \tag{2}
$$
这不需 $g_R/b_R$ 有上界，也不要求在原格求和前把真二荷自己当作磁平方。特别第一面上的 $\Theta$ 不预先删去。

## 先把平方和放在第二面后面

记 $W_{\boldsymbol i}$ 为 $k$ 次 Wick 张量的一项，指标包括实色。对任一标号表集合 $\mathcal D$，令
$$
                V=\sum_{\boldsymbol i\in\mathcal D}
                           W_{\boldsymbol i}\theta W_{\boldsymbol i}.
$$
由[真面 Markov 性](../../ising-ii/plane.md#整层-markov-性)，
$$
 \begin{aligned}
    \sum_{\boldsymbol i\in\mathcal D}
                   \|\Pi(Q W_{\boldsymbol i})\|_2^2
       &= \mathbb E[Q\,\theta Q\,V]\\
       &\le \|\Pi_y(Q\,\theta Q)\|_2\,\|\Pi_y V\|_2 .
 \end{aligned}                                                       \tag{3}
$$
为估计 (3) 的左侧，先在取平方以前将 $H$ 在本征基中拆成两轴平方差的有界线性组合，各自完成 (3) 再用三角不等式。因此每一份的首因子平方均是同一平面的四象限二荷四点，由[同号逐腿上界](../twoplane/envelope.md#分离多点)为 $O_a(1)$。磁点版本直接用磁 Wick 上界。

次因子平方再按 $y$ 反射，
$$
 \|\Pi_y V\|_2^2
    =\sum_{\boldsymbol i,\boldsymbol j\in\mathcal D}
       \mathbb E\big[W_{\boldsymbol i}\varsigma W_{\boldsymbol j}\,
                  \theta(W_{\boldsymbol i}\varsigma W_{\boldsymbol j})\big].
                                                                    \tag{4}
$$
这里 $\boldsymbol i,\boldsymbol j$ 各自求和。尤其不是把一枚格点同时指定在四处。右式是 $D\cup\varsigma D$ 上 $2k$ 枚磁腿的第一面预测平方和的一部分，排序分别在两个盒内作。

说明 (4) 的计费。用[整层 Wick 平方和](../fock/layer.md#同一份标号表)，在 $D,\varsigma D$ 内分别定最近邻和互指对，镜像侧用同样的块。各盒之间的边权至多 $C_a$，内部仍用 $K_{ij}=(R/(1+|i-j|_\infty))^\rho$。在该页 (4) 的 $L_i$ 中可加 $C_a k$，包括其它盒的全部标号。因此块间总和仍为 $O(k)$，且[块谱 (1)](../fock/pencil.md#结论)允许只在四个盒子各自内部收缩。把新增的 $C_a k$ 作根权。改去二圈以后，每盒含 $m$ 个根的箭头表在计入见证点后至多 $C^k k!/m!$，积分至多 $C_a^k k^m$。在 $m$ 上求和只多 $e^k$。两盒合计得到
$$
                     \|\Pi_y V\|_2^2\le C_a^{2k}(k!)^2 .
$$
这就给出 (1)。另在 $k$ 固定时，可对 (4) 中用 $n^{-1}$ 倍位置计数的积分核取一个固定的 $1+\epsilon$ 次幂，仍有一致界。只须 $(1+\epsilon)\rho<2$，此时[三边卷积](../fock/layer.md#每个非根标号保留薄层幂)仍成立。故 (3) 在 $\mathcal D$ 中有两枚标号靠近时有一致小尾。此论证也允许一枚位置限于体积趋零的集合。

## 用带内的测试识别真面变量

为证 (2)，先对每个固定光滑磁窗 $f$ 测试所有槽。写 $U(f)=n^{-1}\sum f(i/R)\cdot X_i$，把 $F_k$ 对 $f/\sqrt n$ 的张量幂作收缩。以下用指数记号表示固定 Taylor 系数，$V(f,f)$ 是 $U(f)$ 的极限方差，$B(f,f)$ 是 $m(f)=\Pi U(f)$ 的极限方差。用极限二点写 $J_f=G(o,f)-G(\theta o,f)$，根在连续公式中按 $o/R$ 的极限读。须保留向量颜色。沿任意子列先对根取聚点。令
$$
 \begin{aligned}
   E_f(z)&=\exp\{zU(f)-z^2 V(f,f)/2\},\\
   M_f(z)&=\exp\{z m(f)-z^2 B(f,f)/2\},\\
   R_f(z)&=\Theta+\tfrac\alpha2(p+zJ_f)^\top H(p+zJ_f).
 \end{aligned}
$$
若用磁点，把 $R_f(z)$ 换成 $p+zJ_f$ 的相应分量。这里 $p,\Theta,m$ 在格上读时保留原格变量，在极限期望中取其联合极限。

取 $s$ 严格介于零和根的 $x$ 坐标之间，另选 $g$ 紧支于 $0<x<s,\ y<-a/2$。先有
$$
        \Pi E_g(w)\simeq M_g(w),\qquad
        \Pi[Q E_g(w)]\simeq R_g(w)M_g(w) ,                          \tag{5}
$$
其中 $\simeq$ 表各固定系数的 $L^2$ 误差趋零。第一式用[条件磁场](../positive/mirror.md)。第二式在 $s$ 面先预测根，分成该面上的余项和磁预测的平方。余项用[余项的反射内积](../frame/predict.md#所需的反射内积)和[带内消去 (3)](../frame/strip.md#命题)。磁预测平方与 $E_g$ 一起用[有序预测增量](../positive/mirror.md#有序平面之间的增量)给出的条件高斯矩，交叉收缩为 $J_g$，自身收缩为标量色阵所以去迹后消失。磁点同理只用一次条件高斯矩。此处不要求 $f$ 也在开带内。

对 $f$ 支在 $D$、$g$ 为上述带内窗或另一份 $D$ 内窗，有
$$
 \begin{aligned}
  \mathbb E\{\Pi[Q E_f(z)]\,\Pi[Q E_g(w)]\}
        &\longrightarrow
             \mathbb E[R_f(z)M_f(z) R_g(w)M_g(w)],\\
  \mathbb E\{\Pi[Q E_f(z)]\,\Pi E_g(w)\}
        &\longrightarrow
             \mathbb E[R_f(z)M_f(z) M_g(w)] .                        \tag{6}
 \end{aligned}
$$
把第二因子放到 $x<0$。磁窗都在 $y<-a/2$，故可将两枚根先投到 $y=0$，对于两轴平方差，其平方矩由 (3) 首因子控制。本节和下一节都可先对同一份两轴平方差作证，最后由 (2) 对 $H$ 的线性和三角不等式合并。磁槽逼近对角时先在磁词内删去，误差按 Cauchy 与[磁窗近对角估计](../offdiagonal/window.md)趋零，再用分离磁链。展开固定系数时，磁腿参与的连通块全部与磁高斯及形式二次型相同。没有磁腿而连接两根的额外部分只给
$$
       \frac{\operatorname{tr}(H^2)}4
           \big(K(o-\theta o)-2\alpha^2G(o-\theta o)^2\big).
$$
这恰为[余项的条件二阶矩](../frame/predict.md#结论)，且余项给定所有 $m$ 后的均值为零。余下高斯配对可先在各侧给定共同预测，侧内协方差为 $V-B$，所以每份的收缩正给 $R_f M_f$ 或 $M_f$。这说明了 (6)。

在 $m$ 的高斯空间内，所取 $g$ 的预测线性张成稠密。事实上与它们正交的向量，对任意 $x\in(0,s)$ 的横向预测核作配对是实解析函数，由正 Yukawa 谱中的 $e^{-x\omega}$ 和 Cauchy 即得。它在 $y<-a/2$ 为零，故在整个横面为零，再用[开带的稠密性](../frame/strip.md#两端预测的联合逼近)。于是 $M_g$ 的各阶张成全部有限混沌。再用 (5) 的第二项减去已知的磁多项式，可测到 $\Theta$ 乘全部有限混沌，相应逼近由余项的条件二阶矩保证。

具体地，对 $R_f M_f$ 的每个固定系数，先在极限中用有限个 (5) 右侧的系数逼近，再在格上用相同系数。$p,m,\Theta$ 的联合收敛与高矩使同一逼近误差的二阶范数收敛。由 (5)、(6)，$\Pi[Q E_f]$ 与这些逼近量的内积均收敛到所需值，自身范数则取 (6) 中 $g=f$。这就给出 $\Pi[Q E_f]\simeq R_fM_f$。极化后任意有限槽窗均成立。

## 放回整张位置表

将各张量的位置还原为定标空间中的阶梯核，逐槽使用 $n^{-1}$ 倍计数。$F_k^*$ 的各槽在固定阶矩下一致有界，在平均平方下可用任意细格胞的逐槽平均逼近，依据是跨面核、从根到盒的核都在固定正距，以及 $p,m,\Theta$ 的高矩。$F_k$ 的平均平方范数由 $x$ 反射直接取到两根及两侧同位置磁腿的矩。在互异定标位置以分离磁链逐点取限，结果按 (6) 的配对计算恰为参照表的平方范数。逼近对角的区域可按 (4) 后的一致小尾去掉。故两表的平均平方范数有同一极限。逐槽的有限格胞投影由上节的光滑窗比较取得均方逼近，换成格胞窗可用 (1) 及 Cauchy。与全范数比较后得 (2)。
