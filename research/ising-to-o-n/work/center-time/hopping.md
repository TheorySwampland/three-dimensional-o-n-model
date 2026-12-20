# 完整保留总球谐次数不变的横向作用

取三维单位球面自旋的横层 $\Lambda$，为正方格有限子图，$N\ge2$ 固定。竖向核 $C$ 按[竖向动能](kinetic.md)归一为保持常函数，强度 $v>0$。横向势 $B=\sum_{e=ik}J_e x_i\cdot x_k$，$|J_e|\le b$，耦合可不等。以下在其指数中分离**总球谐次数不变**的项。这些项在每一步可以出现任意多次，考虑它们在原强度下的整体效果。推导待复核。

## 结论

以 $\mathcal P_m$ 表示总球谐次数为 $m$ 的正交投影。写
$$
 B_0=\sum_m \mathcal P_m B\mathcal P_m,\qquad
 B_{\rm p}=B-B_0=\sum_e J_e W_e .
$$
每个 $W_e$ 为该单键只保留总次数增加或减少二的部分，范数至多二。定义
$$
 G(s)=C^{1/2}e^{B_0+sB_{\rm p}}C^{1/2},\qquad K(s)=-\log G(s).
$$
$G(1)$ 是原始半层转移，未按首值作额外归一。只按 $s$ 展开，**不展开 $B_0$**。记
$$
 \kappa=\log\frac{I_{N/2-1}(v)}{I_{N/2}(v)},\qquad
 r=\frac1N\sup_{i\in\Lambda}\sum_{k\sim i}|J_{ik}|\le 4b/N.
$$

首先有对全部 $m\ge0$ 的界
$$
 \boxed{\qquad
        \|B_0\mathcal P_m\|\le rm,\qquad
        \|G(0)\mathcal P_m\|\le e^{-(\kappa-r)m}.
       \qquad}                                                       \tag{1}
$$
在普通均匀各向同性模型的整个 $0<\beta\le\beta_{\rm ord}$ 内，$\kappa-r$ 有与 $\beta,N$ 无关的严格正下界。

