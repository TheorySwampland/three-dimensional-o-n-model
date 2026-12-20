# 四元数 Dirac 能量与幽灵点的两个角动量

沿用[四元数提升](quaternion.md)的图，将所有场视为与一个共同幽灵点 $0$ 相连的边，方向取 $0\to i$、$J_{0i}=H_i$、$\omega_{0i}=\zeta_i$、$g_0=1$。特别地 $p_0=Z$。以下 $\|\cdot\|$ 和内积均取四元数实内积并在高斯测度 $\rho$ 下积分，统一除以 $\int Z^2d\rho$。本页给出正的能量及其中一个特定边界迹的化约。所需的边界迹不等式尚未证明。

## 双向平方和

对每点一个四元数值函数 $U_i(G)$，置
$$
 {\cal Q}(U)=\sum_{e=ij}\left(
   \|\mathscr D_e U_i-\sqrt{J_e}U_j\|^2+
   \|\overline{\mathscr D}_e U_j-\sqrt{J_e}U_i\|^2\right).
$$
记 $N_e=\nabla_e^*\nabla_e$ 为高斯数算子，$\nabla_e=\nabla_{\omega_e}$。定义 $G_i^a$ 生成局部变换
$$
       \omega_{ij}\mapsto e^{-ta}\omega_{ij},\qquad
       \omega_{ki}\mapsto\omega_{ki}e^{ta},
       \qquad a\in\{\mathbf i,\mathbf j,\mathbf k\}.
$$
变换对所有以 $i$ 为首或尾的边同时实施。写 $S_i U_i=-\sum_a(G_i^a U_i)a$。则
$$
 \boxed{\quad
 {\cal Q}(U)=\sum_{e=ij}
   \big[\langle U_i,(N_e+J_e)U_i\rangle+
        \langle U_j,(N_e+J_e)U_j\rangle
       -2\sqrt{J_e}\langle U_i\omega_e,U_j\rangle\big]
            +\sum_i\langle U_i,S_i U_i\rangle .
 \quad}                                                               \tag{1}
$$
事实上
$\mathscr D_e^* F=F\bar\omega_e-\overline{\mathscr D}_e F$，共轭版本同理，两次交叉项的导数正好消去。对角项 $\mathscr D_e^*\mathscr D_e F$ 等于
$$
        \sum_\alpha(\partial_{e,\alpha}F)e_\alpha\bar\omega_e
                   -\Delta_e F .
$$
取 $e_\alpha\bar\omega_e$ 的实部给 $N_e$，其第 $a$ 个虚分量为 $e_\alpha\cdot(a\omega_e)$，故虚部给首点的 $S_i$ 贡献。尾点用 $\bar e_\alpha\omega_e$，其第 $a$ 个虚分量为 $-e_\alpha\cdot(\omega_e a)$。这证明 (1)。

## 有边界转角的截断

对每个 $a$ 让 $D^a$ 只在 $R$ 的场边作 $\omega_{0i}\mapsto e^{-ta}\omega_{0i}$。取 $f$ 在 $L$ 上为零、在 $R$ 上为一，不对幽灵赋值。定义
$$
       U_i^a=D^a p_i+f_i a p_i\quad (i\ne0),
          \qquad U_0^a=D^a Z .
$$
对所有非场边，$D^a$ 与右乘 Dirac 算子交换，左乘 $a$ 也与之交换，因而
$$
   \mathscr D_e U_i^a-\sqrt{J_e}U_j^a
      =\sqrt{J_e}(f_i-f_j)a p_j,\qquad
   \overline{\mathscr D}_e U_j^a-\sqrt{J_e}U_i^a
      =\sqrt{J_e}(f_j-f_i)a p_i .                                    \tag{2}
$$
在场边上两个余项都为零。只须看 $R$ 上的边。对实值 $Z$ 有
$\mathscr D_e D^a Z=(D^a+a)\mathscr D_e Z$，其中 $a$ 左乘。对四元数值 $P$ 有
$\overline{\mathscr D}_e D^a P=D^a\overline{\mathscr D}_e P-
(\overline{\mathscr D}_e P)a$。将 $P=p_i$ 代入，使用
$\overline{\mathscr D}_e p_i=\sqrt{J_e}Z$ 为实值即可。

