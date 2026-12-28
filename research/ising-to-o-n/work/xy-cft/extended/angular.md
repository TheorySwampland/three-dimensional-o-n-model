# 本阶荷块上真空密度的首项和低权标记的条件分布

**原格研究推导，待复核。** 取[真实平面的保球权](../gas/exact.md#结论)、[单枚低权事件](../sixshell/seed.md#一枚的系数)和[分离的多枚标记](../sixshell/merge.md#固定数目的位置)的同一层。$P_n$ 是全格真律及其边缘，$\Pi$ 是时间零整面，$R\asymp d^{-\alpha}$ 个本层字母格胞为一。取[任意固定多个合格方孔](polyhole.md#条件积与总荷)，在 $\Pi$ 上写
$$
      D=(x_1,\ldots,x_m,z),\qquad
      Q_n=P_n(dz)\prod_i P_n(dx_i\mid z),\quad
      f_n=\sqrt{dP_{n,\Pi}/dQ_n}.
$$
采用[顶点编号](vertex.md#单个顶点) $q_n=\sum_i\ell_{i,n}$，荷用加法。极限条件积记 $Q$。$I=\{\chi:c_\chi>0\}$ 共轭封闭，$U=1/a$ 为[共同高度](../sixshell/unit.md)，$\kappa=4\pi/3$。以下取上半空间，荷按该侧制备到达 $\Pi$ 的方向编号；可全体取共轭改用下半空间。

若写 $Z_n\to Z$ 于 $Q_n$ 概率，是指把 $Z_n$ 和 $Z$ 各按任意固定大高度截断后，前者是后者在[物理角图](polyhole.md#条件积与总荷)的二阶强代表。实函数取连续截断。有限个这样的收敛可以合并、施连续函数；分母几乎处处不为零时也可相除。只在一块上说此收敛时，将两边乘该块指标。允许同一余面下取固定有限张孔表，各孔值独立给定余面抽取。在每个顶点边缘为 $Q_n$；全部有限表的联合表示只须对有界单侧磁函数的乘积先按余面投影，见[联合采样 (3)](vertex.md#同一余面上的有限张表)。

## 角振幅

写 $f=\sqrt k$ 为物理真空，$W_\chi$ 为[球内体积平均](../fixed/weight.md#积分与保测变换)，两者都在 $Q$ 图上，后者只在对应荷块上非零。有
$$
  \boxed{\begin{array}{ll}
            f_n\ \longrightarrow\ f & (q_n=0),\\[2pt]
            U f_n\ \longrightarrow\ w_\chi=\kappa c_\chi W_\chi
                                         & (q_n=\chi\in I).
          \end{array}}                                             \tag{1}
$$
两个极限在各自块上均严格正且有限。首行是[真空的原表示](polyhole.md#条件积与总荷)。对第二行，在非磁荷块取物理向量 $\mathbf1_{\{q=\chi\}}$，它在原概率坐标的非负强代表为 $\mathbf1_{\{q_n=\chi\}}/f_n$。对任一 $t>0$ 作[真实截幅 (2)](../gas/exact.md#结论)，再在原格乘回 $f_n$，给出
$$
     \left[\mathbf1_{\{q_n=\chi\}}\min(1,tU f_n)\right]
                  =\mathbf1_{\{q=\chi\}}\min(1,t\kappa c_\chi W_\chi).
$$
这就是 (1)。没有给 $U^2 k_n$ 在该块上的统一一阶上界；右侧 $W_\chi$ 的总平方积分为无穷。

## 给定真面的低权位置

在格胞中心 $p/R$ 标记 $E_p=\{1+z_p\le d^{J_*}\}$，$J_*>1+\rho$ 预先固定。对上半空间内正距的紧长方盒 $A$ 写 $H(A)=\bigcup_{p/R\in A} E_p$，$M_{n,A}(D)=P_n(H(A)\mid D)$。取互离的 $A_1,\ldots,A_j$，定义
$$
       B_{n,A_1\ldots A_j}=U^j f_n P_n\!\left(
                        \bigcap_{l=1}^j H(A_l)\ \middle|\ D\right).
$$
由[分离标记 (1)](../sixshell/merge.md#固定数目的位置)，在 $L^2(Q_n)$ 有
$$
       [B_{n,A_1\ldots A_j}]
          = B_{A_1\ldots A_j}
          = \int_{\prod_l A_l}\Psi(x_1,\ldots,x_j)\prod_l d^3x_l .
                                                                    \tag{2}
$$
$\Psi$ 由正点 $\sum_{\chi\in I}c_\chi\phi_{v_\chi}$ 施于真空给出。特别 $B_A$ 在 $\chi\in I$ 上为 $c_\chi\int_A\psi_{\chi,x}\,d^3x$，其余块取零。于是于 $Q_n$ 概率，
$$
 \boxed{\begin{aligned}
   U M_{n,A}&\to0 &&(q_n=0),\\
   M_{n,A}&\to d_{\chi,A}:=B_A/w_\chi &&(q_n=\chi\in I),\\
   U^{j-1}P_n\!\left(\bigcap_l H(A_l)\mid D\right)
       &\to B_{A_1\ldots A_j}/w_\chi &&(q_n=\chi\in I).
 \end{aligned}}                                                     \tag{3}
$$
在中性块，$j$ 枚的正确倍率为 $U^j$，极限是 $B_{A_1\ldots A_j}/f$。这些都只在分母所在的块上断言。公式 (2) 亦允许将一个 $H(A_l)$ 换成计数，或让各 $A_l$ 是边界零测的紧内有限长方体并，只要求不同槽的闭包互离。直接按[两处见证的误差](../sixshell/merge.md#固定数目的位置)及分离核求和即可。

按[半空间到球](../pulse/orthant.md#半空间映到球内)，
$$
       d_{\chi,A}=\int_A
             \frac{\psi_{\chi,x}}{\kappa W_\chi}\,d^3x,\qquad
       d_{\chi,\{\tau>0\}}=1
                    \quad\text{在本荷块上几乎处处}.
$$
因此在 $Q_n$ 给定本阶荷块的典型表上，按原条件律抽取上方真角与私有数，**在所有严格内紧集上**标记点过程的极限为一枚点，条件位置密度如上式。这里的含义是任意固定有限张紧内盒表的联合计数条件概率依 (3) 的方式收敛，再将这些盒穷竭开半空间。确实同一紧内大盒 $B$ 中的两枚异常由[同盒两枚的误差 (3)](../sixshell/merge.md#同一盒的两枚)的见证法或下段估计消去。故在有限分割中，单枚落入各片的概率可由 (3) 给出。穷竭时 $d_{\chi,B}\uparrow1$。上下侧在给定 $D$ 后独立；下侧取反射后同一分布，所问紧集最终读互离的私有数。没有同时计入趋近零面或逃到无穷远的额外微观标记。

说明同盒余项。$B$ 固定，由两处见证、在镜像的四只小壁上同时切盒，
$$
          \|E_{P_n}[\tbinom{N(B)}2\mid\Pi]\|_2
                      \le C_B R^6 d^{3\rho/4}=o(U^{-1}) .
$$
这里 $N(B)$ 是标记总数。乘 $U f_n$ 后于 $Q_n$ 的二阶趋零，再按 (1) 除回，得本阶块上的条件概率趋零。上式只把给定平面的预测作二阶估计，不用同侧角记录的真二阶。
