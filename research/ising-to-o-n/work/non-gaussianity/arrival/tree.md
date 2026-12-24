# 树上带号实能量的方差受同号二荷控制

**研究推导，待复核。** 有限树上的零场铁磁 $O(N)$ 模型，$N\ge2$，每点单位球面均匀先验，边作用 $J_e s_i\cdot s_j$，$J_e\ge0$。允许非负确定半径，把它们吸收入边强和测试的两个相应位置。这里先给 XY 的全矩阵不等式，再推广至各分量，最后说明相应秩一不等式在三维牛顿平台上的具体检验。**以下没有证明含圈图的不等式。**

## 结论

先取 $N=2$，记 $z_i=e^{\mathrm i\theta_i}$，$G_{ij}=\langle z_i\bar z_j\rangle$，$K_{ij}=\langle z_i^2\bar z_j^2\rangle$。则任意实对称矩阵 $H$ 满足
$$
              \boxed{\qquad
         \operatorname{Var}(z^\ast H z)\le
                              \langle |z^{\mathsf T}H z|^2\rangle .
                    \qquad}                                         \tag{1}
$$
特别令 $M=z_f,\ Q=\sum_i h_i z_i^2$，$f,h$ 都可为实且带号，得到
$$
         \boxed{\qquad
           \langle \bar Q M^2\rangle^2
                   \le \langle |M|^2\rangle^2\langle |Q|^2\rangle .
                  \qquad}                                           \tag{2}
$$
确实在 (1) 取 $H=ff^{\mathsf T}-t\operatorname{diag}(h)$，左边与 $t$ 无关。消去两边的 $\langle|M|^4\rangle$ 后看实参数二次式的判别式即可。

## 路径的平衡势

先设边强都严格正。任选树根，沿各边的角增量 $\eta_e$ 相互独立且关于零对称，写
$$
           g_e=\langle\cos\eta_e\rangle,\quad
           k_e=\langle\cos 2\eta_e\rangle,\quad
           a_e=\frac{1-k_e}{1+k_e},\quad
           c_e=\frac{1+k_e}{2g_e^2}.
$$
有 $0<g_e,k_e<1$，由指数 Fourier 展开和连续正密度可知。并且 $a_e\ge0,\ c_e\ge1$，最后一个不等式正是 $\cos\eta_e$ 的方差非负。对边集 $L$ 用 $g_L,k_L$ 表相应边参数的乘积，空积为一。

将唯一简单路 $P=[i,j]$ 连同两个端点记录，允许零长。记 $S_P=z_i z_j,\ U_P=\cos(\theta_i-\theta_j)$，$G_{ij}=g_P,\ K_{ij}=k_P$。则
$$
           \langle S_P\bar z_x^2\rangle
                           =g_P\,k_{[x,P]} .
$$
这里 $[x,P]$ 是从 $x$ 到路上的最短段。确实路上每条边只剩一次角差，最短段要读两倍角差。

存在一个支在 $P$ 上的权 $w_P$ 满足
$$
            (K w_P)(x)=k_{[x,P]},\qquad
                     \sum_x w_P(x)=1+\sum_{e\in P}a_e .
$$
将路从第一个点长出，初始在该点放权一。每沿一条边 $e=uv$ 从 $u$ 加入新点 $v$，将权增加 $(\delta_v-k_e\delta_u)/(1+k_e)$。在旧侧势增量为零，在新侧从 $x$ 到 $v$ 的路权乘 $1-k_e$，故维持所述势，权和正好增加 $a_e$。同一公式还给出对两条路 $P,Q$，
$$
 w_P^{\mathsf T} K w_Q=
 \begin{cases}
         k_D,&P,Q\text{ 不交，最短连接段为 }D,\\
         1+\sum_{e\in P\cap Q} a_e,&P,Q\text{ 相交}.
 \end{cases}                                                        \tag{3}
$$
确实从 $P$ 上离 $Q$ 最近的一点起步，依次向两头加边。离开 $Q$ 的边在 $K w_Q$ 上给零，完全落在 $Q$ 里的边给 $a_e$。

## 减去对角给出的正核

因此 $S_P$ 在 $\{z_i^2\}$ 张成空间的正交投影为 $g_P\sum_i w_P(i)z_i^2$，记余项为 $S'_P$。考虑实对称核
$$
           R(P,Q)=\frac{\langle S'_P\overline{S'_Q}\rangle
                                  -\operatorname{Cov}(U_P,U_Q)}
                                  {g_P g_Q}.