## 两个分量

取
$$
            V_i=\sum_a a U_i^a,\qquad
            W_i^a=U_i^a+\tfrac13 a V_i .
$$
因 $\sum_a a^2=-3$，(2) 的误差全部落在第一个分量。于是
$$
 \begin{aligned}
        {\cal Q}(V)&=9\sum_{e=ij\ {\rm 非场边}}
                   J_e(f_i-f_j)^2(m_i+m_j),&
                \qquad \|V_0\|^2&=3\Gamma,\\
        {\cal Q}(W^a)&=0,&
                \qquad \sum_a\|W_0^a\|^2&=2\Gamma .
 \end{aligned}                                                       \tag{3}
$$
这里使用 $\|p_i\|^2=m_i$，$\|D^a Z\|^2=\Gamma$，后者对三根虚轴相同。第二行由 $U_0^a$ 实值和 $V_0$ 纯虚可直接展开。

对 $i\ne0$ 的局部变换，单份变量代换 $g_i\mapsto g_i e^{ta}$ 给出
$G_i^a p_i=p_i a$。它与 $D^b$ 交换，因此
$$
                       S_i V_i=3 V_i,\qquad S_i W_i^b=3 W_i^b .
$$
幽灵变换下 $Z$ 不变，且 $V_0\mapsto e^{-ta} V_0 e^{ta}$。于是
$$
             S_0 V_0=4V_0,\qquad S_0 W_0^b=-2 W_0^b .                \tag{4}
$$
第一式使用 $\sum_a a V_0 a=V_0$。第二式可直接算。写 $u_b=D^b Z$，有 $G_0^a u_b=(V_0 a-aV_0)\cdot b$，故
$S_0 u_b=V_0 b-b V_0=-2 u_b-2 b V_0$。再用 $S_0$ 与左乘 $b$ 交换即得。

因此只需对第一分量证明 $\mathcal Q(V)\ge c\|V_0\|^2$，某个绝对正数 $c$ 即可。等价地，在 (1) 中把 (4) 的系数 $4$ 换成 $4-c$ 后只须对这一个 $V$ 仍非负。第二分量展示了不能对所有有幽灵角荷的函数直接断言正的边界迹下界。有两个正端场且图连通时，$\Gamma>0$，它确为具有非零边界迹的零模。

## 两端角动量的逐项分解

另记 $D_L^a$ 为左场边上的同一旋转，$D_R^a=D^a$。引入左乘角算子
$$
             A_R=\sum_a a D_R^a,\qquad A_L=\sum_a a D_L^a .
$$
它们各自对称。因为 $[D_R^{\mathbf i},D_R^{\mathbf j}]=2D_R^{\mathbf k}$ 及两次循环置换，
$$
       A_R^2-2A_R=C_R,\qquad C_R=-\sum_a (D_R^a)^2,
$$
左侧同理。两个 Casimir 算子 $C_R,C_L$ 相互交换，也与 $A_R,A_L$ 都交换。下文 $p_i$ 的顶点 $i$ 一概不含幽灵。

用单位四元数群的普通球谐分解即可。具体地，对 $G$ 和试验函数 $\Psi$，先把两组场标签分别用 $x^{-1}$ 和 $y^{-1}$ 左乘，$x,y$ 属于单位三维球面。对所得函数作两个球面 Laplace 算子的谱分解，各自特征值为 $k(k+2)$，$k=0,1,\ldots$。由 Haar 不变性及 Fubini，这也给高斯空间中的正交分解，谱投影可由球面卷积实现。因而不作用于场边的 Dirac 算子与这些投影交换，场边上的算子则至少与另一端的谱投影交换。以下等式可先取有限谱和再取闭包，单份配分和固定阶导数的指数增长界保证所有相关平方范数有限。

同时旋转两组场时，$Z$ 不变，$p_i$ 左乘相同的四元数。于是
$$
           (A_L+A_R)Z=0,\qquad (A_L+A_R)p_i=3p_i .
