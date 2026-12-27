# 隐去平面时单点权的交叉项完全消失

**研究推导，待复核。** 直接用[变权平方式 (1)](adaptive.md#变权的平方式)和[线性算子的提升](design.md#线性解的存在)。有限铁磁图，$N\ge3$，隐去两根轴组成的平面，可见坐标 $z_i\in\mathbb R^{N-2}$，剩余平面长度 $r_i=\sqrt{1-|z_i|^2}$。本页可用依赖 $z_i$ 的正权 $a_i=a_i(z_i)$，不必随长度单调。先取闭球邻域上光滑且严格正的权。记
$$
 A_i=a_i I+ z_i(\nabla a_i)^{\mathsf T}
             +(\nabla a_i)z_i^{\mathsf T}
                      -\tfrac12 r_i^2\nabla^2 a_i,\qquad
                  m_i=\sum_j K_{ij}a_j .
$$
$K_{ij}=E_z[T_iT_j]$ 是隐平面一根轴的实际二点。

## 结论

若每个 $A_i$ 在闭球上正定，则任意可见光滑测试 $F$ 满足
$$
 \boxed{\qquad
     \operatorname{Var} F\le
                E\sum_i m_i\,\nabla_i F^{\mathsf T} A_i^{-1}\nabla_i F.
         \qquad}                                                    \tag{1}
$$
特别若 $a_i$ 是常数，正是[确定权的投影估计](../../../ising-to-o-n/work/uniform-phase-diagram/center/sign.md#结论)。这里验证的条件只用各个点的一份小矩阵，与图、体积及边强无关。

## 先在一般隐轴数下消去一项

暂令隐轴数为 $d\ge2$。取 $w_i=\nabla_i\psi$，$p_i=D_i a_i=w_i\cdot\nabla a_i$，$P=\operatorname{diag}(p_i)$。按[变权公式](adaptive.md#变权的平方式)，$B=g a^{\mathsf T}+P$。令
$$
 N_{ik}=\sum_j W_{ik|jk}a_j,\qquad
                W^\times(C,P)=\sum_{ijk} W_{ik|jk} C_{ij}p_k .
$$
于是
$$
     Q(C,P)=-\frac2d W^\times(C,P),\qquad
                 N_{ii}=\frac{r_i^2}{d+2}m_i .                       \tag{2}
$$
第一式因为全部隐轴的 $k$ 点平方之和固定。将其与 $T_iT_j$ 取协方差时，异轴均给 $Q_{ij|kk}$，同轴多 $2W_{ik|jk}$。第二式在同一恒等式中取 $k=i$ 即得。$W^\times(P,P)=E_z(\sum_i p_i T_iY_i)^2\ge0$。

在[第二次分部 (2)](adaptive.md#变权的平方式)中，固定 $k,j$，第一对指标用 $i,k$，第二对用 $j,k$，测试为 $a_j p_k$。求和有
$$
 \begin{aligned}
 E W^\times(g a^{\mathsf T},P)
 &=E\left[\sum_k m_k b_k p_k-W^\times(P,P)-\sum_{ik}N_{ik}D_i p_k\right],\\
 D_i p_k
 &=\nabla a_k\cdot D_i w_k+
                  \mathbf1_{\{i=k\}} w_k^{\mathsf T}(\nabla^2a_k)w_k .
 \end{aligned}                                                      \tag{3}
$$
这里 $b_k=z_k\cdot w_k$。其中 $W^\times(P,P)$ 正是导数落在 $a_j$ 上的项，不能舍去。

在变权公式中保留
$$
 \mathcal E=\tfrac12\sum_{ik}J_{ik}M_{ik}|w_i-w_k|^2
          +\sum_{ik}M_{ik}\|\partial_i w_k\|_{\rm HS}^2
                                     - Q(g a^{\mathsf T},g a^{\mathsf T})
         \ \ge0 .
$$
前两项用逐项非负及 Hessian 的对称性，末项用[四腿系数 (3)](../../../ising-to-o-n/work/uniform-phase-diagram/center/sign.md#一四腿系数)。将剩余部分按 (2)–(3) 合并，得精确公式
$$
\begin{aligned}
 ER^2=E\bigg[&\mathcal E+
      \sum_i m_i\left(a_i |w_i|^2+\frac4d b_i p_i
                -\frac{4 r_i^2}{d(d+2)}w_i^{\mathsf T}\nabla^2 a_i w_i\right)\\
       &+\left(1-\frac2d\right)
          \left(W^\times(P,P)+
                       2\sum_{ik} N_{ik}\nabla a_k\cdot D_i w_k\right)
                         \bigg].
                                                                 \tag{4}
\end{aligned}
$$
确实变权公式中两倍项本来是 $2\sum N_{ik}\nabla a_k\cdot D_i w_k$，而 (3) 乘 $4/d$ 后恰再减去其中的 $2/d$。同一倍数同时出现在 $W^\times(P,P)$ 前。

现在才取 $d=2$。整条第二行消失，第一行化成
$$
             E R^2=E\left[\mathcal E+\sum_i m_i w_i^{\mathsf T}A_i w_i\right].
$$
由[线性解](design.md#线性解的存在)取 $R=F-EF$。一次分部给 $\operatorname{Var}F=E\sum_i m_i w_i\cdot\nabla_i F$，直接 Cauchy 得 (1)。

## 在隐平面半径为零处允许奇权

取 $0<p<1$、常数 $c_i>0$，令 $a_i=c_i r_i^{-2p}$。仍有 (1)，矩阵改为
$$
       A_i=(1-p)a_i\left(I+2p\,z_i z_i^{\mathsf T}/r_i^2\right).
                                                                  \tag{5}
$$
先将 $r_i^2$ 换成 $q_i=r_i^2+\tau$，取 $a_i=c_i q_i^{-p}$。此时
$$
 A_i=a_i\left[\left(1-p\,\frac{r_i^2}{q_i}\right)I
       +\left(4p-2p(p+1)\frac{r_i^2}{q_i}\right)
                                       \frac{z_i z_i^{\mathsf T}}{q_i}\right].
$$
严格正定。送 $\tau\downarrow0$，对闭球上光滑的 $F$ 可用支配收敛，因为 $K_{ij}$ 在 $i\ne j$ 含 $r_i^2 r_j^2$，对角 $K_{ii}=r_i^2/2$。不要求边强对图列一致。

若 $F=f(\ell)$，$\ell_i=\log r_i$，$f$ 逐点 Lipschitz，则可写
$$
 \boxed{\qquad
 \operatorname{Var} f
    \le \frac1{1-p}\,E\sum_{i,j} \frac{c_j}{c_i} K_{ij}
       \frac{ r_i^{2p-2}|z_i|^2 }
             {r_j^{2p}(r_i^2+2p |z_i|^2)}
                       |\partial_{\ell_i} f|^2 .
       \qquad}                                                     \tag{6}
$$
确实 $F$ 的梯度是 $-(\partial_{\ell_i} f)z_i/r_i^2$，代入 (5) 即得。先截断各 $\ell_i$ 再光滑，右侧在光滑逼近时有可积上界，因异点项含 $r_i^{2p} r_j^{2-2p}$，同点项一致有界。左侧由固定图上的对数长度二阶可积得到。$p=1/2$ 时异点和直接使用隐平面的**单位圆周二点** $2K_{ij}/(r_i r_j)$，小半径没有额外负幂。$p$ 也可随位置改变，逐处用 (5) 即可。

本页给的是按单点函数选权的真实方差不等式。跨点自适应的权仍要处理额外的交叉二阶项。特别 (6) 中不能随读到的整张表选择常数比 $c_j/c_i$。
