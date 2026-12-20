# 非退化二点区域中首个大分量修正的相对界

## 结论和范围

取有限 $n$ 点图，作用为 $N\sum_{i<j}J_{ij}C_{ij}$，约定如[大分量路径比较](saddle-path.md)。记鞍点相关矩阵为 $G$，$G^{-1}$ 的非对角为 $-J_{ij}\le0$。固定 $0<c\le1$，只假设存在根点 $a$，使
$$
                        G_{ia}\ge c\quad\text{对所有 }i .
$$
由条件协方差非负，这等价于对全部二点有一个可能不同的正下界。以下常数只依赖 $n,c$。不要求 $G$ 的最小特征值下有正界，不要求任何电导有上界。

写 $e,f$ 为两个点对，各自可不在实际边集内。设
$$
        L_{ef}=\partial_{J_f}G_e,\qquad
        F_1=-\tfrac12\log\det(G^{\circ2}).
$$
则
$$
             \boxed{\quad
                   |\partial_{J_e}\partial_{J_f}F_1|
                                      \le C_{n,c} L_{ef}.
                   \quad}                                             \tag{1}
$$
对每一组固定参数，左边绝对值内的量正是 $N\operatorname{Cov}(C_e,C_f)$ 的 $1/N$ 系数。这里证明这个系数在上述区域的**统一相对界**。以下没有对余项取得这种相对界，故单凭本文尚不能推出该区域的统一正关联。