$$
$Z$ 的分解仅含左右阶数同为 $k$ 的项，记为 $Z_k$，这是因为 $D_L^a Z=-D_R^a Z$ 且两端导数交换。$p_i$ 的每一共同谱分量 $P$，若左阶为 $l$、右阶为 $k$，则在该分量上 $A_L P=3P-A_R P$。进一步，对固定的两组阶数，$A_R P$ 也有同一整体协变性。事实上用整体旋转改变 $D_R^a$ 的轴，共轭旋转与左乘求和中的虚基同时旋转，内积不变。因此 $A_L^2P=(3-A_R)^2P$。由两端 Casimir 关系得
$$
           A_R P=\tfrac12\big(k(k+2)-l(l+2)+3\big)P.
$$
这必须是 $-k$ 或 $k+2$。于是 $p_i$ 只有以下两类分量
$$
 \begin{array}{c|ccc}
        &l&k&A_R\\ \hline
 P_{i,n}^+& n& n+1& n+3\\
 P_{i,n}^-& n+1&n& -n
 \end{array}
 \qquad n=0,1,\ldots .
$$
令 $m_{i,n}^{\pm}=\|P_{i,n}^{\pm}\|^2$，得到非负分解及带符号的一阶关系
$$
 \sum_{n,\pm} m_{i,n}^{\pm}=m_i,\qquad
 \sum_n\big((n+3)m_{i,n}^+-n m_{i,n}^-\big)=3(KR)_i.                    \tag{5}