$$
若两路不交，两个 $U$ 独立，而 $S$ 的交叉内积是 $g_P g_Q k_D$，故 $R=0$。若相交，记 $L=P\cap Q$ 的边集。每条重合边切断两路，正负两组端点在该边的流量抵消，所以 $\langle S_P\bar S_Q\rangle=g_P g_Q/g_L^2$。由角差余弦的乘积公式，一个方向上重合段的角差相消，另一个方向上相加，故 $\langle U_P U_Q\rangle=g_Pg_Q(1+k_L)/(2g_L^2)$。代入 (3) 得
$$
 \begin{aligned}
   R(P,Q)
     &=\frac{1-k_L}{2g_L^2}-\sum_{e\in L}a_e\\
     &=\prod_{e\in L}c_e
         \sum_{\substack{S\subseteq L\\ |S|\ {\rm 奇}}}
                         \prod_{e\in S}a_e-\sum_{e\in L}a_e .
 \end{aligned}                                                       \tag{4}
$$
把第一份乘积按 $c_e=1+(c_e-1)$ 展开。减项恰好消去取全一及单元素 $S$ 的贡献，其余全是非负系数乘 $\mathbf1_{\{D'\subset P\}}\mathbf1_{\{D'\subset Q\}}$，其中 $D'$ 是出现的全部边的并。因此 $R$ 半正定。按 $H$ 对所有端对求和并放回 $g_P$，先得到 (1) 右侧换成减掉对角投影的平方范数的加强式。边强为零用连续性处理。证明只依赖边增量独立、对称和 $0<g_e,k_e<1$。

## 任意有限分量

令 $X$ 的第 $i$ 行为 $s_i^{\mathsf T}$，$T_0$ 表对称矩阵 $T$ 去掉迹部分。树上任意实对称 $H$ 都有
$$
 \boxed{\qquad
 \operatorname{Var}\operatorname{tr}(X^{\mathsf T}H X)
    \le\frac{N}{N-1}\left\langle
                          \|(X^{\mathsf T}H X)_0\|_F^2\right\rangle .
 \qquad}                                                            \tag{5}
$$
对路 $P=[i,j]$ 改记
$$
 U_P=s_i\cdot s_j,\qquad
 S_P=\sqrt{\frac N{N-1}}\left(
   \frac{s_i s_j^{\mathsf T}+s_j s_i^{\mathsf T}}2\right)_0 .
$$
此时 $\|S_{[i,i]}\|_F=1$，内积用 Frobenius 内积。给每条边 $e$ 定参数
$$
          g_e=\langle U_e\rangle,\qquad
          k_e=\frac{N\langle U_e^2\rangle-1}{N-1}.
$$
取边强严格正时，两者在 $(0,1)$。的确边余弦分布由无耦合分布乘 $\exp(J_e u)$ 再归一化得到，奇部分给严格正均值，偶部分 $\cosh(J_e u)$ 严格提高 $u^2$ 的均值 $1/N$。另有
$$
           g_e^2\le\frac{1+(N-1)k_e}{N}\le\frac{1+k_e}{2}.
$$
故 $a_e,c_e$ 沿用原式，仍有 $a_e\ge0,\ c_e\ge1$。

沿边从 $i$ 到 $j$ 条件于 $s_i$，旋转对称给 $s_j$ 的条件均值为 $g_e s_i$，$S_{[j,j]}$ 的条件均值为 $k_e S_{[i,i]}$。沿树相乘得到同样的路参数 $g_P,k_P$。各枝在分叉处条件独立，故
$$
  \langle U_P\rangle=g_P,\qquad
  \langle S_P:S_{[x,x]}\rangle=g_P k_{[x,P]},\qquad
  \langle S_{[i,i]}:S_{[j,j]}\rangle=k_{[i,j]} .
$$
取 $K_{ij}=k_{[i,j]}$，投影公式和 (3) 不变。两路不交时，先给定连接段上的自旋，再积分其余各枝，仍有 $\langle U_P U_Q\rangle=g_P g_Q$ 和 $\langle S_P:S_Q\rangle=g_P g_Q k_D$。相交时，固定重合段 $L$ 的两端，先积分四条独占枝，允许枝为零长。剩下的两个张量同为 $S_L$，两个标量同为 $U_L$。由此
$$
 \begin{aligned}
 \frac{\langle S_P:S_Q\rangle}{g_P g_Q}
    &=\frac{\langle\|S_L\|_F^2\rangle}{g_L^2}
      =\frac{N+2+(N-2)k_L}{2N g_L^2},\\
 \frac{\langle U_P U_Q\rangle}{g_P g_Q}
    &=\frac{\langle U_L^2\rangle}{g_L^2}
      =\frac{1+(N-1)k_L}{N g_L^2}.
 \end{aligned}
$$
相减恰为 $(1-k_L)/(2g_L^2)$。于是减去投影再加回均值乘积后的核仍是 (4)，证得 (5)。