其次，对于**任意固定 $v,b$**，不要求 (1) 的指数为负，在 $s=0$ 的每个固定阶 $j\ge1$ 上有
$$
 \begin{aligned}
         [s^j] K(s)1&=\sum_e u_{j,e},\\
         \|u_{j,e}\|_\infty&\le e^{C_1j^2},\\
         \|u_{j,e}^\Lambda-u_{j,e}^{\Lambda'}\|_\infty
                &\le e^{C_1j^2}\exp(-c_1 e^{-C_1 j} R).
 \end{aligned}                                                       \tag{2}
$$
$\Lambda'\subset\Lambda$ 取诱导子图并包含距 $e$ 至多 $R$ 的全部点，小图的输出在其它点上只张常函数。距离均用正方格 $\ell^1$ 距离。常数仅依赖 $N,v,b$。这里 $[s^j]$ 已除以 $j!$，且 $K(0)1=0$。每个 $u_{j,e}$ 只有总次数至多 $2j$ 的球谐，位置可以很远。(2) 是对[常函数端点](endpoint.md)上实际算子的系数结论，未换成其它端态。特别是允许任意多次不改总次数但会移动非常数球谐所在位置的作用。它不给出 $s=1$ 处对 $j$ 可求和的上界。

## 搬运一次的精确单点权

在单点 $l$ 次球谐上，记 $R_a$ 是乘 $x^a$ 后取 $l-1$ 次的部分。则 $x^a=R_a+R_a^*$。对 $l$ 次齐次调和多项式 $f$，
$$
       R_a f=\frac{\partial_a f}{N+2l-2}\quad(l\ge1),\qquad
       \sum_a R_a^*R_a\big|_l=\frac{l}{N+2l-2}I\quad(l\ge1).
$$
在零次上均取零。第一式由从 $x^a f$ 中减去 $|x|^2\partial_a f/(N+2l-2)$ 后得到调和多项式。第二式用球面切向梯度积分和径向梯度，有
$\int|\nabla f|^2=[l(l+N-2)+l^2]\int |f|^2$，再极化即可。特别 $\sum_a R_a^*R_a|_l\le(l/N)I$。

给 $J$ 补成零对角实对称矩阵，有
$$
    B_0=\sum_{i,k} J_{ik}\sum_a R_{i,a}^* R_{k,a} .
$$
对 $\mathcal P_m$ 上的向量先作全部 $R_{k,a}$，所得直和范数至多为原来的 $\sqrt{m/N}$ 倍，再用 $\|J\|\le Nr$，得 (1) 第一式。由[单点谱差单调](descent.md#逐键升阶与连通性)，$\|C\mathcal P_m\|\le e^{-\kappa m}$，故第二式成立。各向同性时由[格林值上界](../ising-ii/random.md#三维磁化起点在严格收缩区内)，$\beta_{\rm ord}\le0.2529 N$。由[相邻阶递推](pick.md#bessel-商的两个约束)有 $\kappa>\log(N/v)$，故此区间
$$
       \kappa-r>\log(1/0.2529)-4\cdot0.2529>0.35 .
$$

若 $F=\sum_i a_i l_i$ 表示在各点次数表上按该值相乘，$|a_i-a_k|\le1$ 对相邻点成立，则上式还给
$$
 \begin{aligned}
 \|e^{\theta F} B_0 e^{-\theta F}\mathcal P_m\|
                   &\le e^{|\theta|} rm ,\\
 \|(e^{\theta F} B_0 e^{-\theta F}-B_0)\mathcal P_m\|
                   &\le(e^{|\theta|}-1)rm .
 \end{aligned}                                                       \tag{3}
$$
这是因有向搬运从 $k$ 到 $i$ 只多乘 $e^{\theta(a_i-a_k)}$，新矩阵用绝对行和与列和即可。每个固定 $m$ 上这些共轭均在有限维进行。由此在 $\kappa>r$ 时选足够小的固定 $\theta>0$ 使 $e^\theta r<\kappa$，有
$$
     \|e^{\theta F}G(0)^t e^{-\theta F}\mathcal P_m\|
            \le e^{-t(\kappa-e^\theta r)m}\qquad(t\ge0\text{ 为整数}).
$$
这同时控制沿柱传播和各次球谐的横向迁移。

## 固定阶只需要有限的总次数

固定 $j$ 条横键 $f_1,\ldots,f_j$，允许重复，源点集为 $S=\bigcup_i V(f_i)$。取相互独立的参数 $z_1,\ldots,z_j$，以
$$
   Y(z)=B_0+\sum_{\ell=1}^j z_\ell W_{f_\ell},\qquad
   \zeta_{\mathbf f}=[z_1\cdots z_j]\!
             \left[-\log(C^{1/2}e^{Y(z)}C^{1/2})\right]1 .
$$
断言在计算这个系数时，可以先压到 $\mathscr H_{\le2j}=\bigoplus_{m\le2j}\mathcal P_m\mathscr H$，再取指数和对数。实际层上的 $G(0)$ 单射，按 $e^{B_0/2}C^{1/2}=QG(0)^{1/2}$ 极分解，扰动正好为
$$
 G(0)^{1/2} Q^*
     \left[e^{-B_0/2}e^{Y(z)} e^{-B_0/2}-I\right]Q G(0)^{1/2}.
$$
每张固定的有限横层中方括号在零附近按范数解析且在零为零。因此[预解展开](descent.md#对数差的幂级数)式 (4) 适用。所有未扰动的因子保持总次数，$e^{Y(z)}$ 中每出现一次 $W_{f_\ell}$ 总次数至多增加二。在零次向量上至多使用 $j$ 次，途中从不超过 $2j$。这便证明了断言。下面的矩阵估计均在 $\mathscr H_{\le 2j}$ 上作。

## 带空间权的矩阵估计

在 (3) 取 $a_i=d(i,S)$，置
$$
           \theta=\theta_j=\frac{c_2}{j+1}e^{-(4r+1)j},\qquad
           P=e^{\theta F} .
$$
常数 $c_2>0$ 充分小，以下不依赖体积。对 $|z_\ell|\le\theta_j$，
$$
            \|P Y(z)P^{-1}-B_0\|\le (4r+2)j\theta_j=:\delta_j
$$
因为被标记键的端点距离为零。记 $L(z)=C^{1/2}e^{Y(z)}C^{1/2}$。由指数的积分差公式，
$$
 \left\|e^{-B_0/2}
   \left(e^{P Y(z)P^{-1}}-e^{B_0}\right)e^{-B_0/2}\right\|
             \le \delta_j e^{4rj+\delta_j}\le\tfrac12 .
$$
从而 $\Re(P L(z)P^{-1})\succeq G(0)/2$，这里实部指 Hermitian 部。撤去 $P$ 同样成立。由单点本征值差 $O(\log(2+l))$ 和 (1)，
$$
       G(0)/2\succeq \mu_j I,\qquad
       \mu_j=e^{-C_3j\log(2+j)} .
$$
$\mu_j$ 的存在只用了总次数限制，不含总面积。上述每个矩阵 $L$ 因而有
$$
         \|(L+tI)^{-1}\|\le(\mu_j+t)^{-1}\qquad(t\ge0)
$$
且主支对数解析。由与 $I$ 比较的预解积分，$\|\log L\|\le e^{C_4j\log(2+j)}$，因为 $\|L-I\|\le1+e^{2rj+\delta_j}$。用多变量 Cauchy 估计，$P1=1$，故
$$
                    \|P\zeta_{\mathbf f}\|_2\le e^{C_5 j^2}.         \tag{4}
$$

现删去若干横键，均不在标记中，且两端到 $S$ 的距离至少为 $D_0$。删后记为 $Y',L',\zeta'_{\mathbf f}$。$Y-Y'$ 是被删搬运之和，它在全部非常数球谐均距 $S$ 小于 $D_0$ 的子空间上为零。再由 (1) 第一式，
$$
                   \|(Y-Y')P^{-1}\|\le 2rj e^{-\theta D_0}.
$$
计算 $(e^{Y}-e^{Y'})P^{-1}$ 时，在积分差公式中把 $P^{-1}$ 移到 $Y-Y'$ 的右边，右侧的指数换成 $P Y'P^{-1}$ 生成的指数。两指数的范数各至多 $e^{2rj+\delta_j}$。因 $C^{1/2}$ 与 $P$ 对易且范数为一，
$$
                  \|(L-L')P^{-1}\|\le e^{C_6j} e^{-\theta D_0}.
$$
对数之差作用于常函数时，在预解积分中估计
$$
    (L+tI)^{-1}(L-L')P^{-1}
                  (P L'P^{-1}+tI)^{-1}1 .
$$
两预解范数之积在 $t\ge0$ 上的积分至多 $1/\mu_j$。取混合系数给出
$$
             \|\zeta_{\mathbf f}-\zeta'_{\mathbf f}\|_2
                                \le e^{C_7j^2-\theta D_0}.
$$
结合 (4)，在两个权之间用 Cauchy–Schwarz 得
$$
          \|P^{1/2}(\zeta_{\mathbf f}-\zeta'_{\mathbf f})\|_2
                          \le e^{C_8 j^2-\theta D_0/2}.               \tag{5}
$$

## 一致范数与连通性

若 $u\in\mathscr H_{\le2j}$，按次数表 $\mathbf l$ 展开，记 $d_l$ 为单点 $l$ 次球谐维数。投影核的对角值恰为维数，故
$$
 \|u\|_\infty\le \|P^{1/2}u\|_2
  \left(\sum_{\sum_i l_i\le 2j}
         \prod_i e^{-\theta d(i,S)l_i}d_{l_i}\right)^{1/2}
              \le e^{C_9 j^2}\|P^{1/2}u\|_2 .
$$
确实 $d_0=1$、$d_l\le C_N^l$，并且 $\sum_i e^{-\theta d(i,S)}\le Cj/\theta^2$，因为 $|S|\le2j$ 且横层在二维格中。把每张次数表扩大到按次序列出的至多 $2j$ 个位置，允许重复，便得上界。由 (5) 得
$$
      \|\zeta_{\mathbf f}-\zeta'_{\mathbf f}\|_\infty
                     \le e^{C_{10} j^2-\theta D_0/2}.                 \tag{6}
$$

若原图在所有标记处断成两个以上带标记的分支，则 $\zeta_{\mathbf f}=0$。这是在全空间上先用张量分解，因各分支的对数相加。有限总次数截断仅用于计算相同的系数。若标记点集直径为 $D_1\ge16j$，在其距离 $\lfloor D_1/(8j)\rfloor$ 的邻域外断开横键，则标记必分布于至少两个分支。事实上若所有标记均连通，沿相接的点球依次前进，至多需要 $2j-1$ 次球心间移动，每次至多 $2\lfloor D_1/(8j)\rfloor+1$，其和严格小于 $D_1$。用 (6)，小直径时直接用 (4)，统一有
$$
               \|\zeta_{\mathbf f}\|_\infty
                 \le e^{C_{11}j^2-\theta D_1/(16j)} .                \tag{7}
$$

最后取
$$
       u_{j,e}=\frac1{j!}\sum_{\mathbf f:\,f_1=e}
                     \left(\prod_{\ell=1}^j J_{f_\ell}\right)
                     \zeta_{\mathbf f}.
$$
这里各 $f_\ell$ 是有序标签，即使重复也相应取独立 $z_\ell$，故上述系数完全恢复 $[s^j]K(s)1$。固定第一条边，直径至多 $D$ 的标记表数至多 $[C(1+D)^2]^{j-1}$。对 (7) 求和可保留指数中的距离衰减的一半，其余常数至多 $e^{C_{12}j^2}$。例如以 $\sum_{D\ge0}(1+D)^{2j}e^{-\theta D/(32j)}$ 计，利用 $x^{2j}\le (2j)!e^{ax}/a^{2j}$，$a=\theta/(64j)$，即得此常数。

对 $\Lambda'$ 的比较，标记直径大于 $R/2$ 的表直接用上述尾和。直径至多 $R/2$ 的表都在 $\Lambda'$ 内，断开边两端到 $S$ 的距离至少为 $R/2-1$，可用 (6)，并将 (7) 给出的两个分量的界与 (6) 取几何平均后求和。断开后外部转移对混合系数不再有贡献。减小正数 $c_1$、增大 $C_1$ 即得 (2)。

## 适用范围

(1) 使用临界区的小常数只为了对完整搬运得到严格压缩。(2) 的固定阶局域性无须该小常数。当 $s=1$ 时，任意多次成对增加和减少球谐的项混在一起，当前的 $e^{C_1j^2}$ 估计不能将这些局部输出直接相加。尤其不能用总次数固定的搬运压缩代替原始 $G(1)$ 的估计。
