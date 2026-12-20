# 双部图的最高权态和一阶激发

考虑[双部图](bipartite.md)中的三分量模型，允许多重边。每个内点位于 $A$ 或 $B$ 侧，记相应符号为 $\eta_i=1$ 或 $-1$。每条内部边 $ij$ 的权为
$$
                         \frac{1+s_i\cdot s_j}{2}.
$$
在 $A$ 侧可以接任意多条外场腿，每条都用相同形式的权，一端换成给定方向。以 $n_i$ 记在 $i$ 接的场腿数，$d_i$ 为包括场腿的总度数。

以下只需要**一条场腿偏离共同方向**。给出有限维二次型，它若在上述所有图上非负，则可推出任意三分量球面图上的两键正关联。判据允许把测试自旋的支撑限制到两个内点，且全图可以是简单图。这里尚未证明普遍非负。

## 自旋量多项式

将各点的 $\eta_i s_i$ 用单位复自旋量 $(x_i,y_i)$ 参数化，北极对应 $(1,0)$，坐标为
$$
  \big(2\Re(\bar x_i y_i),\,2\Im(\bar x_i y_i),\,|x_i|^2-|y_i|^2\big).
$$
于是内部边权为 $|x_i y_j-y_i x_j|^2$。所有场腿指向北极时，未归一密度正比于 $|F|^2$，其中
$$
      F=\mathrm{const}\ \prod_{ij\in E}(x_i y_j-y_i x_j)
                              \prod_i x_i^{n_i}.                      \tag{1}
$$
常数取正且令 $\|F\|=1$。这里用球面 $S^3$ 的乘积均匀测度作内积。单点次数为 $d$ 时，单项式 $x^{d-m}y^m$ 正交，范数平方为 $1/((d+1)\binom d m)$。因此以下所有有限维计算也可只用多项式。

写
$$
 J_i^+=x_i\partial_{y_i},\quad J_i^-=y_i\partial_{x_i},\quad
 J_i^z=(x_i\partial_{x_i}-y_i\partial_{y_i})/2,\qquad
 J_i^x=(J_i^++J_i^-)/2,\qquad J_i^y=(J_i^+-J_i^-)/(2\mathrm i).
$$
$J_i^+,J_i^-$ 互为伴随，三个实方向算子自伴。记 $S^\alpha=\sum_i J_i^\alpha$，$j=\frac12\sum_i n_i$。每个行列式在共同作用下不变，故
$$
                  S^+F=0,\qquad S^z F=j F.
$$
将第 $\ell$ 条场腿方向转为 $(1,t v_\ell)/\sqrt{1+t^2v_\ell^2}$ 所给的单位向量，其中 $v_\ell$ 为实速度。略去共同标量后，(1) 中相应的因子换成 $x_i+t v_\ell y_i$，因此波函数为
$$
      F+tG+O(t^2),\qquad
        G=\sum_i u_i\frac{y_i}{x_i}F,\qquad
        u_i=\sum_{\ell\text{ 在 }i}v_\ell .                           \tag{2}
$$
右式为多项式，未接场腿的位置略去。第 $m$ 阶项的 $S^z$ 本征值为 $j-m$。特别 $G$ 是下降一个单位的激发，$S^+G=(\sum_i u_i)F$。当只有一条场腿运动时，只需 $G=y_p F/x_p$。

## 二次型

取任意实列 $c$，写 $L^\alpha=\sum_i c_i J_i^\alpha$，$L^2=(L^x)^2+(L^y)^2+(L^z)^2$，$\mu=\langle F,L^zF\rangle$。定义
$$
 \boxed{\quad
    \mathcal D(G,c)=
      \langle G,(L^2-2\mu L^z)G\rangle
      -\|G\|^2\langle F,(L^2-2\mu L^z)F\rangle
      -|\langle F,L^+G\rangle|^2 .
      \quad}                                                        \tag{3}
$$
取 $c_i=2\eta_i w_i/(d_i+2)$，$X_w=\sum_i w_i s_i$。以 $\mathbb E_t$ 表示转角后的概率期望，令
$$
        V_t(w)=\mathbb E_t|X_w|^2-|\mathbb E_t X_w|^2 .
$$
则有
$$
                  V_t(w)=V_0(w)+t^2\mathcal D(G,c)+O(t^4).           \tag{4}
$$
事实上将单位自旋量的三坐标乘到多项式上，再正交投影回原次数的全纯空间，按单项式范数所得算子为
$2(J^x,-J^y,J^z)/(d+2)$。第二坐标出现的反号是共同反射，不改点积。在不同位置的乘积上可先分别投影。相同位置用单位长度和
$\sum_\alpha(J_i^\alpha)^2=d_i(d_i+2)/4$，得到
$$
     V_t(w)=
       \langle L^2\rangle_t-\sum_{\alpha=x,y,z}\langle L^\alpha\rangle_t^2
                      +\sum_i\frac{2 w_i^2}{d_i+2}.