对 $z_i=s_i^1+\mathrm i s_i^2$ 和 $M,Q$ 沿用 (2) 的记号。在 (5) 取 $H=ff^{\mathsf T}-t\operatorname{diag}(h)$ 并比较判别式，得
$$
    \langle \bar Q M^2\rangle^2
        \le\frac{2N}{N+2}\langle |M|^2\rangle^2\langle|Q|^2\rangle .
                                                                    \tag{6}
$$
这里用到 $\langle|M|^2\rangle=(2/N)\langle|X^{\mathsf T}f|^2\rangle$，以及
$$
     \langle S_{[a,b]}:S_{[c,d]}\rangle
             =\frac{N(N+2)}8
                      \langle z_a z_b\bar z_c\bar z_d\rangle .
$$
后一式由共同旋转平均得到。具体地，将两个对称无迹张量同时投到 $(e_1+\mathrm i e_2)^{\otimes2}$ 上，取一正一共轭的乘积。其平均为原内积乘 $4/[(N-1)(N+2)/2]$，因球面旋转不变的四阶张量仅有三种指标配对，对称无迹后只剩内积，取迹定常数。单点取等，故 (6) 常数最优。

## 单点粘合

还有一条可用于有圈图归约的性质。若两个零场旋转不变图分别满足 (5)，将两图的一个点认作同一点 $o$，不另加跨图作用，则粘合后仍满足 (5)。这里两图的旋转不变性均取全 $O(N)$。因而全矩阵比较只须处理无割点的块。

给定 $s_o=u$，两边独立。各边上令 $w_i=s_i-G_{io}s_o$，其中 $G_{io}=\langle s_i\cdot s_o\rangle$，故 $\mathbb E[w_i\mid s_o]=0$。将任意 $H$ 的跨边项用 $w_i,w_j$ 展开，其余项归入各自一边，允许包含 $o$。每边的迹在给定 $u$ 时的均值为常数，故两边迹的协方差为零。每边去迹张量的条件均值由旋转必为 $(u u^{\mathsf T})_0$ 的常数倍，可调节该边 $oo$ 系数恰好减去。这个调节不改变迹的方差。因此各自的 (5) 还控制减去条件均值后的张量。加回两边条件均值之和只会增加平方范数。

只余形如 $W=\operatorname{sym}\sum B_{ij} w_i w_j^{\mathsf T}$ 的跨边矩阵，$i$ 在第一边，$j$ 在第二边，$\operatorname{sym}$ 表取对称部分。因各边 $w_i$ 条件均值为零，它在两侧与原有各项正交。取第一色方向为 $u$，写 $D^a,E^a$ 为两边第 $a$ 色的 $w$ 的条件协方差矩阵。绕 $u$ 的反射使不同颜色条件不相关。于是
$$
 \frac N{N-1}\mathbb E[\|W_0\|_F^2\mid u]
       -\mathbb E[(\operatorname{tr}W)^2\mid u]
       =\frac N{2(N-1)}\sum_{a\ne b}
                    \operatorname{tr}(D^a B E^b B^{\mathsf T})\ge0.
$$
这就证明了粘合性质。

## 三维牛顿平台的数值门槛

在[牛顿平台](../plateau/selector.md)的磁场与二荷场共同极限中，复磁场协方差取 $P(x)=1/(4\pi|x|)$，同号二荷场取为其 Wick 平方 $\mathcal Z^2$。这只改变两个场的整体正定标，不改变 (2) 左右之比。写 $U=P*f$。三维高斯场给出
$$
      \frac{\langle\bar Q M^2\rangle^2}
           {\langle|M|^2\rangle^2\langle|Q|^2\rangle}
         =\frac{2(\int h U^2)^2}{(\int fU)^2\langle h,P^2*h\rangle}.
$$
取非负的 $U=(1+|x|^2)^{-1/2}$ 和
$$
      f=-\Delta U=3(1+|x|^2)^{-5/2},\qquad h=16(1+|x|^2)^{-2}.
$$
因 $\widehat{P^2}=1/(8|\xi|)$，且 $|\nabla| U^2=2(1+|x|^2)^{-2}$，有 $P^2*h=U^2$。后一式也可将 $U^2$ 调和延拓为 $((1+t)^2+|x|^2)^{-1}$，取边界负法向导数。由径向积分，$\int fU=3\pi^2/4$，$\int h U^2=4\pi^2$。所以比值为
$$
                              \frac{128}{9\pi^2}>1 .
$$
对 $f,h$ 用单调增加的光滑紧支截断，各积分可由正性取极限，故固定紧支窗就足以违反 (2)。若要以该式处理一般分量，还须留意单格点两窗的比值为 $2N/(N+2)$，从 $N=6$ 起已经超过此门槛。相反，(1) 型全色迹方差的比较如能有任意固定常数，并允许带号矩阵，仍可用多窗点分裂检验。