$$
后一式用[单点四元数矩 (10)](quaternion.md#单点四元数矩的一阶关系)。

现在给幽灵边界值
$$
                  U_0=\sum_k(x_k Z_k+y_k A_R Z_k).
$$
先取有限支撑实序列。对于 $L$ 上的场边，通过 $\mathscr D_e U_0/\sqrt{J_e}$ 传给 $P_{i,n}^+,P_{i,n}^-$ 的系数分别为
$$
                 x_{n+1}+(n+3)y_{n+1},\qquad x_n-n y_n .             \tag{6}
$$
这是因为 $\mathscr D_e$ 与 $A_R,C_R$ 交换。对于 $R$ 上的场边，用 $A_R Z_k=-A_L Z_k$，传出的两个系数改成
$$
                 x_n+n y_n,\qquad x_{n+1}-(n+3)y_{n+1}.               \tag{7}
$$
这两种场边的反向方程均自动满足，因 $\overline{\mathscr D}_e\mathscr D_e U_0=\Delta_e U_0=J_e U_0$。任意在两端取对应系数的实剖面 $c_{i,n}^\pm$ 都给出测试
$U_i=\sum_{n,\pm}c_{i,n}^\pm P_{i,n}^\pm$，只有内边产生能量，精确为
$$
              {\cal Q}(U)=\sum_{n,\pm}\sum_{e=ij\ {\rm 非场边}}
        J_e(m_{i,n}^\pm+m_{j,n}^\pm)(c_{i,n}^\pm-c_{j,n}^\pm)^2 .     \tag{8}
$$
若各内边全连通且每阶的这两类权都处处正，则在这组测试中能量为零要求 $x_{n+1}=x_n$ 和 $(n+3)y_{n+1}=n y_n$，特别是 $y_1=0$，继而所有 $k\ge1$ 均有 $y_k=0$。$y_0$ 不起作用。此处没有对权的一致正下界。

纯虚边界迹的范数为 $\sum_k k(k+2)y_k^2\|Z_k\|^2$。取 $x_k=0,y_k=1$ 便回到 (3) 的边界迹，此时 (6) 和 (7) 对每个 $n$ 的两种系数各相差 $3$。所以即使逐阶放宽剖面，也仍需要控制由这些权给出的电阻。仅知零能量的递推不足以得到一致的迹不等式。

## 固定边次数后的两端分支

进一步对每个 $\omega_e$ 投到总 Hermite 次数 $q_e$，次数向量写 $q$。记
$$
  m_{i,n}^{\pm}(q)=\|(P_{i,n}^{\pm})_q\|^2,\qquad
  c_l(q)=\|(Z_l)_q\|^2,\qquad d_i=\sum_{e\ni i}q_e .
$$
负次数的量为零。$d_L,d_R$ 分别指两类场边的总次数。设 $\delta_e$ 为边 $e$ 的单位向量。次数投影与两端球谐投影交换。对任一非幽灵点有
$$
 \begin{aligned}
 (d_i+3)m_{i,n}^+(q)
   &=\sum_{e=ij,\ j\ne0} J_e m_{j,n}^+(q-\delta_e)\\
   &\quad+\mathbf1_{i\in{\rm supp}(L)}H_i
                     \frac{n+1}{2(n+2)}c_{n+1}(q-\delta_{0i})\\
   &\quad+\mathbf1_{i\in{\rm supp}(R)}H_i
                     \frac{n+2}{2(n+1)}c_n(q-\delta_{0i}) .           \tag{9}
 \end{aligned}
$$
$m^-$ 的式子交换 $L,R$ 并把第一行中的 $m^+$ 换成 $m^-$。边求和包括两种方向各自相应的算子。

事实上由 (1) 的对角计算，点 $i$ 的所有 Dirac 出边平方和恰为左侧。每次微分把该边 Hermite 次数下降一，内边项直接由[一阶关系](quaternion.md#单点四元数矩的一阶关系)得到。在左场边，反向算子 $\overline{\mathscr D}_e$ 与 $A_R,C_R$ 交换，故作用于 $P_{i,n}^+$ 后给出 $\sqrt{H_i}$ 乘 $Z_{n+1}$ 在 $A_R=n+3$ 的投影。对固定右阶 $l$，$A_R$ 的可能特征值为 $l+2,-l$，实标量 $(Z_l)_q$ 的角一阶矩为零，所以落在两特征值上的平方范数分别占 $l/[2(l+1)]$ 及 $(l+2)/[2(l+1)]$。右场边同理，使用 $A_L$ 及 $A_L P_{i,n}^+=-n P_{i,n}^+$。

反向还有幽灵点的两条精确恒等式
$$
 \begin{aligned}
 \sum_{e=0j,\ j\in{\rm supp}(L)} J_e m_{j,l-1}^+(q-\delta_e)
       &=\frac{l(d_L+l+2)}{2(l+1)}c_l(q),\\
 \sum_{e=0j,\ j\in{\rm supp}(L)} J_e m_{j,l}^-(q-\delta_e)
       &=\frac{(l+2)(d_L-l)}{2(l+1)}c_l(q) .                          \tag{10}
 \end{aligned}
$$
令 $m_{j,-1}^+=0$。右场边的式子交换 $L,R$ 和两类符号。记两左侧为 $X,Y$，它们的和为 $(Z_l)_q$ 在全部左场边上的 Dirac 导数平方和，由 (1) 的对角计算为 $d_L c_l(q)$，因为标量的角项为零。把其中一份 $(Z_l)_q$ 换为 $A_R(Z_l)_q$ 得交叉内积 $(l+2)X-lY$。它的数算子项为零，角项用 $S_{0,L}(Z_l)_q=-A_L(Z_l)_q=A_R(Z_l)_q$，得 $l(l+2)c_l(q)$。解两个线性方程即得 (10)。

设 $K_{LL}(q,q'),K_{LR}(q,q')$ 是从左场边出发，沿内边走到左或右场边，逐步将次数从 $q$ 减到 $q'$ 的路径权之和。每步乘 $J_e$，每次到达非幽灵点 $i$ 再除以当时剩余的 $d_i+3$，不允许负次数或中途经过幽灵。记 $\widehat c_l=c_l/(l+1)^2$，将 (9) 代入 (10) 直至首次回到幽灵，得到
$$
 \begin{aligned}
       (d_L+l+2)\widehat c_l&=K_{LL}\widehat c_l+
                               K_{LR}\widehat c_{l-1},\qquad l\ge1,\\
       (d_L-l)\widehat c_l&=K_{LL}\widehat c_l+
                               K_{LR}\widehat c_{l+1},\qquad l\ge0 ,
 \end{aligned}                                                       \tag{11}
$$
其中算子作用在次数向量上。相减便消去所有返回同侧的轨迹。条件在整组次数时，各步会耗去一个边次数；不能把顶点位置本身当成齐次可逆链。