$$
尖括号用转角后归一化的多项式向量。$L^2,L^z$ 保持 $S^z$ 本征值，故它们的二次变化只涉及 $F,G$。同时
$\langle L^+\rangle_t=t\langle F,L^+G\rangle+O(t^3)$。合并得到 (4)。

## 两个零方向

任意 $a,b\in\mathbb R$ 下有
$$
         \mathcal D(G+a S^-F,\ c+b\mathbf1)=\mathcal D(G,c).          \tag{5}
$$
第一处改变恰在全部速度上增加同一常数。把所有方向作共同旋转可撤去它，角度的差只在三阶出现，故二次项相同。

第二处用 $S\cdot L=\sum_\alpha S^\alpha L^\alpha$。对 $S^z$ 本征值为 $h$ 的向量 $U$ 有
$$
 \langle U,S\cdot L\,U\rangle
    =(h+1)\langle U,L^z U\rangle+
                       \Re\langle S^+U,L^+U\rangle .
$$
这是把 $S^+ L^-$ 中的 $S^+$ 移到右边，并用交换子 $[S^+,L^-]=2L^z$。分别代 $U=F,G$，其本征值为 $j,j-1$。把所得两式代入 (3) 对 $c,\mathbf1$ 的极化，$S^+G=(\sum u_i)F$ 的项与末项的极化相消，其余项也相消。故 $\mathbf1$ 为二次型的零方向。特别可先将 $G$ 改成 $S^+G=0$，再在常数列的商空间上测试。

## 弱场腿和普通点积

下述条件是一个充分条件。对所有上述简单图、所有有场腿的单点 $p$ 及支撑至多两个点的任意实列 $c$，
$$
                    \mathcal D(y_p F/x_p,c)\ge0 .                    \tag{6}
$$
可以把 $c$ 的支撑进一步限制在 $A$，也可以要求 $p$ 只接一条场腿。

先考虑任一已有场腿图，已知所有场腿指向北极。再从某个 $A$ 顶点 $b$ 引出一条新的奇长链，末端为外场方向 $n$。按[单链积分](bipartite.md#回到一般铁磁耦合)，除去常数后链权是 $1+\epsilon\,s_b\cdot n$，$\epsilon=3^{1-l}$，$l$ 是链长。因 $l$ 为奇数，靠近末端的内点 $p$ 属于 $A$ 且只接一条场腿。取
$$
             n=\frac{(2t,0,1-t^2)}{1+t^2}.
$$
若 $X_w$ 只测原图，则在 $\epsilon$ 的一次项中，$V_t(w)$ 相对未加链时多出
$$
   \epsilon\frac{1-t^2}{1+t^2}
   \operatorname{Cov}\left(s_b^z,\,
               |X_w-\mathbb E X_w|^2\right).
$$
这是按新权展开期望，横向分量因轴对称消失，余项在 $t$ 的固定小邻域连同二阶导均为 $O(\epsilon^2)$。由 (4)、(6) 再令 $l\to\infty$，得到
$$
       -\operatorname{Cov}\left(s_b^z,|X_w-\mathbb E X_w|^2\right)
                         \ge0 .                                      \tag{7}
$$

对任意真实三分量图钉住一个点 $o$ 在北极，余下内点全部放在 $A$。将普通内边用长偶链并联，将连往 $o$ 的场用长奇链并联，末端换成相应外场腿。每条边的并联数都可按 $3^{l-1}$ 乘所需耦合后取整。用一致收敛得到 (7) 于原图。在这里不要求逼近图的最高度有界。

最后记 $m_i=\mathbb E s_i^z$、$h_i=\operatorname{Cov}(s_i^z,s_b^z)$。对两个内点 $u,v$，设 $R=\operatorname{Cov}(s_u\cdot s_v,s_b^z)$。由 (7) 在两点上的矩阵非负，
$$
   \begin{pmatrix}
      2m_u h_u & m_u h_v+m_v h_u-R\\
      m_u h_v+m_v h_u-R &2m_v h_v
   \end{pmatrix}\succeq0 .
$$
$m_i\ge0$ 由铁磁展开，$h_i\ge0$ 在 $m_i>0$ 时由对角项得到，其余情形先给各点任意小的正场再取极限。故
$$
             R\ \ge\ (\sqrt{m_u h_v}-\sqrt{m_v h_u})^2\ge0 .
$$
恢复根的整体旋转即为[普通两键的正关联](../continuity/permanent.md#等价定理)，共端点的情形也由 $h_i\ge0$ 给出。这里的推论只用单个下降方向和两个观测位置，不需要多场腿同时变化的张量在所有线性组合上半正定。