先验证系数。按[Gram 鞍点](cubic/saddle.md#约束鞍点)，在固定参数处对 $N^{-1}\log Z$ 作 Laplace 展开，允许对 $J$ 再作任意固定阶导数。首个修正除去与 $J$ 无关的量是
$$
     -\tfrac{n+1}2\log\det G
               -\tfrac12\log\det\mathcal H_{\rm 切}.
$$
$\mathcal H$ 是全部实对称矩阵上的二次型
$\frac12\operatorname{tr}(G^{-1}X G^{-1}X)$，切空间指零对角。对角化 $G$ 后，$\det\mathcal H$ 是常数乘 $(\det G)^{-n-1}$。约束只去掉对角槽，故
$\det\mathcal H_{\rm 切}=\det\mathcal H\,\det((\mathcal H^{-1})_{\rm 对角槽})$，而后一个行列式是 $\det(2G^{\circ2})$。相消后正好是 $F_1$。二阶导说明了 (1) 和两键的关系。

## 归一化和权重

以下取 $f=ab$，$a$ 为一端点。若原来的根点不是这一个，可把下界改成 $c^2$。令
$$
 \begin{gathered}
   r_i=G_{ia},\qquad M_{ij}=G_{ij}/(r_i r_j)=1+S_{ij},\qquad
   k_{ij}=J_{ij}r_i r_j,\qquad Q=M^{-1}=\mathcal L_k+\mathbf e_a\mathbf e_a^{\mathsf T},\\
   D=\operatorname{diag}(M_{ii}),\qquad V=M^{\circ2},\qquad
   Z=V^{-1},\qquad K=Z M,\qquad q=2K\mathbf e_b .
 \end{gathered}
$$
这里 $q$ 包括根点，$M_{\bullet a}=\mathbf1$。按[接地公式](saddle-current.md#接地和平方)，$S$ 是电导 $k$ 的接地 Green 矩阵。$\mathcal L_k$ 是全图电导 Laplace 矩阵。记
$$
 A=\mathbf e_a\mathbf e_b^{\mathsf T}+\mathbf e_b\mathbf e_a^{\mathsf T}
                                      -\operatorname{diag}(q),\qquad X=M A M .
$$
则 $X$ 对角为零，且
$$
          L_{ij,ab}=r_b r_i r_j X_{ij},\qquad
          X_{ij}=\tfrac12\sum_l q_l(M_{il}-M_{jl})^2 .                \tag{2}
$$

为方便起见写 $H_{il}=\sum_j k_{ij}(M_{il}-M_{jl})^2$，包括 $i=a$ 的一行。由 $Q V=2D-H-\mathbf e_a\mathbf1^{\mathsf T}$，
$$
    K=(2D)^{-1}(I-P)^{-1},\qquad
                P=(H+\mathbf e_a\mathbf1^{\mathsf T})(2D)^{-1}.
$$
$P$ 的第 $l$ 列之和为 $1-1/(2 M_{ll})$，因此 $K$ 非负且一致有界。又 $q_a,q_b$ 一致下有正界，分别保留一步转移和原位项即可。其余 $q_i$ 可以很小甚至为零。以下经常使用逐项界
$$
         q\ge0,\quad \sum_i q_i=2,\quad
            H q\lesssim q,\quad K q\lesssim q,\quad
                                      K\sqrt q\lesssim\sqrt q .       \tag{3}
$$
前两式已由[接地公式](saddle-current.md#接地和平方)给出。第三式由 $Q V q=2\mathbf e_b$。对第四式写 $U=(I-P)^{-1}$，首达分解给 $U_{ij}U_{jb}\le U_{jj}U_{ib}$，逐个 $j$ 相加即可。第五式用 Cauchy 及 $K$ 行和有界。以下出现的 $\sqrt q$ 都是逐项平方根。

## 受限梯度

在求导时固定 $r$ 的当前值，仍令 $M_{ij}=G_{ij}/(r_i r_j)$。因此 $M$ 的对角在微分时不变，$M_{\bullet a}=\mathbf1$ 只在求值处使用。记
$$
           B=M\circ Z,\qquad
           s=Z\,\operatorname{diag}(M B M),\qquad
           B^\circ=B-\operatorname{diag}(s).
$$
对矩阵取 $\operatorname{diag}$ 表示取对角列，对列则表示构成对角矩阵。按定义 $\operatorname{diag}(M B^\circ M)=0$。对任意缩放后耦合的对称增量 $\delta J$，有
$$
         \delta M=M[\operatorname{diag}(r)\,\delta J\,
                      \operatorname{diag}(r)-\text{对角矩阵}] M .
$$
事实上只须微分 $G^{-1}$ 的非对角元。又 $\delta F_1=-\operatorname{tr}(B\,\delta M)$，在末式中可将 $B$ 换成 $B^\circ$，因 $\delta M$ 的对角为零。这就给出
$$
                 \partial_{J_{ij}}F_1=-2r_i r_j (M B^\circ M)_{ij}.  \tag{4}
$$
以下加点记号表示 $r_b^{-1}\partial_{J_f}$。由 (2)，
$$
             \dot M=X,\qquad
             \dot B=Z\circ X-2 M\circ[Z(M\circ X)Z].
                                                                         \tag{5}
$$
因而为证 (1) 只需证明
$$
                         |(M B^\circ M)^{\displaystyle\cdot}_{ij}|
                                     \lesssim X_{ij}.                  \tag{6}
$$

需要在求值处引入一项对角修正。令
$$
     \alpha=-M B^\circ\mathbf1,\qquad
     C=B^\circ+Q\operatorname{diag}(\alpha),\qquad
     F=C M A + A M C^{\mathsf T}+\dot B .
$$
取这一修正使 $C\mathbf1=0$。直接代入 $X=M A M$ 得
$$
 \begin{aligned}
   M(F-\operatorname{diag}(\dot s)) M
      &=(M B^\circ M)^{\displaystyle\cdot}
                    +\operatorname{diag}(\alpha)X+X\operatorname{diag}(\alpha),\\
        \dot s&=Z\,\operatorname{diag}(M F M).
 \end{aligned}                                                       \tag{7}
$$
第二行因第一行右侧的对角为零。修正前 $B^\circ$ 的每行未必消去常数，不能直接估计 $B^\circ M A$ 的小权项。

## 局部能量

记 $M_i$ 为 $M$ 的第 $i$ 列。对实列 $u,v$，写
$$
 \Gamma_i(u,v)=\sum_j k_{ij}(u_i-u_j)(v_i-v_j),\qquad
          \Gamma_i(u)=\Gamma_i(u,u).
$$
则
$$
 \begin{aligned}
   [Q(u\circ v)]_i
      &=u_i(Qv)_i+v_i(Qu)_i-\Gamma_i(u,v)
                                       -\mathbf1_{i=a}u_a v_a,\\
   [Q\,\operatorname{diag}(M T M)]_i
      &=2(T M)_{ii}-\mathbf1_{i=a}(M T M)_{aa}\\
      &\hspace{8mm}-\sum_j k_{ij}(M_i-M_j)^{\mathsf T}T(M_i-M_j)
                        \qquad(T=T^{\mathsf T}).
 \end{aligned}                                                        \tag{8}
$$
第二行从第一行逐项相加得到。$M$ 各元有界，$\Gamma_i(M_l)\le M_{ll}\lesssim1$，且
$$
        k_{ij}(M_i-M_j)^{\mathsf T}Q(M_i-M_j)
          =k_{ij}(S_{ii}+S_{jj}-2S_{ij})\le1
$$
由有效电阻不超过单边电阻得到。

有 $0\preceq B\preceq M\circ Q\preceq C_{n,c}Q$。第一步用
$V-M=S+S^{\circ2}\succeq0$，故 $Z\preceq Q$，与 $M$ 作逐项积即可。对末步有
$$
 u^{\mathsf T}(M\circ Q)u
  =u_a^2+\sum_{i<j} k_{ij}
   \big[M_{ij}(u_i-u_j)^2+(M_{ii}-M_{ij})u_i^2+(M_{jj}-M_{ij})u_j^2\big].
$$
后两处 $M$ 元之差由接地电势最大值原理非负，且至多为相应有效电阻。再用 $\max_i |u_i|^2\lesssim u^{\mathsf T}Q u$ 即得所言。

由 (8) 第一式，
$$
          (BM)_{il}=[Z(M_i\circ M_l)]_i=[K Q(M_i\circ M_l)]_i
$$
一致有界。把 $T=B$ 代入第二式，各项也都一致有界。因 $Z=K Q$，得到 $s$ 有界，故 $\alpha=-M B^\circ M_a$ 有界。还有
$Q\alpha=-B^\circ\mathbf1$ 有界，因为 $(B\mathbf1)_i=(Z M)_{ii}$。特别是 $\Gamma_i(\alpha)\lesssim1$。

下文还要用到
$$
       \sum_{j\ne i}(-Z_{ij}) X_{ij}\lesssim q_i,\qquad
                       \sum_j k_{ij}X_{ij}\lesssim q_i.              \tag{9}
$$
第二式由 (2)、(3) 得到。第一式中 $Z_{ij}\le0$ 对 $i\ne j$ 成立，因为 $M$ 是正对角缩放后的逆 $M$ 矩阵，[逐项平方](cubic/saddle.md#逐项平方保逆-m-矩阵)保持该性质。用 $X=M A M$ 及 $X_{ii}=0$，左边等于
$$
                \sum_l q_l M_{il}K_{il}-K_{ib}-M_{ib}K_{ia}
                      \le C_{n,c}(K q)_i ,
$$
得证。

现在证明
$$
          |(CMh)_i|\lesssim\sqrt{q_i}\quad
                                \text{若每个 }|h_j|\le\sqrt{q_j}.     \tag{10}
$$
置 $u=Mh$。则 $u$ 有界，且 $\Gamma_i(u)\le n (Hq)_i\lesssim q_i$。用 $C\mathbf1=0$，有
$$
 (Cu)_i=(Bu)_i-u_i(B\mathbf1)_i+
        [Q(\alpha\circ u)]_i-u_i(Q\alpha)_i .
$$
后两项之差由 (8) 及局部能量 Cauchy 得到所需上界。在前两项之差上用 $Z=K Q$，
$$
              (Bu)_i-u_i(B\mathbf1)_i
                     =[K Q(M_i\circ u)]_i-u_i K_{ii}.
$$
应用 (8)，恰好消去含 $Q M_i=\mathbf e_i$ 的项。余下向量在乘 $K$ 前每个 $j$ 分量的绝对值都至多为 $C_{n,c}\sqrt{q_j}$，这来自
$\Gamma_j(M_i)\lesssim1,\ \Gamma_j(u)\lesssim q_j$ 及根点权 $q_a$ 的正下界。用 (3) 得到 (10)。

由 (10) 以及 $A$ 的定义，
$$
                  |(C M A)_{ij}|\lesssim\sqrt{q_i q_j}.              \tag{11}
$$
此外 $CM$ 本身逐项有界，按 (10) 的证明将 $q$ 的每项换成一即可。由此
$|(A M C^{\mathsf T}M)_{ii}|\lesssim q_i$，因为 $A$ 第 $i$ 行绝对值和至多为常数乘 $q_i$。另一个次序给
$$
             |(C M A M)_{ii}|=|(CX)_{ii}|\lesssim q_i ,
$$
由 $X_{ii}=0$、$C$ 的非对角元绝对值至多为 $C_{n,c}(-Z_{ij}+k_{ij})$ 及 (9) 得到。

## 两次交换子

还须证明
$$
          |\dot B_{ij}|\lesssim\sqrt{q_i q_j},\qquad
                                 |(\dot B M)_{ii}|\lesssim q_i .      \tag{12}
$$
由 (5) 以及 $ZV=I$，
$$
       (\dot B M)_{ii}=-\sum_j Z_{ij}M_{ij}X_{ij},
$$
故第二式由 (9) 得证。第一式中 $Z\circ X$ 也由 (9) 直接控制。剩下的是 $Z(M\circ X)Z$。

令 $D_l=\operatorname{diag}(M_l)$，$[U,W]=UW-WU$。由 (2)，
$$
                     M\circ X=\tfrac12\sum_l q_l [D_l,[D_l,M]].
$$
对 $M=Q^{-1}$ 作两次交换子运算，乘积法则给
$$
      Q[D_l,[D_l,M]]Q
          =2[D_l,Q]M[D_l,Q]-[D_l,[D_l,Q]].                           \tag{13}
$$
末项按 $q_l$ 求和后，对角为零，非对角元为 $-2k_{ij} X_{ij}$，由 (9) 控制。

对任意实列 $u$，有
$$
       \sum_l q_l\,\| M^{1/2}[D_l,Q]u\|_2^2
                                      \lesssim\sum_i q_i u_i^2 .       \tag{14}
$$
为证此式，用满足 $v^{\mathsf T}Qv\le1$ 的 $v$ 测试 $[D_l,Q]u$。令 $p=M_l$，交换子的绝对值为
$$
   \left|\sum_{i<j} k_{ij}(p_i-p_j)(v_j u_i-v_i u_j)\right|.
$$
将最后一项写作 $(v_j-v_i)(u_i+u_j)+(v_i u_i-v_j u_j)$。第一部分的平方由 Cauchy 至多为
$2\sum_i H_{il} u_i^2$。第二部分正好是
$v_l u_l-v_a u_a$，因为 $\mathcal L_k M_l=\mathbf e_l-\mathbf e_a$。而 $v$ 一致有界。取上确界再按 $q_l$ 求和，用 (3) 及 $q_a$ 有正下界得到 (14)。

由 (13)、(14) 与 Cauchy，
$Q(M\circ X)Q$ 的 $ij$ 元绝对值至多为常数乘 $\sqrt{q_i q_j}$。左乘 $K$ 及右乘 $K^{\mathsf T}$ 后此估计仍成立，由 (3) 即见。因 $K Q=Z$，得到 (12)。

## 消去对角和收尾

综合 (11)、(12) 及相应的对角乘积估计，
$$
                 |F_{ij}|\lesssim\sqrt{q_iq_j},\qquad
                           |(F M)_{ii}|\lesssim q_i .
$$
将 $T=F$ 代入 (8) 第二式。和式中每项的绝对值至多为常数乘 $k_{ij} X_{ij}$，这是因为
$$
       |v^{\mathsf T}F v|\lesssim\left(\sum_i\sqrt{q_i}|v_i|\right)^2
                                    \lesssim\sum_i q_i v_i^2 .
$$
因此 (9) 给 $|[Q\,\operatorname{diag}(M F M)]_i|\lesssim q_i$。由 (7)、$Z=K Q$ 和 (3)，$|\dot s_i|\lesssim q_i$。所以把 $F$ 换成 $F-\operatorname{diag}(\dot s)$ 时，刚才的二次型上界仍然成立。由 (7) 左侧的对角为零，它的 $ij$ 元就是
$$
 -\tfrac12(M_i-M_j)^{\mathsf T}
       (F-\operatorname{diag}(\dot s))(M_i-M_j),
$$
绝对值至多为常数乘 $X_{ij}$。修正项 $\alpha$ 已有一致界，故 (6) 成立。回到 (4)、(2) 得到 (1)。

这里的估计对零权 $q_i$ 也适用，全程没有除以这类权。证明真正使用的下界是根点相关 $r_i$，这保证了归一化 $M$ 和局部能量的一致上界。二点可任意小时仍需分离弱联系的额外步骤。更高次的鞍点修正除了 $V^{-1}$，还包含受限切空间的更高阶矩，未由 (13) 的一次双交换子估计处理。
